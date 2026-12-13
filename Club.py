"""Football club model and validation helpers."""

class InvalidClubData(ValueError):
    """Raised when club information is invalid."""


class Club:
    """Represent a football club, its players, budget and achievements."""

    def __init__(
        self, name, country, league, budget, wage_budget, players,
        wins, draws, losses, league_titles, European_titles
    ):
        self.set_name(name)
        self.set_country(country)
        self.set_league(league)
        self.set_budget(budget)
        self.set_wage_budget(wage_budget)
        self.set_players(players)
        self.set_wins(wins)
        self.set_draws(draws)
        self.set_losses(losses)
        self.set_league_titles(league_titles)
        self.set_European_titles(European_titles)

    @staticmethod
    def _valid_text(value):
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def _valid_money(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0

    @staticmethod
    def _valid_stat(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0

    def set_name(self, name):
        if not self._valid_text(name):
            raise InvalidClubData("Club name cannot be empty.")
        self.name = name.strip()

    def set_country(self, country):
        if not self._valid_text(country):
            raise InvalidClubData("Country cannot be empty.")
        self.country = country.strip()

    def set_league(self, league):
        if not self._valid_text(league):
            raise InvalidClubData("League cannot be empty.")
        self.league = league.strip()

    def set_budget(self, budget):
        if not self._valid_money(budget):
            raise InvalidClubData("Budget must be a non-negative integer.")
        self.budget = budget

    def set_wage_budget(self, wage_budget):
        if not self._valid_money(wage_budget):
            raise InvalidClubData("Wage budget must be a non-negative integer.")
        self.wage_budget = wage_budget

    def set_players(self, players):
        if not isinstance(players, list):
            raise InvalidClubData("Players must be provided as a list.")
        if not all(hasattr(player, "name") for player in players):
            raise InvalidClubData("Every item in the players list must be a player object.")
        self.players = players

    def _set_stat(self, attribute, value):
        if not self._valid_stat(value):
            raise InvalidClubData(f"{attribute} must be a non-negative integer.")
        setattr(self, attribute, value)

    def set_wins(self, wins):
        self._set_stat("wins", wins)

    def set_draws(self, draws):
        self._set_stat("draws", draws)

    def set_losses(self, losses):
        self._set_stat("losses", losses)

    def set_league_titles(self, league_titles):
        self._set_stat("league_titles", league_titles)

    def set_European_titles(self, European_titles):
        self._set_stat("European_titles", European_titles)

    def update_statistics(
        self, new_wins=0, new_draws=0, new_losses=0,
        new_league_titles=0, new_European_titles=0
    ):
        """Add non-negative values to the club's records."""
        updates = [new_wins, new_draws, new_losses, new_league_titles, new_European_titles]
        if not all(self._valid_stat(value) for value in updates):
            raise InvalidClubData("Statistics updates must be non-negative integers.")
        self.wins += new_wins
        self.draws += new_draws
        self.losses += new_losses
        self.league_titles += new_league_titles
        self.European_titles += new_European_titles

    def add_player(self, player):
        """Add a player object if it is not already in this club."""
        if not hasattr(player, "name"):
            raise InvalidClubData("A valid player object is required.")
        if any(existing.name == player.name for existing in self.players):
            raise InvalidClubData("Player already exists in this club.")
        self.players.append(player)

    def remove_player(self, player_name):
        """Remove a player by name."""
        for player in self.players:
            if player.name == player_name:
                self.players.remove(player)
                return
        raise InvalidClubData("Player is not in this club.")

    def get_name(self):
        return self.name

    def get_country(self):
        return self.country

    def get_league(self):
        return self.league

    def get_budget(self):
        return self.budget

    def get_wage_budget(self):
        return self.wage_budget

    def get_players(self):
        return self.players

    def get_wins(self):
        return self.wins

    def get_draws(self):
        return self.draws

    def get_losses(self):
        return self.losses

    def get_league_titles(self):
        return self.league_titles

    def get_European_titles(self):
        return self.European_titles

    def __str__(self):
        return (
            f"{self.name} | {self.country} | {self.league} | "
            f"Players: {len(self.players)} | Budget: {self.budget}"
        )
