import pycountry

import soccerdata

class invalid_name(Exception):
    pass

class invalid_age(Exception):
    pass

class invalid_nationality(Exception):
    pass

class invalid_position(Exception):
    pass

class invalid_club(Exception):
    pass

class invalid_attributes(Exception):
    pass

class invalid_goals(Exception):
    pass

class invalid_assists(Exception):
    pass

class invalid_appearances(Exception):
    pass

class invalid_statistics(Exception):
    pass


def check_name(name):
    for i in name:
        if not ("a" <= i.lower() <= "z"):
            return False
        else:
            return True

    if len(name) < 3 or len(name) > 20 or not isinstance(name, str):
        return False
    else:
        return True

def check_age(age):
    if age < 15 or age > 59:
        return False
    else:
        return True

def check_nationality(Nation):
    All_Nationalities = []
    for country in pycountry.countries:
        All_Nationalities.append(country.name.lower())    
    if Nation.lower() not in All_Nationalities:
        return False
    else:
        return True


def check_position(Position):
    all_positions = ["GK", "CB", "RB", "LB", "RM", "LM", "CM", "CDM", "CAM", "ST", "CF", "RW", "LW"]
    if Position not in all_positions:
        return False
    else:
        return True

def check_club(Club):
    All_Clubs = []
    for club in soccerdata.sofifa():
        All_Clubs.append(club)
    if Club in All_Clubs:
        return True 
    else: 
        return False

def check_attributes(Attribute):
    if isinstance(Attribute, int) and not isinstance(Attribute, bool) and Attribute < 100 and Attribute > 0:
        return True
    else:
        return False

def check_goals(goals):
    if isinstance(goals, int) and  not isinstance(goals, bool) and goals >= 0:
        return True
    else:
        return False

def check_assists(assists):
    if isinstance(assists, int) and not isinstance(assists, bool) and assists>= 0:
        return True
    else:
        return False
def check_appearances(appearances):
    if isinstance(appearances, int) and not isinstance(appearances, bool) and appearances >= 0:
        return True
    else:
        return False

def check_statistics(Stat):
    if isinstance(Stat, int) and not isinstance(Stat, bool) and Stat >= 0:
        return True
    else:
        return False


class Players:
    def __init__(self, name, age, nationality, position, club, pace, shooting, passing, dribbling, defending, physical, goals, assists, appearances):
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

    def get_overall(self, pace, shooting, dribbling, defending, physical):
        overall = sum([pace, shooting, dribbling, defending, physical]) / 5
        return overall

    def get_market_value(self, overall, age):
        overall_factor = min(100, max(overall - 40) * 2)

        age_factor = max(0, min(100, 100 - (age - 18) * 5))

        market_value = (overall_factor * 0.7) + (age_factor * 0.3)

        return str(market_value) + "M"

    def update_statistics(self, new_goals=0, new_assists=0, new_pace=0, new_shooting=0, new_dribbling=0, new_defending=0, new_physical=0, new_appearance=0):
        statistics = [new_goals, new_assists, new_pace, new_shooting, new_dribbling, new_dribbling, new_defending, new_physical, new_appearance]

        for stat in statistics:
            if not check_statistics(stat):
                raise invalid_statistics("Statistics must be non-negative integers")

        self.goals = new_goals + self.goals
        self.assists = new_assists + self.assists
        self.pace = new_pace + self.pace
        self.shooting = new_shooting + self.shooting
        self.dribbling = new_dribbling + self.dribbling
        self.defending = new_defending + self.defending
        self.physical = new_physical + self.physical
        self.appearances = new_appearance + self.appearances

    def goal_ratio(self, goals, appearances):
        Goal_ratio = goals / appearances

        return Goal_ratio

    def GA(self, goals, assists):
        GA = goals + assists
        return GA

    def set_name(self, name):
        if check_name(name) == True:
            self.name = name
        else:
            raise invalid_name(""" invalid name:
            the name should be at least 3 characters or at maximum 20 characters and it must contain letters and does not contain any numbers""")

    def set_age(self, age):
        if check_age(age) is True:
            self.age = age
        else:
            raise invalid_age("""Invalid Age: are you sure you put the right age ?
            the normal ages should be minimum 15 years or maximum 59 years for a football player""")

    def set_nationality(self, nationality):
        if check_nationality(nationality) is True:
            self.nationality = nationality
        else:
            raise invalid_nationality("""Invalid Nationality: Please write an existed nationality
            tip: you can check your spelling and rewrite it in a proper way so we can define it""")

    def set_position(self, position):
        if check_position(position) is True:
            self.position = position
        else:
            raise invalid_position("""Invalid Position:
            please only choose one of those [GK, CB, RB, LB, RM, LM, CM, CDM, CAM, ST, CF, RW, LW]""")
    
    def set_club(self, club):
        if check_club(club) is True:
            self.club = club
        else:
            raise invalid_club("""Invalid Club: This is an invalid club
            this club does not exist can you double check the club or check the spelling""")

    def set_pace(self, pace):
        if check_attributes(pace) is True:
            self.pace = pace
        else:
            raise invalid_attributes("""Invalid Pace: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")
    def set_shooting(self, shooting):
        if check_attributes(shooting) is True:
            self.shooting = shooting
        else:
            raise invalid_attributes("""Invalid shooting: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")

    def set_passing(self, passing):
        if check_attributes(passing) is True:
            self.passing = passing
        else:
            raise invalid_attributes("""Invalid passing: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")
        
    def set_dribbling(self, dribbling):
        if check_attributes(dribbling) is True:
            self.dribbling = dribbling
        else:
            raise invalid_attributes("""Invalid dribbling: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")

    def set_defending(self, defending):
        if check_attributes(defending) is True:
            self.defending = defending
        else:
            raise invalid_attributes("""Invalid defending: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")

    def set_physical(self, physical):
        if check_attributes(physical) is True:
            self.physical = physical
        else:
            raise invalid_attributes("""Invalid physical: this is unrealistic attribute:
            typical attributes should be between 1 and 99""")
    def set_goals(self, goals):
        if check_goals(goals) is True:
            self.goals = goals
        else:
            raise invalid_goals("""Invalid goals: goals can not be negative or letters""")
        
    def set_assists(self, assists):
        if check_assists(assists) is True:
            self.assists = assists
        else:
            raise invalid_assists("""Invalid assists: Assists can not be negative or letters""")

    def set_appearances(self, appearances):
        if check_appearances(appearances) is True:
            self.appearances = appearances
        else:
            raise invalid_appearances("""Invalid appearances: Number of appearances can not be negative or letters""")

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def get_nationality(self):
        return self.nationality

    def get_position(self):
        return self.position

    def get_club(self):
        return self.club

    def get_pace(self):
        return self.pace

    def get_shooting(self):
        return self.shooting

    def get_passing(self):
        return self.passing

    def get_dribbling(self):
        return self.dribbling

    def get_defending(self):
        return self.defending

    def get_physical(self):
        return self.physical

    def get_goals(self):
        return self.goals

    def get_assists(self):
        return self.assists

    def get_appearances(self):
        return self.appearances
            