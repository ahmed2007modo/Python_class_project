import soccerdata
import datetime

class invalid_transfer_id(Exception):
    pass

class invalid_player(Exception):
    pass

class invalid_club(Exception):
    pass 

class invalid_money(Exception):
    pass

class invalid_contract_dates(Exception):
    pass

class invalid_status(Exception):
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

def check_player_name(Player):
    All_Players = []
    for player in soccerdata.SoFIFA().read_players().index:
        All_Players.append(player)

    if Player in All_Players:
        return True
    else:
        return False

def check_club_name(Club):
    All_Clubs = []
    for club in soccerdata.sofifa():
        All_Clubs.append(club)
    if Club in All_Clubs:
        return True 
    else: 
        return False

def check_money(money):
    if isinstance(money, int) and not isinstance(money, bool):
        return True
    else:
        return False

def check_contract_dates(Contract_dates):
    if not isinstance(Contract_dates, list):
        return False

    if len(Contract_dates) != 2:
        return False

    previous_date = None

    for i in Contract_dates:

        if not isinstance(i, str):
            return False

        date = i.split(".")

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

        if previous_date is not None:
            if year < previous_date[2]:
                return False
            elif year == previous_date[2] and month < previous_date[1]:
                return False
            elif year == previous_date[2] and month == previous_date[1] and day <= previous_date[0]:
                return False

        previous_date = [day, month, year]

    return True

def check_status(status):
    if status.lower() not in ["accepted", "rejected", "pending"]:
        return False
    else:
        return True 
    

class Transfer:
    def __init__(self, transfer_id, player, selling_club, buying_club, transfer_fee, contract_dates, status):
        self.set_transfer_id(transfer_id)
        self.set_player(player)
        self.set_selling_club(selling_club)
        self.set_buying_club(buying_club)
        self.set_transfer_fee(transfer_fee)
        self.set_contract_dates(contract_dates)
        self.set_status(status)


    def set_transfer_id(self, transfer_id):
        if check_id(transfer_id) is True:
            self.transfer_id = transfer_id
        else:
            raise invalid_transfer_id("""This is not real id: 
            the ID must be 9 characters and the first letter should be always letter and the id should be mix between letters and numbers""")

    def set_player(self, player):
        if check_player_name(player) is True:
            self.player = player
        else:
            raise invalid_player("""this is not a real player please check your spelling""")

    def set_selling_club(self, selling_club):
        if check_club_name(selling_club) is True:
            self.selling_club = selling_club
        else:
            raise invalid_club("""this club does not exist""")
        
    def set_buying_club(self, buying_club):
        if check_club_name(buying_club) is True:
            self.buying_club = buying_club
        else:
            raise invalid_club("""this club does not exist""")

    def set_transfer_fee(self, transfer_fee):
        if check_money(transfer_fee) is True:
            self.transfer_fee = transfer_fee
        else:
            raise invalid_money("""The format that you have used is undefined please only use numbers""")

    def set_contract_dates(self, contract_dates):
        if check_contract_dates(contract_dates) is True:
            self.contract_dates = contract_dates
        else:
            raise invalid_contract_dates("""Invalid Format the normal format is DD.MM.YYYY""")

    def set_status(self, status):
        if check_status(status) is True:
            self.status = status
        else:
            raise invalid_status("""The status should be only Accepted or Pending or Reject""")

    def get_length_of_contract(self, contract_dates):

        start_date = contract_dates[0].split(".")
        end_date = contract_dates[1].split(".")

        start_day = int(start_date[0])
        start_month = int(start_date[1])
        start_year = int(start_date[2])

        end_day = int(end_date[0])
        end_month = int(end_date[1])
        end_year = int(end_date[2])

        total_months = (end_year - start_year) * 12 + (end_month - start_month)

        if end_day < start_day:
            total_months -= 1

        years = total_months // 12
        months = total_months % 12

        return years, months
    def get_remaining_days(self):

        contract_dates = self.contract_dates

        end_date = contract_dates[1].split(".")

        end_day = int(end_date[0])
        end_month = int(end_date[1])
        end_year = int(end_date[2])

        today = datetime.date.today()

        today_day = today.day
        today_month = today.month
        today_year = today.year

        remaining_years = end_year - today_year
        remaining_months = end_month - today_month
        remaining_days = end_day - today_day

        if remaining_days < 0:
            remaining_months -= 1
            remaining_days += 30

        if remaining_months < 0:
            remaining_years -= 1
            remaining_months += 12

        total_days = (remaining_years * 365) + (remaining_months * 30) + remaining_days

        return total_days
    def get_transfer_id(self):
        return self.transfer_id

    def get_player(self):
        return self.player

    def get_selling_club(self):
        return self.selling_club

    def get_buying_club(self):
        return self.buying_club

    def get_transfer_fee(self):
        return self.transfer_fee

    def get_contract_dates(self):
        return self.contract_dates

    def get_status(self):
        return self.status