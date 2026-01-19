"""Command-line interface for security assistant."""

import click
from rich.console import Console
from rich.markdown import Markdown

from .analysis import ThreatAnalyzer
from .client import SecurityAssistant
from .mitre import MitreMapper
from .rag import DocumentStore

console = Console()


@click.group()
@click.pass_context
def main(ctx: click.Context) -> None:
    """AI-powered security assistant for threat analysis and MITRE mapping."""
    ctx.ensure_object(dict)
    ctx.obj["assistant"] = SecurityAssistant()


@main.command()
@click.argument("text")
@click.pass_context
def analyze(ctx: click.Context, text: str) -> None:
    """Analyze a threat description or security text."""
    analyzer = ThreatAnalyzer(ctx.obj["assistant"])
    result = analyzer.analyze_text(text)
    console.print(Markdown(result))


@main.command()
@click.argument("text")
@click.pass_context
def map_mitre(ctx: click.Context, text: str) -> None:
    """Map a description to MITRE ATT&CK techniques."""
    mapper = MitreMapper(ctx.obj["assistant"])
    result = mapper.map_description(text)
    console.print(Markdown(result))


@main.command()
@click.argument("technique_id")
def technique(technique_id: str) -> None:
    """Get information about a specific MITRE technique."""
    mapper = MitreMapper()
    info = mapper.get_technique_info(technique_id)
    if info:
        console.print(f"[bold]{info['id']}[/bold]: {info['name']}")
        console.print(f"Tactic: {info['tactic']}")
        if info["sub_techniques"]:
            console.print("\nSub-techniques:")
            for st in info["sub_techniques"]:
                console.print(f"  - {st['id']}: {st['name']}")
    else:
        console.print(f"[red]Technique {technique_id} not found[/red]")


@main.command()
@click.argument("directory")
@click.option("--query", "-q", help="Question to ask about the documents")
@click.pass_context
def docs(ctx: click.Context, directory: str, query: str | None) -> None:
    """Load and query security documents from a directory."""
    store = DocumentStore(ctx.obj["assistant"])
    count = store.load_directory(directory)
    console.print(f"Loaded {count} documents: {', '.join(store.list_documents())}")

    if query:
        result = store.query(query)
        console.print(Markdown(result))


@main.command()
@click.option("--output", "-o", default="mitre_attack_export.csv", help="Output CSV path")
def export_mitre(output: str) -> None:
    """Export MITRE ATT&CK framework to CSV."""
    mapper = MitreMapper()
    path = mapper.export_framework(output)
    console.print(f"[green]Exported to {path}[/green]")


@main.command()
@click.pass_context
def chat(ctx: click.Context) -> None:
    """Start an interactive security Q&A session."""
    console.print("[bold]Security Assistant[/bold] - Type 'exit' to quit\n")
    assistant = ctx.obj["assistant"]

    while True:
        try:
            user_input = console.input("[bold blue]You:[/bold blue] ")
            if user_input.lower() in ("exit", "quit", "q"):
                break

            response = assistant.analyze(user_input)
            console.print("\n[bold green]Assistant:[/bold green]")
            console.print(Markdown(response))
            console.print()
        except KeyboardInterrupt:
            break

    console.print("\n[dim]Session ended[/dim]")


if __name__ == "__main__":
    main()
