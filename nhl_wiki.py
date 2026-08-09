import os
from typing import Iterator

import bs4 as bs
import requests
from dotenv import load_dotenv

load_dotenv()


def contact_email() -> str:
    """Wikipedia's User-Agent policy requires a real contact address."""
    email = os.environ.get("CONTACT_EMAIL", "").strip()
    if not email:
        raise RuntimeError(
            "CONTACT_EMAIL is not set. Copy .env.example to .env and add your "
            "address — Wikipedia's User-Agent policy requires a contact."
        )
    return email


USER_AGENT = f"NHLPlayers ({contact_email()}) requests/2.32.3"
ROSTER_URLS = [
    "https://en.wikipedia.org/wiki/List_of_current_NHL_Eastern_Conference_team_rosters",
    "https://en.wikipedia.org/wiki/List_of_current_NHL_Western_Conference_team_rosters",
]


def fetch_html(url: str) -> str:
    response = requests.get(url, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    return response.text


def iter_team_rosters(html: str) -> Iterator[tuple[str, list[list[str]]]]:
    parsed = bs.BeautifulSoup(html, "lxml")
    tables = parsed.find_all("table")
    headings = parsed.find_all("h3")
    for heading, table in zip(headings, tables):
        rows = []
        for row in table.find_all("tr"):
            cells = [c.get_text(strip=True) for c in row.find_all(["td", "th"])]
            number, _nationality, name, position, _handedness = cells[:5]
            rows.append([number, name, position])
        yield heading.text, rows
