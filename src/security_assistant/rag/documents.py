"""Document storage and retrieval for RAG-based Q&A."""

from pathlib import Path

from pypdf import PdfReader

from ..client import SecurityAssistant


class DocumentStore:
    """Store and query security documents."""

    def __init__(self, assistant: SecurityAssistant | None = None):
        self.assistant = assistant or SecurityAssistant()
        self.documents: dict[str, str] = {}

    def load_pdf(self, path: str | Path) -> str:
        """Load a PDF document and extract text."""
        path = Path(path)
        reader = PdfReader(path)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        self.documents[path.name] = text
        return path.name

    def load_text(self, path: str | Path) -> str:
        """Load a text document."""
        path = Path(path)
        text = path.read_text()
        self.documents[path.name] = text
        return path.name

    def load_directory(self, directory: str | Path, extensions: list[str] | None = None) -> int:
        """Load all documents from a directory."""
        directory = Path(directory)
        extensions = extensions or [".pdf", ".txt", ".md"]
        count = 0

        for ext in extensions:
            for file_path in directory.glob(f"*{ext}"):
                try:
                    if ext == ".pdf":
                        self.load_pdf(file_path)
                    else:
                        self.load_text(file_path)
                    count += 1
                except Exception as e:
                    print(f"Failed to load {file_path}: {e}")

        return count

    def query(self, question: str, doc_names: list[str] | None = None) -> str:
        """Query loaded documents with a security question."""
        if not self.documents:
            return "No documents loaded. Use load_pdf() or load_directory() first."

        docs_to_search = doc_names or list(self.documents.keys())
        context_parts = []

        for name in docs_to_search:
            if name in self.documents:
                text = self.documents[name]
                # Truncate very long documents
                if len(text) > 50000:
                    text = text[:50000] + "\n[Document truncated...]"
                context_parts.append(f"=== {name} ===\n{text}")

        context = "\n\n".join(context_parts)

        return self.assistant.analyze(
            question,
            context=f"Answer based on these security documents:\n\n{context}",
        )

    def list_documents(self) -> list[str]:
        """List all loaded documents."""
        return list(self.documents.keys())

    def clear(self) -> None:
        """Clear all loaded documents."""
        self.documents = {}
