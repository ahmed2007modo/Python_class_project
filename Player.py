"""Player model and validation helpers."""

class InvalidPlayerData(ValueError):
    """Raised when player information is invalid."""


class Players:
    """Represent a football player and their performance statistics."""

    POSITIONS = {
        "GK", "CB", "RB", "LB", "RM", "LM", "CM",
        "CDM", "CAM", "ST", "CF", "RW", "LW"
    }

    def __init__(
        self, name, age, nationality, position, club, pace, shooting,
        passing, dribbling, defending, physical, goals, assists, appearances
    ):
        self.set_name(name)
        self.set_age(age)
        self.set_nationality(nationality)
        self.set_position(position)
        self.set_club(club)
        self.set_pace(pace)
        self.set_shooting(shooting)
        self.set_passing(passing)
        self.set_dribbling(dribbling)
        self.set_defending(defending)
        self.set_physical(physical)
        self.set_goals(goals)
        self.set_assists(assists)
        self.set_appearances(appearances)

    @staticmethod
    def _valid_text(value):
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def _valid_non_negative_integer(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0

    @staticmethod
    def _valid_attribute(value):
        return isinstance(value, int) and not isinstance(value, bool) and 1 <= value <= 99

    def get_overall(self):
        """Return the average of the five core outfield attributes."""
        attributes = [
            self.pace, self.shooting, self.passing,
            self.dribbling, self.defending, self.physical
        ]
        return sum(attributes) / len(attributes)

    def get_market_value(self):
        """Return a simple estimated market value in millions."""
        overall_factor = max(0, min(100, (self.get_overall() - 40) * 2))
        age_factor = max(0, min(100, 100 - (self.age - 18) * 5))
        value = (overall_factor * 0.7) + (age_factor * 0.3)
        return f"{value:.2f}M"

    def update_statistics(
        self, new_goals=0, new_assists=0, new_pace=0, new_shooting=0,
        new_dribbling=0, new_defending=0, new_physical=0, new_appearance=0
    ):
        """Add non-negative values to the player's existing statistics."""
        updates = [
            new_goals, new_assists, new_pace, new_shooting,
            new_dribbling, new_defending, new_physical, new_appearance
        ]
        if not all(self._valid_non_negative_integer(value) for value in updates):
            raise InvalidPlayerData("Statistics updates must be non-negative integers.")

        if self.pace + new_pace > 99 or self.shooting + new_shooting > 99:
            raise InvalidPlayerData("Player attributes cannot exceed 99.")
        if self.dribbling + new_dribbling > 99 or self.defending + new_defending > 99:
            raise InvalidPlayerData("Player attributes cannot exceed 99.")
        if self.physical + new_physical > 99:
            raise InvalidPlayerData("Player attributes cannot exceed 99.")

        self.goals += new_goals
        self.assists += new_assists
        self.pace += new_pace
        self.shooting += new_shooting
        self.dribbling += new_dribbling
        self.defending += new_defending
        self.physical += new_physical
        self.appearances += new_appearance

    def goal_ratio(self, goals=None, appearances=None):
        """Return goals per appearance; return zero if there are no appearances."""
        goals = self.goals if goals is None else goals
        appearances = self.appearances if appearances is None else appearances
        if not self._valid_non_negative_integer(goals):
            raise InvalidPlayerData("Goals must be a non-negative integer.")
        if not self._valid_non_negative_integer(appearances):
            raise InvalidPlayerData("Appearances must be a non-negative integer.")
        return goals / appearances if appearances else 0

    def GA(self, goals=None, assists=None):
        """Return the total number of goals and assists."""
        goals = self.goals if goals is None else goals
        assists = self.assists if assists is None else assists
        if not self._valid_non_negative_integer(goals):
            raise InvalidPlayerData("Goals must be a non-negative integer.")
        if not self._valid_non_negative_integer(assists):
            raise InvalidPlayerData("Assists must be a non-negative integer.")
        return goals + assists

    def set_name(self, name):
        if not self._valid_text(name) or len(name.strip()) < 3 or len(name.strip()) > 60:
            raise InvalidPlayerData("Player name must contain 3 to 60 characters.")
        self.name = name.strip()

    def set_age(self, age):
        if not isinstance(age, int) or isinstance(age, bool) or not 15 <= age <= 59:
            raise InvalidPlayerData("Player age must be an integer between 15 and 59.")
        self.age = age

    def set_nationality(self, nationality):
        if not self._valid_text(nationality):
            raise InvalidPlayerData("Nationality cannot be empty.")
        self.nationality = nationality.strip()

    def set_position(self, position):
        if not isinstance(position, str) or position.upper() not in self.POSITIONS:
            raise InvalidPlayerData(f"Position must be one of: {', '.join(sorted(self.POSITIONS))}.")
        self.position = position.upper()

    def set_club(self, club):
        if not self._valid_text(club):
            raise InvalidPlayerData("Club name cannot be empty.")
        self.club = club.strip()

    def _set_attribute(self, attribute, value):
        if not self._valid_attribute(value):
            raise InvalidPlayerData(f"{attribute} must be an integer between 1 and 99.")
        setattr(self, attribute, value)

    def set_pace(self, pace):
        self._set_attribute("pace", pace)

    def set_shooting(self, shooting):
        self._set_attribute("shooting", shooting)

    def set_passing(self, passing):
        self._set_attribute("passing", passing)

    def set_dribbling(self, dribbling):
        self._set_attribute("dribbling", dribbling)

    def set_defending(self, defending):
        self._set_attribute("defending", defending)

    def set_physical(self, physical):
        self._set_attribute("physical", physical)

    def set_goals(self, goals):
        if not self._valid_non_negative_integer(goals):
            raise InvalidPlayerData("Goals must be a non-negative integer.")
        self.goals = goals

    def set_assists(self, assists):
        if not self._valid_non_negative_integer(assists):
            raise InvalidPlayerData("Assists must be a non-negative integer.")
        self.assists = assists

    def set_appearances(self, appearances):
        if not self._valid_non_negative_integer(appearances):
            raise InvalidPlayerData("Appearances must be a non-negative integer.")
        self.appearances = appearances

    def __str__(self):
        return (
            f"{self.name} | Age: {self.age} | {self.position} | {self.club} | "
            f"Goals: {self.goals} | Assists: {self.assists}"
        )
