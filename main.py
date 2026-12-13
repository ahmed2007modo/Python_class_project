from file_handler import (
    load_players,
    load_clubs,
    load_matches,
    load_transfers
)


def show_players(players):
    print("\n========== PLAYERS ==========")
    for player in players:
        print(
            f"Name: {player.name} | Age: {player.age} | "
            f"Position: {player.position} | Club: {player.club} | "
            f"Goals: {player.goals} | Assists: {player.assists}"
        )


def show_clubs(clubs):
    print("\n========== CLUBS ==========")
    for football_club in clubs:
        print(
            f"Name: {football_club.name} | Country: {football_club.country} | "
            f"League: {football_club.league} | Budget: {football_club.budget} | "
            f"Wins: {football_club.wins} | Draws: {football_club.draws} | "
            f"Losses: {football_club.losses}"
        )


def show_matches(matches):
    print("\n========== MATCHES ==========")
    for football_match in matches:
        print(
            f"ID: {football_match.match_id} | "
            f"{football_match.home_club} {football_match.home_goals} - "
            f"{football_match.away_goals} {football_match.away_club} | "
            f"Date: {football_match.match_date} | "
            f"Competition: {football_match.competition}"
        )


def show_transfers(transfers):
    print("\n========== TRANSFERS ==========")
    for transfer in transfers:
        print(
            f"ID: {transfer.transfer_id} | Player: {transfer.player} | "
            f"{transfer.selling_club} -> {transfer.buying_club} | "
            f"Fee: {transfer.transfer_fee} | "
            f"Status: {transfer.status} | "
            f"Contract: {transfer.contract_dates[0]} - "
            f"{transfer.contract_dates[1]}"
        )


def show_menu():
    print("\n========== FOOTBALL CLUB INTELLIGENCE ==========")
    print("1. Show all players")
    print("2. Show all clubs")
    print("3. Show all matches")
    print("4. Show all transfers")
    print("5. Show number of records")
    print("0. Exit")


def main():
    try:
        players = load_players("players(5).csv")
        clubs = load_clubs(players, "clubs(4).csv")
        matches = load_matches("matches(1).csv")
        transfers = load_transfers("transfers(1).csv")

    except Exception as error:
        print("\nError while loading the project data:")
        print(error)
        print("\nCheck the class validation methods and CSV file formats.")
        return

    while True:
        show_menu()
        choice = input("Choose an option: ")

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
