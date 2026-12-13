import soccerdata

class invalid_match_id(Exception):
    pass

class invalid_Club(Exception):
    pass

class invalid_date(Exception):
    pass

class invalid_goals(Exception):
    pass

class invalid_competitions(Exception):
    pass

def check_id(id):   #first letter should be always letter and the id must contain both letters and numbers and it has always fixed length of 9 characters
    checking_number = False
    checking_letter = False

    for i in id:
        if "0" <= i <= "9":
            checking_number = True

        if ("a" <= i.lower() <= "z"):
            checking_letter = True

    if not ("a" <= id[0].lower() <= "z") or checking_number is False or checking_letter is False or len(id) != 9:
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

    
def check_date(date):

        if not isinstance(date, str):
            return False

        date = date.split(".")

        if len(date) != 3:
            return False

        if not date[0].isdigit() or not date[1].isdigit() or not date[2].isdigit():
            return False

        day = int(date[0])
        month = int(date[1])
        year = int(date[2])

        if day < 1 or day > 31:
            return False
        elif month < 1 or month > 12:
            return False
        elif year < 1850 or year > 2100:
            return False
        else:
            return True
        
def check_goals(goals):
    if isinstance(goals, int) and  not isinstance(goals, bool) and goals >= 0:
        return True
    else:
        return False

def check_competition(competition):
    All_competiton = ["Champions_league", "Europa League", "Confrence League"]
    for league in soccerdata.SoFIFA.available_leagues():
        All_competiton.append(league.lower())

    if competition.lower() in All_competiton:
        return True
    else:
        return False

class match:
    def __init__(self, match_id, home_club, away_club, match_date, home_goals, away_goals, competition):
        self.set_match_id(match_id)
        self.set_home_club(home_club)
        self.set_away_club(away_club)
        self.set_match_date(match_date)
        self.set_home_goals(home_goals)
        self.set_away_goals(away_goals)
        self.set_competition(competition)

    def set_match_id(self, match_id):
        if check_id(match_id) is True:
            self.match_id = match_id
        else:
            raise invalid_match_id("""This match_ID is not available""")

    def set_home_club(self, home_club):
        if check_club(home_club) is True:
            self.home_club = home_club
        else:
            raise invalid_Club("""this club is not available""")
        
    def set_away_club(self, away_club):
        if check_club(away_club) is True:
            self.away_club = away_club
        else:
            raise invalid_Club("""this club is not available""")

    def set_match_date(self, match_date):
        if check_date(match_date) is True:
            self.match_date = match_date
        else:
            raise invalid_date("""Invalid date format""")
    
    def set_home_goals(self, home_goals):
        if check_goals(home_goals) is True:
            self.home_goals = home_goals
        else:
            raise invalid_goals("""The goals format is not True""")

    def set_away_goals(self, away_goals):
        if check_goals(away_goals) is True:
            self.away_goals = away_goals
        else:
            raise invalid_goals("""The goals format is not True""")

    def set_competition(self, competition):
        if check_competition(competition) is True:
            self.competition = competition
        else:
            raise invalid_competitions("""this competition is not available""")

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