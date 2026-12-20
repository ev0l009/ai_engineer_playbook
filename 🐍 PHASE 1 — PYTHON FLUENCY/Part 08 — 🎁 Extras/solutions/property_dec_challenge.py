Challenge 1: Execution Tracing
1.  Setter executed
    Getter executed
    Setter executed
    Getter executed

2. Twice (whenever `wallet.balance` is called)

3. Twice (when the `wallet` object was created and during assignments to `self.balance`)

4. It invokes the setter

5. The setter raises a ValueError.


Challenge 2: Identify and Correct the Bugs
1.  - Initialization bypasses the property setters.
    - RecursionError in name.getter
    - Invalid values allowed for name property
    - Wrong value compared with zero in salary.getter & possibly invalid values permitted
    - RecursionError in salary.setter

2.  - No validation in or call setters in __init__(). 
    - name.getter returns self.name, a call to itself, hence a recursive loop
    - Missing validation in name.setter
    - self.salary < 0 instead of value < 0. Missing type checks could allow strings and umwanted numerical values.
    - salary.setter assigns `value` to self.salary (a call to itself) instead of self._salary (the backing attribute.)

import math

class Employee:
    def __init__(self, name: str, salary: int | float) -> None:
        self.name = name
        self.salary = salary

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip().title()

    @property
    def salary(self) -> int | float:
        return self._salary

    @salary.setter
    def salary(self, value: int | float) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value < 0
        ):
            raise ValueError("Salary must be a finite non-negative number.")
        self._salary = value

    @property
    def annual_salary(self) -> int | float:
        return self.salary * 12

Because giving annual_salary a backing attribute would require updating two states and so could allow stale attribute values.


Challenge 3: Design Decisions

A. An account has a full_name value derived from its first and last names.
Ans -> Use @property because full_name is derived from first and last names with no other arguments needed.

B. An account needs to transfer money to another account.
Ans -> Use a regular method because many arguments are involved and multi-step processing is required.

C. A product has a selling price that must never be negative.
Ans -> Use @property with setter to enforce non-negative invariants

D. A transaction needs to generate a PDF receipt.
Ans -> A regular method because an artifact or an output file is generated

E. A user object needs to expose its age, calculated from its date of birth.
Ans -> Use @property since age can be derived/calculated from date of birth

F. An account needs to retrieve its transaction history from an external API.
Ans -> Use a regular method since this is an API call




Challenge 4: Build a Validated Account Model
from typing import ClassVar
import math


class Account:
    VALID_ACC_TYPES: ClassVar[tuple[str, ...]] = (
        "savings",
        "current",
        "business"
    )

    def __init__(
        self,
        account_id: str,
        account_name: str,
        balance: int | float,
        account_type: str
    ) -> None:

        if not isinstance(account_id, str) or not account_id.strip():
            raise ValueError("Account ID must be a non-empty string.")

        self._account_id = account_id.strip()

        self.account_name = account_name
        self.balance = balance
        self.account_type = account_type

    @property
    def account_id(self) -> str:
        return self._account_id

    @property
    def account_name(self) -> str:
        return self._account_name

    @account_name.setter
    def account_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Account name must be a non-empty string.")

        self._account_name = value.strip()

    @property
    def balance(self) -> int | float:
        return self._balance

    @balance.setter
    def balance(self, value: int | float) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value < 0
        ):
            raise ValueError(
                "Balance must be a finite non-negative number."
            )

        self._balance = value

    @property
    def account_type(self) -> str:
        return self._account_type

    @account_type.setter
    def account_type(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Account type must be a non-empty string.")

        normalized_type = value.strip().lower()

        if normalized_type not in self.VALID_ACC_TYPES:
            raise ValueError(
                f"Account type must be one of: {self.VALID_ACC_TYPES}"
            )

        self._account_type = normalized_type

    @property
    def is_funded(self) -> bool:
        return self.balance > 0



'''1. Strengths:
    -> proper use of @property to make items, total and items_count read-only(through the property interface) 
    -> using add_item() to update self._items

2. Weaknesses:
    -> Arbitrary items can be appended to self._cart through add_items() since there is no validation causing the properties - total() and item_count() - to raise exceptions.
    -> self._items can be assigned an invalid value or state after initialization triggering exceptions in properties - total() and item_count()

3. No, self.items can still change if it's underlying attribute(_items) is mutated.

4. They should be properties because their values can be derived/computed from self.items.

5. No. Adding a setter to total would lead to unnecessary complexity and possible stale values as 2 states would need to be tracked.

6. -> Create a static method that runs whenever items are added to the cart so it handles validation.
   -> Create a model or typed dict for item so it has an expected structure.'''

from typing import TypedDict
import math


class Item(TypedDict):
    name: str
    price: int | float
    quantity: int


class ShoppingCart:
    def __init__(self) -> None:
        self._items: list[Item] = []

    @property
    def items(self) -> tuple[Item, ...]:
        return tuple(dict(item) for item in self._items)

    @property
    def total(self) -> int | float:
        return sum(
            item["price"] * item["quantity"]
            for item in self._items
        )

    @property
    def item_count(self) -> int:
        return len(self._items)

    @staticmethod
    def _validate_item(item: Item) -> Item:
        if not isinstance(item, dict):
            raise ValueError("Item must be a dictionary.")

        if set(item) != {"name", "price", "quantity"}:
            raise ValueError("Invalid item structure.")

        if not isinstance(item["name"], str) or not item["name"].strip():
            raise ValueError("Item name must be a non-empty string.")

        price = item["price"]

        if (
            isinstance(price, bool)
            or not isinstance(price, (int, float))
            or not math.isfinite(price)
            or price <= 0
        ):
            raise ValueError("Price must be a finite positive number.")

        quantity = item["quantity"]

        if (
            isinstance(quantity, bool)
            or not isinstance(quantity, int)
            or quantity <= 0
        ):
            raise ValueError("Quantity must be a positive integer.")

        return {
            "name": item["name"].strip(),
            "price": price,
            "quantity": quantity
        }

    def add_item(self, item: Item) -> None:
        validated_item = self._validate_item(item)
        self._items.append(validated_item)