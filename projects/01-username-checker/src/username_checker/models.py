from dataclasses import dataclass
from enum import Enum


class ErrorType(str, Enum):
    STATUS_CODE = "status_code"
    MESSAGE = "message"
    RESPONSE_URL = "response_url"


class CheckStatus(str, Enum):
    FOUND = "found"
    NOT_FOUND = "not_found"
    ERROR = "error"


@dataclass(frozen=True)
class Site:
    name: str
    url_template: str  # e.g. "https://github.com/{}"
    url_main: str
    error_type: ErrorType
    error_msg: str | None = None  # required when error_type is MESSAGE
    error_url: str | None = None  # required when error_type is RESPONSE_URL
    regex_check: str | None = None  # optional username format validation


@dataclass
class CheckResult:
    site: str
    url: str
    status: CheckStatus
    response_time: float | None = None
    error_detail: str | None = None
