from .errors import LoanLimitReached
class Member:
    MAX_LOANS = 3

    def __init__(self, member_id: str, name: str):
        self.member_id = member_id
        self.name = name
        self._loans = []

    @property
    def active_loans(self):
        return self._loans.copy()

    @property
    def active_loan_count(self) -> int:
        return len(self._loans)

    def can_borrow(self) -> bool:
        return self.active_loan_count < self.MAX_LOANS

    def add_loan(self, loan) -> None:
        if loan in self._loans:
            raise ValueError("this loan already exists")
        if not self.can_borrow():
            raise LoanLimitReached("member has reached the maximum loan limit")
        self._loans.append(loan)

    def remove_loan(self, loan) -> None:
        if loan not in self._loans:
            raise ValueError("this loan doesn't belong to this member.")
        self._loans.remove(loan)

    def __str__(self) -> str:
        return f"member {self.name} (ID: {self.member_id})"
