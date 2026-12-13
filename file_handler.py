
import csv
from player import Players
from club import club
from match import match
from transfer import Transfer


# ==================== PLAYERS ====================

def load_players(filename="players.csv"):
    all_players = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            player = Players(
                name=row["name"],
                age=int(row["age"]),
                nationality=row["nationality"],
                position=row["position"],
                club=row["club"],
                pace=int(row["pace"]),
                shooting=int(row["shooting"]),
                passing=int(row["passing"]),
                dribbling=int(row["dribbling"]),
                defending=int(row["defending"]),
                physical=int(row["physical"]),
                goals=int(row["goals"]),
                assists=int(row["assists"]),
                appearances=int(row["appearances"])
            )

            all_players.append(player)

    return all_players


def save_players(players, filename="players.csv"):
    fields = [
        "name", "age", "nationality", "position", "club",
        "pace", "shooting", "passing", "dribbling",
        "defending", "physical", "goals", "assists", "appearances"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for player in players:
            writer.writerow({
                "name": player.name,
                "age": player.age,
                "nationality": player.nationality,
                "position": player.position,
                "club": player.club,
                "pace": player.pace,
                "shooting": player.shooting,
                "passing": player.passing,
                "dribbling": player.dribbling,
                "defending": player.defending,
                "physical": player.physical,
                "goals": player.goals,
                "assists": player.assists,
                "appearances": player.appearances
            })


# ==================== CLUBS ====================

def load_clubs(players, filename="clubs.csv"):
    all_clubs = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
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


# ==================== MATCHES ====================

def load_matches(filename="matches.csv"):
    all_matches = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            football_match = match(
                match_id=row["match_id"],
                home_club=row["home_club"],
                away_club=row["away_club"],
                match_date=row["match_date"],
                home_goals=int(row["home_goals"]),
                away_goals=int(row["away_goals"]),
                competition=row["competition"]
            )

            all_matches.append(football_match)

    return all_matches


def save_matches(matches, filename="matches.csv"):
    fields = [
        "match_id", "home_club", "away_club",
        "match_date", "home_goals", "away_goals", "competition"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for football_match in matches:
            writer.writerow({
                "match_id": football_match.match_id,
                "home_club": football_match.home_club,
                "away_club": football_match.away_club,
                "match_date": football_match.match_date,
                "home_goals": football_match.home_goals,
                "away_goals": football_match.away_goals,
                "competition": football_match.competition
            })


# ==================== TRANSFERS ====================

def load_transfers(filename="transfers.csv"):
    all_transfers = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transfer = Transfer(
                transfer_id=row["transfer_id"],
                player=row["player"],
                selling_club=row["selling_club"],
                buying_club=row["buying_club"],
                transfer_fee=int(row["transfer_fee"]),
                contract_dates=row["contract_dates"].split(";"),
                status=row["status"]
            )

            all_transfers.append(transfer)

    return all_transfers


def save_transfers(transfers, filename="transfers.csv"):
    fields = [
        "transfer_id", "player", "selling_club",
        "buying_club", "transfer_fee", "contract_dates", "status"
    ]

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for transfer in transfers:
            writer.writerow({
                "transfer_id": transfer.transfer_id,
                "player": transfer.player,
                "selling_club": transfer.selling_club,
                "buying_club": transfer.buying_club,
                "transfer_fee": transfer.transfer_fee,
                "contract_dates": ";".join(transfer.contract_dates),
                "status": transfer.status
            })
