from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class DnsRecords:
    a: list[str] = field(default_factory=list)
    aaaa: list[str] = field(default_factory=list)
    mx: list[str] = field(default_factory=list)
    ns: list[str] = field(default_factory=list)
    txt: list[str] = field(default_factory=list)
    cname: list[str] = field(default_factory=list)
    soa: str | None = None


@dataclass
class WhoisInfo:
    registrar: str | None = None
    creation_date: datetime | None = None
    expiration_date: datetime | None = None
    updated_date: datetime | None = None
    nameservers: list[str] = field(default_factory=list)
    status: list[str] = field(default_factory=list)
    dnssec: str | None = None
    error: str | None = None


@dataclass
class SslCertificate:
    subject: str | None = None
    issuer: str | None = None
    not_before: datetime | None = None
    not_after: datetime | None = None
    sans: list[str] = field(default_factory=list)
    serial_number: str | None = None
    version: int | None = None
    error: str | None = None


@dataclass
class GeoLocation:
    ip: str | None = None
    country: str | None = None
    region: str | None = None
    city: str | None = None
    isp: str | None = None
    org: str | None = None
    asn: str | None = None
    error: str | None = None


@dataclass
class DomainReport:
    domain: str
    dns: DnsRecords
    whois: WhoisInfo
    ssl: SslCertificate
    geo: GeoLocation
