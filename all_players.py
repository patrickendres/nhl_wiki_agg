import csv

from nhl_wiki import ROSTER_URLS, fetch_html, iter_team_rosters

OUTPUT_PATH = "all_players.csv"
CSV_HEADER = ["Team", "Number", "Name", "Position"]


def main() -> None:
    with open(OUTPUT_PATH, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(CSV_HEADER)
        for url in ROSTER_URLS:
            for team_name, rows in iter_team_rosters(fetch_html(url)):
                for number, name, position in rows:
                    if number == "No.":
                        continue
                    writer.writerow([team_name, number, name, position])


if __name__ == "__main__":
    main()
