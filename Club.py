import soccerdata
import pycountry

class invalid_club_name(Exception):
    pass

class invalid_country(Exception):
    pass

class invalid_league(Exception):
    pass

class invalid_budget(Exception):
    pass

class invalid_wage_budget(Exception):
    pass

class invalid_players(Exception):
    pass

class invalid_statistics(Exception):
    pass

def check_club_name(Club):
    All_Clubs = []
    for club in soccerdata.sofifa():
        All_Clubs.append(club)
    if Club in All_Clubs:
        return True 
    else: 
        return False

def check_country(country):
    All_countries = []
    for country in pycountry.countries:
        All_countries.append(country.name.lower())    
    if country.lower() not in All_countries:
        return False
    else:
        return True

def check_league_name(League):
    All_Leagues = []
    for league in soccerdata.SoFIFA.available_leagues():
        All_Leagues.append(league.lower())

    if League.lower() in All_Leagues:
        return True
    else:
        return False

def check_money(Money):
    if not isinstance(Money, int) or isinstance(Money, bool):
        return False
    else:
        return True

def check_player_name(Player):
    All_Players = []
    for player in soccerdata.SoFIFA().read_players().index:
        All_Players.append(player)

    if Player in All_Players:
        return True
    else:
        return False
    
def check_statistics(Stat):
    if isinstance(Stat, int) and not isinstance(Stat, bool) and Stat >= 0:
        return True
    else:
        return False
    

class club:
    def __init__(self, name, country, league, budget, wage_budget, players, wins, draws, losses, league_titles, European_titles):
        self.set_name(name)
        self.set_country(country)
        self.set_league(league)
        self.set_budget(budget)
        self.set_wage_budget(wage_budget)
        self.set_players(players)
        self.set_wins(wins)
        self.set_draw(draws)
        self.set_losses(losses)
        self.set_league_titles(league_titles)
        self.set_European_titles(European_titles)




    def set_name(self, name):
        if check_club_name is True:
            self.name = name
        else:
            raise invalid_club_name("there is no club with this name can you make sure from the name you gave")

    def set_country(self, country):
        if check_country is True:
            self.country = country
        else:
            raise invalid_country("The country you wrote does not exist can you make sure that the country already exist or you can try to check the spelling")

    def set_league(self, league):
        if check_league_name is True:
            self.league = league
        else:
            raise invalid_league("""There is no league with this name:
            you can re-check the league whether it exists or not or give us """)
        
    def set_budget(self, budget):
        if check_money(budget) is True:
            self.budget = budget
        else:
            raise invalid_budget("""Error: can not identify the budget:
            your budget format might not be correct make sure it is only numbers""")

    def set_wage_budget(self, wage_budget):
        if check_money(wage_budget) is True:
            self.wage_budget = wage_budget
        else:
            raise invalid_budget("""Error: can not identify the budget:
            your budget format might not be correct make sure it is only numbers""")
            


    def set_players(self, players):
        if check_player_name(players) is True:
            self.players = players
        else:
            raise invalid_players("""Invalid Players: this player does not exist""")

    def set_wins(self, wins):
        if check_statistics(wins) is True:
            self.wins = wins
        else:
            raise invalid_statistics("""Error: invalid format you can only store the data here only in numbers""")

    def set_losses(self, losses):
        if check_statistics(losses) is True:
            self.losses = losses
        else:
            raise invalid_statistics("""Error: invalid format you can only store the data here only in numbers""")

    def set_draw(self, draws):
        if check_statistics(draws) is True:
            self.draws = draws
        else:
            raise invalid_statistics("""Error: invalid format you can only store the data here only in numbers""")

    def set_league_titles(self, league_titles):
        if check_statistics(league_titles) is True:
            self.league_titles = league_titles
        else:
            raise invalid_statistics("""Error: invalid format you can only store the data here only in numbers""")

    def set_European_titles(self, European_titles):
        if check_statistics(European_titles) is True:
            self.European_titles = European_titles
        else:
            raise invalid_statistics("""Error: invalid format you can only store the data here only in numbers""")

    def update_statistics(self, new_wins=0, new_draws=0, new_losses=0,new_league_titles=0, new_European_titles=0):
        statistics = [new_wins, new_draws, new_losses, new_league_titles, new_European_titles]

        for stat in statistics:
            if check_statistics(stat) is False:
                raise invalid_statistics("Statistics must be non-negative integers")
        self.wins = self.wins + new_wins
        self.draws = self.draws + new_draws
        self.losses = self.losses + new_losses
        self.league_titles = self.league_titles + new_league_titles
        self.European_titles = self.European_titles + new_European_titles

    def add_player(self, player):
        if check_player_name([player]) is True:
            if player not in self.players:
                self.players.append(player)
            else:
                raise invalid_players("Player already exists in this club")
        else:
            raise invalid_players("Player does not exist")

    def remove_player(self, player):
        if player in self.players:
            self.players.remove(player)
        else:
            raise invalid_players("Player is not in this club")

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