"""Player transfer model and validation helpers."""

from datetime import datetime, date


class InvalidTransferData(ValueError):
    """Raised when transfer information is invalid."""


class Transfer:
    """Represent a player transfer and its contract period."""

    STATUSES = {"accepted", "rejected", "pending"}

    def __init__(
        self, transfer_id, player, selling_club, buying_club,
        transfer_fee, contract_dates, status
    ):
        self.set_transfer_id(transfer_id)
        self.set_player(player)
        self.set_selling_club(selling_club)
        self.set_buying_club(buying_club)
        self.set_transfer_fee(transfer_fee)
        self.set_contract_dates(contract_dates)
        self.set_status(status)

    @staticmethod
    def _valid_text(value):
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def _parse_date(value):
        if not isinstance(value, str):
            raise InvalidTransferData("Contract dates must be text in DD.MM.YYYY format.")
        try:
            return datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError as error:
            raise InvalidTransferData("Invalid contract date. Use DD.MM.YYYY.") from error

    def set_transfer_id(self, transfer_id):
        if not isinstance(transfer_id, str) or len(transfer_id) != 9:
            raise InvalidTransferData("Transfer ID must contain exactly 9 characters.")
        if not transfer_id[0].isalpha() or not any(char.isdigit() for char in transfer_id):
            raise InvalidTransferData("Transfer ID must start with a letter and contain digits.")
        self.transfer_id = transfer_id

    def set_player(self, player):
        if not self._valid_text(player):
            raise InvalidTransferData("Player name cannot be empty.")
        self.player = player.strip()

    def set_selling_club(self, selling_club):
        if not self._valid_text(selling_club):
            raise InvalidTransferData("Selling club cannot be empty.")
        self.selling_club = selling_club.strip()

    def set_buying_club(self, buying_club):
        if not self._valid_text(buying_club):
            raise InvalidTransferData("Buying club cannot be empty.")
        self.buying_club = buying_club.strip()

    def set_transfer_fee(self, transfer_fee):
        if not isinstance(transfer_fee, int) or isinstance(transfer_fee, bool) or transfer_fee < 0:
            raise InvalidTransferData("Transfer fee must be a non-negative integer.")
        self.transfer_fee = transfer_fee

    def set_contract_dates(self, contract_dates):
        if not isinstance(contract_dates, list) or len(contract_dates) != 2:
            raise InvalidTransferData("Contract dates must contain a start date and an end date.")
        start_date = self._parse_date(contract_dates[0])
        end_date = self._parse_date(contract_dates[1])
        if end_date <= start_date:
            raise InvalidTransferData("Contract end date must be after its start date.")
        self.contract_dates = [contract_dates[0], contract_dates[1]]

    def set_status(self, status):
        if not isinstance(status, str) or status.lower() not in self.STATUSES:
            raise InvalidTransferData("Status must be Accepted, Rejected or Pending.")
        self.status = status.lower()

    def get_length_of_contract(self, contract_dates=None):
        """Return the contract duration as (years, remaining months)."""
        dates = self.contract_dates if contract_dates is None else contract_dates
        start = self._parse_date(dates[0])
        end = self._parse_date(dates[1])
        months = (end.year - start.year) * 12 + end.month - start.month
        if end.day < start.day:
            months -= 1
        return months // 12, months % 12

    def get_remaining_days(self):
        """Return the number of calendar days until the contract ends."""
        end_date = self._parse_date(self.contract_dates[1])
        return (end_date - date.today()).days

    def __str__(self):
        return (
            f"{self.transfer_id} | {self.player} | {self.selling_club} -> "
            f"{self.buying_club} | Fee: {self.transfer_fee} | "
            f"Status: {self.status} | Contract: {self.contract_dates[0]} - "
            f"{self.contract_dates[1]}"
        )
