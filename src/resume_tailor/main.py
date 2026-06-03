# src/resume_tailor/main.py
import typer
import ollama
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from resume_tailor.parser import parse_resume, parse_job
from resume_tailor.analyzer import analyze
from resume_tailor.config import get_model, set_model as _set_model

app = typer.Typer(help="Tailor your resume to a job description using a local LLM.")
config_app = typer.Typer(help="Manage configuration.")
app.add_typer(config_app, name="config")

console = Console()


@app.command()
def tailor(
    resume: str = typer.Option(..., "--resume", "-r", help="Path to resume (.pdf, .txt, or .md)"),
    job: str = typer.Option(..., "--job", "-j", help="Path to job description (.txt or .md)"),
):
    """Analyze your resume against a job description."""
    console.print(Panel(f"[bold cyan]resume-tailor[/bold cyan] | model: [yellow]{get_model()}[/yellow]"))

    with console.status("[bold green]Parsing files..."):
        resume_text = parse_resume(resume)
        job_text = parse_job(job)

    with console.status(f"[bold green]Running analysis with {get_model()}... (this may take a minute)"):
        result = analyze(resume_text, job_text)

    console.print(Markdown(result))


@app.command()
def models():
    """List available Ollama models on your machine."""
    try:
        available = ollama.list()
        console.print("[bold]Available models:[/bold]")
        for m in available["models"]:
            console.print(f"  [cyan]{m['name']}[/cyan]")
    except Exception:
        console.print("[red]Could not connect to Ollama. Is it running?[/red]")


@config_app.command("set-model")
def set_model_cmd(model: str = typer.Argument(..., help="Ollama model name to use")):
    """Set the Ollama model to use for analysis."""
    _set_model(model)
    console.print(f"[green]Model set to:[/green] {model}")