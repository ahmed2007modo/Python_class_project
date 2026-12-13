"""Interactive entry point for the Football Club Intelligence project."""

from file_handler import (
    load_players,
    load_clubs,
    load_matches,
    load_transfers
)


def show_players(players):
    """Display all player records."""
    print("\n========== PLAYERS ==========")
    for player in players:
        print(
            f"{player.name} | Age: {player.age} | Position: {player.position} | "
            f"Club: {player.club} | Goals: {player.goals} | Assists: {player.assists}"
        )


def show_clubs(clubs):
    """Display all club records."""
    print("\n========== CLUBS ==========")
    for football_club in clubs:
        print(
            f"{football_club.name} | {football_club.country} | "
            f"{football_club.league} | Budget: {football_club.budget} | "
            f"Wins: {football_club.wins} | Draws: {football_club.draws} | "
            f"Losses: {football_club.losses} | Players: {len(football_club.players)}"
        )


def show_matches(matches):
    """Display all match records."""
    print("\n========== MATCHES ==========")
    for football_match in matches:
        print(football_match)


def show_transfers(transfers):
    """Display all transfer records."""
    print("\n========== TRANSFERS ==========")
    for transfer in transfers:
        print(transfer)


def show_menu():
    """Print the available menu options."""
    print("\n========== FOOTBALL CLUB INTELLIGENCE ==========")
    print("1. Show all players")
    print("2. Show all clubs")
    print("3. Show all matches")
    print("4. Show all transfers")
    print("5. Show number of records")
    print("0. Exit")


def main():
    """Load project data and run the interactive menu."""
    try:
        players = load_players()
        clubs = load_clubs(players)
        matches = load_matches()
        transfers = load_transfers()
    except (OSError, KeyError, ValueError, TypeError) as error:
        print(f"Could not load project data: {error}")
        print("Check that the CSV files exist and contain valid data.")
        return

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_players(players)
        elif choice == "2":
            show_clubs(clubs)
        elif choice == "3":
            show_matches(matches)
        elif choice == "4":
            show_transfers(transfers)
        elif choice == "5":
            print("\n========== RECORDS ==========")
            print(f"Players: {len(players)}")
            print(f"Clubs: {len(clubs)}")
            print(f"Matches: {len(matches)}")
            print(f"Transfers: {len(transfers)}")
        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid choice. Please choose a number from 0 to 5.")


if __name__ == "__main__":
    main()
