import whois

from .models import WhoisInfo


def lookup_whois(domain: str) -> WhoisInfo:
    """Retrieve WHOIS registration info for a domain."""
    try:
        w = whois.whois(domain)
    except Exception as e:
        # python-whois errors can be very verbose; keep just the first line
        msg = str(e).split("\n")[0].strip()
        return WhoisInfo(error=msg)

    if not w.domain_name:
        return WhoisInfo(error="No WHOIS data found")

    creation = _first_if_list(w.creation_date)
    expiration = _first_if_list(w.expiration_date)
    updated = _first_if_list(w.updated_date)

    nameservers = w.name_servers or []
    if isinstance(nameservers, str):
        nameservers = [nameservers]
    nameservers = sorted({ns.lower() for ns in nameservers})

    status = w.status or []
    if isinstance(status, str):
        status = [status]

    return WhoisInfo(
        registrar=w.registrar,
        creation_date=creation,
        expiration_date=expiration,
        updated_date=updated,
        nameservers=nameservers,
        status=status,
        dnssec=w.dnssec if hasattr(w, "dnssec") else None,
    )


def _first_if_list(val):
    """python-whois returns lists of dates for some TLDs."""
    if isinstance(val, list):
        return val[0] if val else None
    return val
