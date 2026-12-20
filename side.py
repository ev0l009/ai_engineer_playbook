from dataclasses import dataclass, field
from typing import ClassVar
import math

@dataclass(frozen=True)
class Transaction:
    ...

@dataclass
class Account:
    VALID_ACC_TYPES: ClassVar[tuple[str,...]] = (
        "savings",
        "current",
        "business"
    )

    _account_id: str = field(repr=False)
    _owner: str = field(repr=False)
    _account_type: str = field(repr=False)
    _balance: int | float = field(repr=False)
    _transactions: list[Transaction] = field(default_factory=list, repr=False)
    _is_active: bool = field(default=True, repr=False)

    def __post_init__(self):
        if not isinstance(self._account_id, str) or not self._account_id.strip():
            raise ValueError("Account ID must be a non-empty string")
        self._account_id = self._account_id.strip()

        if not isinstance(self._owner, str) or not self._owner.strip():
            raise ValueError("Account ID must be a non-empty string")
        self.owner = self._owner.strip()

        if not isinstance(self._account_type, str) or not self._account_type.strip():
            raise ValueError(f"Account type must be one of [{self.VALID_ACC_TYPES}]")
        self.account_type = self._account_type.strip()

        if isinstance(self._balance, bool) or not isinstance(self._balance, (int, float)) or not math.isfinite(self._balance) or self._balance < 0:
            raise ValueError("Account balance must be a finite non-negative number.")
        self.balance = self._balance

        if not isinstance(self._transactions, list):
            raise ValueError("Transactions must be a list.")
        self.transactions = self._transactions

        if not isinstance(self._is_active, bool):
            raise ValueError("Account status must be a boolean.")
        self.is_active = self._is_active

    @property
    def account_id(self):
        return self._account_id