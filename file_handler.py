import csv
from player import Players
from club import club

def load_players(filename="players.csv"):
    all_players = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            player = Players(name=row["name"], age=int(row["age"]), nationality=row["nationality"], position=row["position"], club=row["club"], pace=int(row["pace"]), shooting=int(row["shooting"]), passing=int(row["passing"]), dribbling=int(row["dribbling"]), defending=int(row["defending"]), physical=int(row["physical"]), goals=int(row["goals"]), assists=int(row["assists"]), appearances=int(row["appearances"]))
            all_players.append(player)
    return all_players


def save_players(players, filename="players.csv"):
    fields = ["name", "age", "nationality", "position", "club","pace", "shooting", "passing", "dribbling","defending", "physical", "goals", "assists", "appearances"]

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for player in players:
            writer.writerow({"name": player.name,"age": player.age,"nationality": player.nationality,"position": player.position,"club": player.club,"pace": player.pace, "shooting": player.shooting, "passing": player.passing, "dribbling": player.dribbling, "defending": player.defending, "physical": player.physical, "goals": player.goals, "assists": player.assists, "appearances": player.appearances})


def load_clubs(players, filename="clubs.csv"):
    all_clubs = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:

            club_players = [
                player for player in players
                if player.club == row["name"]
            ]

            football_club = club(
                name=row["name"],
                country=row["country"],
                league=row["league"],
                budget=int(row["budget"]),
                wage_budget=int(row["wage_budget"]),
                players=club_players,
                wins=int(row["wins"]),
                draws=int(row["draws"]),
                losses=int(row["losses"]),
                league_titles=int(row["league_titles"]),
                European_titles=int(row["European_titles"])
            )

            all_clubs.append(football_club)

    return all_clubs


def save_clubs(clubs, filename="clubs.csv"):
    fields = [
        "name", "country", "league", "budget", "wage_budget",
        "wins", "draws", "losses", "league_titles", "European_titles"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for football_club in clubs:
            writer.writerow({
                "name": football_club.name,
                "country": football_club.country,
                "league": football_club.league,
                "budget": football_club.budget,
                "wage_budget": football_club.wage_budget,
                "wins": football_club.wins,
                "draws": football_club.draws,
                "losses": football_club.losses,
                "league_titles": football_club.league_titles,
                "European_titles": football_club.European_titles
            })
