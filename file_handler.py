"""Load and save project records using CSV files."""

import csv
from pathlib import Path

from Player import Players
from Club import Club
from Match import Match
from Transfer import Transfer


DATA_DIRECTORY = Path(__file__).resolve().parent


def _file_path(filename):
    """Resolve data filenames relative to this project directory."""
    path = Path(filename)
    return path if path.is_absolute() else DATA_DIRECTORY / path


def load_players(filename="players.csv"):
    """Read players from a CSV file and return a list of Players objects."""
    all_players = []
    with _file_path(filename).open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            all_players.append(Players(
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
            ))
    return all_players


def save_players(players, filename="players.csv"):
    """Write a list of Players objects to a CSV file."""
    fields = [
        "name", "age", "nationality", "position", "club", "pace",
        "shooting", "passing", "dribbling", "defending", "physical",
        "goals", "assists", "appearances"
    ]
    with _file_path(filename).open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for player in players:
            writer.writerow({field: getattr(player, field) for field in fields})


def load_clubs(players, filename="clubs.csv"):
    """Read clubs and attach the matching player objects to each club."""
    all_clubs = []
    with _file_path(filename).open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            club_players = [player for player in players if player.club == row["name"]]
            all_clubs.append(Club(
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
            ))
    return all_clubs


def save_clubs(clubs, filename="clubs.csv"):
    """Write club details to a CSV file."""
    fields = [
        "name", "country", "league", "budget", "wage_budget",
        "wins", "draws", "losses", "league_titles", "European_titles"
    ]
    with _file_path(filename).open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for football_club in clubs:
            writer.writerow({field: getattr(football_club, field) for field in fields})


def load_matches(filename="matches.csv"):
    """Read matches from a CSV file and return a list of Match objects."""
    all_matches = []
    with _file_path(filename).open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            all_matches.append(Match(
                match_id=row["match_id"],
                home_club=row["home_club"],
                away_club=row["away_club"],
                match_date=row["match_date"],
                home_goals=int(row["home_goals"]),
                away_goals=int(row["away_goals"]),
                competition=row["competition"]
            ))
    return all_matches


def save_matches(matches, filename="matches.csv"):
    """Write match details to a CSV file."""
    fields = [
        "match_id", "home_club", "away_club", "match_date",
        "home_goals", "away_goals", "competition"
    ]
    with _file_path(filename).open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for football_match in matches:
            writer.writerow({field: getattr(football_match, field) for field in fields})


def load_transfers(filename="transfers.csv"):
    """Read transfers from a CSV file and return a list of Transfer objects."""
    all_transfers = []
    with _file_path(filename).open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            all_transfers.append(Transfer(
                transfer_id=row["transfer_id"],
                player=row["player"],
                selling_club=row["selling_club"],
                buying_club=row["buying_club"],
                transfer_fee=int(row["transfer_fee"]),
                contract_dates=row["contract_dates"].split(";"),
                status=row["status"]
            ))
    return all_transfers


def save_transfers(transfers, filename="transfers.csv"):
    """Write transfer details to a CSV file."""
    fields = [
        "transfer_id", "player", "selling_club", "buying_club",
        "transfer_fee", "contract_dates", "status"
    ]
    with _file_path(filename).open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for transfer in transfers:
            row = {field: getattr(transfer, field) for field in fields}
            row["contract_dates"] = ";".join(transfer.contract_dates)
            writer.writerow(row)
