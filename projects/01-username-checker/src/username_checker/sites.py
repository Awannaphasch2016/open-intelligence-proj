import json
from importlib.resources import files

from .models import ErrorType, Site


def load_sites() -> list[Site]:
    """Load site definitions from the bundled sites.json file."""
    data_path = files("username_checker.data").joinpath("sites.json")
    raw = json.loads(data_path.read_text(encoding="utf-8"))

    sites = []
    for name, info in raw.items():
        sites.append(
            Site(
                name=name,
                url_template=info["url"],
                url_main=info["urlMain"],
                error_type=ErrorType(info["errorType"]),
                error_msg=info.get("errorMsg"),
                error_url=info.get("errorUrl"),
                regex_check=info.get("regexCheck"),
            )
        )
    return sites
