import dns.exception
import dns.resolver

from .models import DnsRecords

RECORD_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]


def lookup_dns(domain: str) -> DnsRecords:
    """Resolve all common DNS record types for a domain."""
    records = DnsRecords()

    for rtype in RECORD_TYPES:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            values = [rdata.to_text() for rdata in answers]
            match rtype:
                case "A":
                    records.a = values
                case "AAAA":
                    records.aaaa = values
                case "MX":
                    records.mx = values
                case "NS":
                    records.ns = values
                case "TXT":
                    records.txt = values
                case "CNAME":
                    records.cname = values
                case "SOA":
                    records.soa = values[0] if values else None
        except (
            dns.resolver.NoAnswer,
            dns.resolver.NXDOMAIN,
            dns.resolver.NoNameservers,
            dns.exception.DNSException,
        ):
            continue

    return records
