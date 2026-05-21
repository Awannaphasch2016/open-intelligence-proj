import argparse
import asyncio
import sys

from rich.console import Console

from .checker import check_username
from .output import print_results, results_to_json
from .sites import load_sites


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="username-checker",
        description="Check if a username exists across social platforms.",
    )
    parser.add_argument("usernames", nargs="+", help="Username(s) to check")
    parser.add_argument(
        "--output",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Request timeout in seconds (default: 10)",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=50,
        help="Max concurrent requests (default: 50)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sites = load_sites()
    # Use stderr for status messages so JSON output on stdout stays clean
    err_console = Console(stderr=True)

    for username in args.usernames:
        err_console.print(
            f"[bold]Checking [cyan]{username}[/cyan] "
            f"across {len(sites)} sites...[/bold]"
        )

        results = asyncio.run(
            check_username(username, sites, args.timeout, args.concurrency)
        )

        if args.output == "json":
            print(results_to_json(results, username))
        else:
            print_results(results, username)
