import json

from rich.console import Console
from rich.table import Table

from .models import CheckResult, CheckStatus

console = Console()


def print_results(results: list[CheckResult], username: str) -> None:
    """Display results as a colored Rich table."""
    found = [r for r in results if r.status == CheckStatus.FOUND]
    not_found = [r for r in results if r.status == CheckStatus.NOT_FOUND]
    errors = [r for r in results if r.status == CheckStatus.ERROR]

    console.print(f"\n[bold]Results for [cyan]{username}[/cyan][/bold]\n")

    if found:
        table = Table(title=f"[green]Found ({len(found)})[/green]")
        table.add_column("Site", style="bold")
        table.add_column("URL", style="cyan")
        table.add_column("Time", justify="right")
        for r in sorted(found, key=lambda r: r.site):
            time_str = f"{r.response_time:.2f}s" if r.response_time else "—"
            table.add_row(r.site, r.url, time_str)
        console.print(table)

    if errors:
        table = Table(title=f"[yellow]Errors ({len(errors)})[/yellow]")
        table.add_column("Site", style="bold")
        table.add_column("Detail", style="yellow")
        for r in sorted(errors, key=lambda r: r.site):
            table.add_row(r.site, r.error_detail or "Unknown")
        console.print(table)

    console.print(
        f"\n[green]{len(found)} found[/green] / "
        f"{len(not_found)} not found / "
        f"[yellow]{len(errors)} errors[/yellow] "
        f"({len(results)} sites checked)\n"
    )


def results_to_json(results: list[CheckResult], username: str) -> str:
    """Serialize results to JSON string."""
    return json.dumps(
        {
            "username": username,
            "results": [
                {
                    "site": r.site,
                    "url": r.url,
                    "status": r.status.value,
                    "response_time": r.response_time,
                    "error": r.error_detail,
                }
                for r in results
            ],
        },
        indent=2,
    )
