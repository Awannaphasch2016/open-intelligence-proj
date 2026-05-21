import argparse
import re

from rich.console import Console

from .dns_lookup import lookup_dns
from .geo_lookup import lookup_geo
from .models import DomainReport, GeoLocation
from .output import print_report, report_to_json
from .ssl_lookup import lookup_ssl
from .whois_lookup import lookup_whois


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="domain-recon",
        description="Retrieve DNS, WHOIS, SSL, and geolocation info for a domain.",
    )
    parser.add_argument("domains", nargs="+", help="Domain name(s) to look up")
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
        help="Network timeout in seconds (default: 10)",
    )
    return parser.parse_args()


def _clean_domain(raw: str) -> str:
    """Strip protocol, path, and trailing slashes from input."""
    cleaned = re.sub(r"^https?://", "", raw)
    cleaned = cleaned.split("/")[0]
    return cleaned.strip().rstrip(".")


def main() -> None:
    args = parse_args()
    err = Console(stderr=True)

    for raw_domain in args.domains:
        domain = _clean_domain(raw_domain)
        err.print(f"\n[bold]Looking up [cyan]{domain}[/cyan]...[/bold]")

        err.print("  [dim]DNS records...[/dim]")
        dns = lookup_dns(domain)

        err.print("  [dim]WHOIS info...[/dim]")
        whois = lookup_whois(domain)

        err.print("  [dim]SSL certificate...[/dim]")
        ssl_cert = lookup_ssl(domain, timeout=args.timeout)

        err.print("  [dim]IP geolocation...[/dim]")
        if dns.a:
            geo = lookup_geo(dns.a[0], timeout=args.timeout)
        else:
            geo = GeoLocation(error="No A record resolved")

        report = DomainReport(
            domain=domain,
            dns=dns,
            whois=whois,
            ssl=ssl_cert,
            geo=geo,
        )

        if args.output == "json":
            print(report_to_json(report))
        else:
            print_report(report)
