# nhl_wiki_agg

Scrapes current NHL team rosters from Wikipedia and writes them to CSV.

## Sources

- [List of current NHL Eastern Conference team rosters](https://en.wikipedia.org/wiki/List_of_current_NHL_Eastern_Conference_team_rosters)
- [List of current NHL Western Conference team rosters](https://en.wikipedia.org/wiki/List_of_current_NHL_Western_Conference_team_rosters)

## Scripts

### `all_players.py`

Scrapes both conference pages and writes a single combined CSV, `all_players.csv`, with columns:

| Team | Number | Name | Position |
| ---- | ------ | ---- | -------- |

### `players_by_team.py`

Same scrape, but writes one CSV per team (filename = team name) with columns:

| Number | Name | Position |
| ------ | ---- | -------- |

## Requirements

Python 3.9+, plus [`requests`](https://pypi.org/project/requests/),
[`beautifulsoup4`](https://pypi.org/project/beautifulsoup4/), and
[`lxml`](https://pypi.org/project/lxml/).

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # then set CONTACT_EMAIL to your address
```

## Usage

```bash
python all_players.py        # writes all_players.csv
python players_by_team.py    # writes one <Team>.csv per team
```

`all_players.csv` is committed as sample output — rerun the script to refresh it.

## Notes

The scripts identify themselves via a `User-Agent` header per Wikipedia's
[API etiquette](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy),
which requires a contact address. That address is read from `CONTACT_EMAIL` in a local
`.env` rather than hardcoded, so the repo carries no personal contact details. The scripts
fail fast with a clear message if it isn't set.
