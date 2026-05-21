import socket
import ssl
from datetime import datetime, timezone

from .models import SslCertificate


def lookup_ssl(domain: str, port: int = 443, timeout: float = 5.0) -> SslCertificate:
    """Extract SSL/TLS certificate info from a domain."""
    try:
        context = ssl.create_default_context()
        with socket.create_connection((domain, port), timeout=timeout) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
    except (socket.error, ssl.SSLError, OSError) as e:
        return SslCertificate(error=str(e))

    if not cert:
        return SslCertificate(error="No certificate returned")

    sans = [
        value for type_, value in cert.get("subjectAltName", ()) if type_ == "DNS"
    ]

    return SslCertificate(
        subject=_extract_cn(cert.get("subject", ())),
        issuer=_extract_cn(cert.get("issuer", ())),
        not_before=_parse_ssl_date(cert.get("notBefore")),
        not_after=_parse_ssl_date(cert.get("notAfter")),
        sans=sans,
        serial_number=cert.get("serialNumber"),
        version=cert.get("version"),
    )


def _extract_cn(rdns: tuple) -> str | None:
    """Extract Common Name from certificate subject/issuer tuples."""
    for rdn in rdns:
        for attr_type, attr_value in rdn:
            if attr_type == "commonName":
                return attr_value
    return None


def _parse_ssl_date(date_str: str | None) -> datetime | None:
    """Parse SSL certificate date string to datetime."""
    if not date_str:
        return None
    return datetime.strptime(date_str, "%b %d %H:%M:%S %Y %Z").replace(
        tzinfo=timezone.utc
    )
