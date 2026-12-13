"""Football match model and validation helpers."""

from datetime import datetime


class InvalidMatchData(ValueError):
    """Raised when match information is invalid."""


class Match:
    """Represent a football match and its result."""

    def __init__(
        self, match_id, home_club, away_club, match_date,
        home_goals, away_goals, competition
    ):
        self.set_match_id(match_id)
        self.set_home_club(home_club)
        self.set_away_club(away_club)
        self.set_match_date(match_date)
        self.set_home_goals(home_goals)
        self.set_away_goals(away_goals)
        self.set_competition(competition)

    @staticmethod
    def _valid_text(value):
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def _valid_goals(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0

    def set_match_id(self, match_id):
        if not isinstance(match_id, str) or len(match_id) != 9:
            raise InvalidMatchData("Match ID must contain exactly 9 characters.")
        if not match_id[0].isalpha() or not any(char.isdigit() for char in match_id):
            raise InvalidMatchData("Match ID must start with a letter and contain digits.")
        self.match_id = match_id

    def set_home_club(self, home_club):
        if not self._valid_text(home_club):
            raise InvalidMatchData("Home club cannot be empty.")
        self.home_club = home_club.strip()

    def set_away_club(self, away_club):
        if not self._valid_text(away_club):
            raise InvalidMatchData("Away club cannot be empty.")
        self.away_club = away_club.strip()

    def set_match_date(self, match_date):
        if not isinstance(match_date, str):
            raise InvalidMatchData("Match date must be text in DD.MM.YYYY format.")
        try:
            datetime.strptime(match_date, "%d.%m.%Y")
        except ValueError as error:
            raise InvalidMatchData("Invalid date. Use a real date in DD.MM.YYYY format.") from error
        self.match_date = match_date

    def set_home_goals(self, home_goals):
        if not self._valid_goals(home_goals):
            raise InvalidMatchData("Home goals must be a non-negative integer.")
        self.home_goals = home_goals

    def set_away_goals(self, away_goals):
        if not self._valid_goals(away_goals):
            raise InvalidMatchData("Away goals must be a non-negative integer.")
        self.away_goals = away_goals

    def set_competition(self, competition):
        if not self._valid_text(competition):
            raise InvalidMatchData("Competition cannot be empty.")
        self.competition = competition.strip()

    def get_match_id(self):
        return self.match_id

    def get_home_club(self):
        return self.home_club

    def get_away_club(self):
        return self.away_club

    def get_match_date(self):
        return self.match_date

    def get_home_goals(self):
        return self.home_goals

    def get_away_goals(self):
        return self.away_goals

    def get_competition(self):
        return self.competition

    def __str__(self):
        return (
            f"{self.match_id}: {self.home_club} {self.home_goals}-"
            f"{self.away_goals} {self.away_club} | {self.match_date} | "
            f"{self.competition}"
        )
