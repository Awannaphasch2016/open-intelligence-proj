import asyncio
import re
import time

import aiohttp

from .models import CheckResult, CheckStatus, ErrorType, Site


async def check_site(
    session: aiohttp.ClientSession,
    semaphore: asyncio.Semaphore,
    site: Site,
    username: str,
) -> CheckResult:
    """Check a single site for username existence."""
    url = site.url_template.replace("{}", username)

    # Validate username format if site has a regex constraint
    if site.regex_check and not re.match(site.regex_check, username):
        return CheckResult(site=site.name, url=url, status=CheckStatus.NOT_FOUND)

    async with semaphore:
        start = time.monotonic()
        try:
            # Disable redirects for response_url detection
            allow_redirects = site.error_type != ErrorType.RESPONSE_URL

            async with session.get(url, allow_redirects=allow_redirects) as resp:
                elapsed = time.monotonic() - start
                status = await _detect(site, resp)
                return CheckResult(
                    site=site.name, url=url, status=status, response_time=elapsed
                )
        except aiohttp.ClientError as e:
            return CheckResult(
                site=site.name,
                url=url,
                status=CheckStatus.ERROR,
                response_time=time.monotonic() - start,
                error_detail=str(e),
            )
        except asyncio.TimeoutError:
            return CheckResult(
                site=site.name,
                url=url,
                status=CheckStatus.ERROR,
                response_time=time.monotonic() - start,
                error_detail="Timeout",
            )


async def _detect(site: Site, resp: aiohttp.ClientResponse) -> CheckStatus:
    """Apply site-specific detection to determine if username exists."""
    match site.error_type:
        case ErrorType.STATUS_CODE:
            if 200 <= resp.status < 300:
                return CheckStatus.FOUND
            return CheckStatus.NOT_FOUND

        case ErrorType.MESSAGE:
            body = await resp.text()
            if site.error_msg and site.error_msg in body:
                return CheckStatus.NOT_FOUND
            return CheckStatus.FOUND

        case ErrorType.RESPONSE_URL:
            if 200 <= resp.status < 300:
                return CheckStatus.FOUND
            return CheckStatus.NOT_FOUND


async def check_username(
    username: str,
    sites: list[Site],
    timeout: float = 10.0,
    concurrency: int = 50,
) -> list[CheckResult]:
    """Check username across all sites concurrently."""
    semaphore = asyncio.Semaphore(concurrency)
    connector = aiohttp.TCPConnector(limit_per_host=5)
    client_timeout = aiohttp.ClientTimeout(total=timeout)
    headers = {"User-Agent": "username-checker/0.1.0"}

    async with aiohttp.ClientSession(
        connector=connector, timeout=client_timeout, headers=headers
    ) as session:
        tasks = [check_site(session, semaphore, site, username) for site in sites]
        results = await asyncio.gather(*tasks)

    return list(results)
