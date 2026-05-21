import requests

from .models import GeoLocation

API_URL = "http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,isp,org,as,query"


def lookup_geo(ip: str, timeout: float = 10.0) -> GeoLocation:
    """Look up IP geolocation via ip-api.com."""
    try:
        resp = requests.get(API_URL.format(ip=ip), timeout=timeout)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        return GeoLocation(ip=ip, error=str(e))

    if data.get("status") == "fail":
        return GeoLocation(ip=ip, error=data.get("message", "Unknown error"))

    return GeoLocation(
        ip=data.get("query", ip),
        country=data.get("country"),
        region=data.get("regionName"),
        city=data.get("city"),
        isp=data.get("isp"),
        org=data.get("org"),
        asn=data.get("as"),
    )
