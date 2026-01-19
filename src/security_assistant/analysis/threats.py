"""Threat report analysis functionality."""

from ..client import SecurityAssistant


class ThreatAnalyzer:
    """Analyze threat reports and security incidents."""

    def __init__(self, assistant: SecurityAssistant | None = None):
        self.assistant = assistant or SecurityAssistant()

    def analyze_text(self, text: str) -> str:
        """Analyze threat description or report text."""
        return self.assistant.analyze(
            text,
            context="Analyze this threat intelligence for TTPs, IOCs, "
            "and defensive recommendations.",
        )

    def analyze_incident(self, description: str, artifacts: list[str] | None = None) -> str:
        """Analyze a security incident with optional artifacts."""
        content = f"Incident Description:\n{description}"
        if artifacts:
            content += "\n\nArtifacts/IOCs:\n" + "\n".join(f"- {a}" for a in artifacts)

        return self.assistant.analyze(
            content,
            context="Analyze this security incident. Identify attack vectors, "
            "assess impact, and recommend response actions.",
        )

    def extract_iocs(self, text: str) -> str:
        """Extract indicators of compromise from text."""
        return self.assistant.analyze(
            text,
            context="Extract all indicators of compromise (IOCs) from this text. "
            "Categorize them by type (IP, domain, hash, URL, etc.).",
        )
