import json
from datetime import datetime

from rich.console import Console
from rich.table import Table

from .models import DomainReport

console = Console()


def print_report(report: DomainReport) -> None:
    """Display a domain report as colored Rich tables."""
    console.print(f"\n[bold]Report for [cyan]{report.domain}[/cyan][/bold]\n")

    _print_dns(report)
    _print_whois(report)
    _print_ssl(report)
    _print_geo(report)


def _print_dns(report: DomainReport) -> None:
    dns = report.dns
    table = Table(title="[bold]DNS Records[/bold]")
    table.add_column("Type", style="bold cyan", width=8)
    table.add_column("Value")

    for ip in dns.a:
        table.add_row("A", ip)
    for ip in dns.aaaa:
        table.add_row("AAAA", ip)
    for mx in dns.mx:
        table.add_row("MX", mx)
    for ns in dns.ns:
        table.add_row("NS", ns)
    for txt in dns.txt:
        table.add_row("TXT", txt)
    for cname in dns.cname:
        table.add_row("CNAME", cname)
    if dns.soa:
        table.add_row("SOA", dns.soa)

    if table.row_count == 0:
        table.add_row("[yellow]—[/yellow]", "[yellow]No DNS records found[/yellow]")

    console.print(table)


def _print_whois(report: DomainReport) -> None:
    w = report.whois
    table = Table(title="[bold]WHOIS Info[/bold]")
    table.add_column("Field", style="bold cyan", width=14)
    table.add_column("Value")

    if w.error:
        table.add_row("[yellow]Error[/yellow]", f"[yellow]{w.error}[/yellow]")
    else:
        table.add_row("Registrar", w.registrar or "—")
        table.add_row("Created", _fmt_date(w.creation_date))
        table.add_row("Expires", _fmt_date(w.expiration_date))
        table.add_row("Updated", _fmt_date(w.updated_date))
        table.add_row("Nameservers", "\n".join(w.nameservers) if w.nameservers else "—")
        table.add_row("Status", "\n".join(w.status) if w.status else "—")
        if w.dnssec:
            table.add_row("DNSSEC", w.dnssec)

    console.print(table)


def _print_ssl(report: DomainReport) -> None:
    s = report.ssl
    table = Table(title="[bold]SSL Certificate[/bold]")
    table.add_column("Field", style="bold cyan", width=14)
    table.add_column("Value")

    if s.error:
        table.add_row("[yellow]Error[/yellow]", f"[yellow]{s.error}[/yellow]")
    else:
        table.add_row("Subject", s.subject or "—")
        table.add_row("Issuer", s.issuer or "—")
        table.add_row("Valid From", _fmt_date(s.not_before))
        table.add_row("Valid Until", _fmt_date(s.not_after))
        table.add_row("SANs", ", ".join(s.sans) if s.sans else "—")
        if s.serial_number:
            table.add_row("Serial", s.serial_number)

    console.print(table)


def _print_geo(report: DomainReport) -> None:
    g = report.geo
    table = Table(title="[bold]Geolocation[/bold]")
    table.add_column("Field", style="bold cyan", width=14)
    table.add_column("Value")

    if g.error:
        table.add_row("[yellow]Error[/yellow]", f"[yellow]{g.error}[/yellow]")
    else:
        table.add_row("IP", g.ip or "—")
        table.add_row("Country", g.country or "—")
        table.add_row("Region", g.region or "—")
        table.add_row("City", g.city or "—")
        table.add_row("ISP", g.isp or "—")
        table.add_row("Org", g.org or "—")
        table.add_row("ASN", g.asn or "—")

    console.print(table)


def _fmt_date(dt: datetime | None) -> str:
    if dt is None:
        return "—"
    return dt.strftime("%Y-%m-%d %H:%M:%S %Z")


def _json_default(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Object of type {type(obj)} is not JSON serializable")


def report_to_json(report: DomainReport) -> str:
    """Serialize a domain report to JSON."""
    data = {
        "domain": report.domain,
        "dns": {
            "a": report.dns.a,
            "aaaa": report.dns.aaaa,
            "mx": report.dns.mx,
            "ns": report.dns.ns,
            "txt": report.dns.txt,
            "cname": report.dns.cname,
            "soa": report.dns.soa,
        },
        "whois": {
            "registrar": report.whois.registrar,
            "creation_date": report.whois.creation_date,
            "expiration_date": report.whois.expiration_date,
            "updated_date": report.whois.updated_date,
            "nameservers": report.whois.nameservers,
            "status": report.whois.status,
            "dnssec": report.whois.dnssec,
            "error": report.whois.error,
        },
        "ssl": {
            "subject": report.ssl.subject,
            "issuer": report.ssl.issuer,
            "not_before": report.ssl.not_before,
            "not_after": report.ssl.not_after,
            "sans": report.ssl.sans,
            "serial_number": report.ssl.serial_number,
            "error": report.ssl.error,
        },
        "geo": {
            "ip": report.geo.ip,
            "country": report.geo.country,
            "region": report.geo.region,
            "city": report.geo.city,
            "isp": report.geo.isp,
            "org": report.geo.org,
            "asn": report.geo.asn,
            "error": report.geo.error,
        },
    }
    return json.dumps(data, indent=2, default=_json_default)
