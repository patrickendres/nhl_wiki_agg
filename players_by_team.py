import csv

from nhl_wiki import ROSTER_URLS, fetch_html, iter_team_rosters


def write_team_csv(team_name: str, rows: list[list[str]]) -> None:
    with open(f"{team_name}.csv", mode="w", newline="") as file:
        csv.writer(file).writerows(rows)


def main() -> None:
    for url in ROSTER_URLS:
        for team_name, rows in iter_team_rosters(fetch_html(url)):
            write_team_csv(team_name, rows)


if __name__ == "__main__":
    main()
