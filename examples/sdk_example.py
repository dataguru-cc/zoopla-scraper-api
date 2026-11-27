"""Zoopla scraper API: DataGuru Python SDK example.

Runs DataGuru's Zoopla APIs and prints the JSON they return:
  - Zoopla UK Property Search: $0.0012 per successful request ($1.20 per 1,000)
  - Zoopla Property Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py zoopla-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def zoopla_search(dg):
    """Zoopla UK Property Search: Search residential properties for sale or to rent across the UK on Zoopla."""
    return dg.call(
        "zoopla-search",
        query="London",
    )


def zoopla_property_details(dg):
    """Zoopla Property Details. Finds a URL with Zoopla UK Property Search first (both calls are billed)."""
    results = zoopla_search(dg)
    url = first_url(results, r"https://www\.zoopla\.co\.uk/(?:for-sale|to-rent)/details/\d+")
    return dg.call("zoopla-property-details", target=url)


EXAMPLES = {
    "zoopla-search": zoopla_search,
    "zoopla-property-details": zoopla_property_details,
}
DEFAULT = ['zoopla-search', 'zoopla-property-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
