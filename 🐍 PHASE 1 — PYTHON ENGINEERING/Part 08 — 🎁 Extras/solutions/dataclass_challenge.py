'''PART 1 — COMPREHENSION AND EXECUTION TRACING
Challenge 1 - Solutions:
Q1. __init__(), __eq__(), __repr__()
Q2. __post_init__() executes after __init__()
Q3. The statements are redundant. __post_init__() should contain validation as attributes have already been assigned in the generated __init__().
Q4. 4500.0
Q5. An AttributeError is raised because the total property has no setter, hence it is read-only.
Q6. No. total is computed as it is derived from self.price and self.quantity. It is not an attribute.
Q7. No, adding total as an attribute would introduce unnecessary complexity as state has to be tracked in 2 places. Instead, use @property to derive total from price and quantity.

What needs fixing
Q4 output (4500 vs 4500.0): price is passed as 1500 (int) and quantity is 3 (int), and __post_init__ does not cast price to float. Multiplying 1500 * 3 produces 4500 (int), not 4500.0.

Q5 execution (product.quantity = 5 then print(product.total)): product.quantity = 5 mutates the regular quantity field (which has no setter blocking reassignment), not total. That succeeds, and print(product.total) then computes 1500 * 5 and prints 7500 (an AttributeError would only happen if you tried product.total = ...).

Correction
Q1: __init__(), __repr__(), and __eq__() (by default in @dataclass).

Q2: __post_init__() executes after the generated __init__().

Q3: Self-assignments (self.price = self.price, self.quantity = self.quantity) are no-ops here—they overwrite each field with its own current value without validating or transforming anything.

Q4: Prints 4500 (1500 * 3).

Q5: product.quantity = 5 updates quantity to 5, and print(product.total) outputs 7500 (1500 * 5). Assigning to product.total directly would raise AttributeError because total is read-only.

Q6: No. total is a @property descriptor computed on access from self.price * self.quantity, not stored as a field in the instance dictionary.

Q7: No. Storing total as a field duplicates state and risks total becoming stale or inconsistent whenever price or quantity changes.




Challenge 2 - Solutions:
Q1. No. __post_init__() is mostly redundant. It would be better use either __post_init__() or @property.setter
Q2. It generates an __init__() method that runs self.balance = balance, triggering the balance setter
Q3. Yes, it runs before __post_init__(), so nothing obstructs it
Q4. The initializer runs and calls self.balance triggering the balance setter which validates the balance field value (500) which it assigns to a backing attribute successfully. The post initializer method is bypassed.
Q5. The initializer runs and calls self.balance triggering the balance setter which validates the balance field value (-500). This will be unsuccessful and will raise a ValueError as -500 is less than 0. The post initializer method is bypassed.
Q6. The property setter is responsible for validation of object field values and enforcement of field invariants
Q7. Using the post initializer and property setter would usually mean the post intializer is ignored or even a FrozenInstanceError could be triggered when dealing with frozen dataclasses.

What needs fixing
Q1 (Validity): The code is valid Python (it runs without a syntax or definition error), even though self.balance = self.balance in __post_init__ is redundant. Preferring one mechanism over combining both unnecessarily is a design point, not invalid code.

Q4 & Q5 (__post_init__ is not bypassed): __post_init__ does run after the generated __init__ in both cases. For Account(500), __init__ calls the setter (setting self._balance = 500), and then __post_init__ runs self.balance = self.balance (which calls the getter to get 500 and the setter to set self._balance = 500). For Account(-500), __init__ calls the setter first and raises ValueError("Negative balance") immediately, so __post_init__ never executes because the exception aborts construction.

Q7 (Why this pattern is more complicated): Combining @dataclass fields with @property + @<prop>.setter adds complexity because descriptor methods and dataclass field metadata interact subtly (for example, frozen=True blocks attribute writes unless object.__setattr__ is used, default values/field introspection can behave unexpectedly around descriptors, and two places handle state/validation).

Correction
Q1: Yes, the implementation is valid and runs—though self.balance = self.balance in __post_init__ is redundant here because the setter already ran during __init__.

Q2: @dataclass records balance as a dataclass field and generates __init__(self, balance: float) that assigns self.balance = balance. Later, defining @property def balance and @balance.setter places the descriptor on the class so self.balance = balance inside __init__ dispatches to the setter.

Q3: Yes. The generated __init__ runs and assigns self.balance = balance, invoking the setter before __post_init__ is called.

Q4: Account(500) runs __init__ -> calls balance setter (500 is valid, sets self._balance = 500) -> calls __post_init__, which reads self.balance via getter (500) and writes it back via setter (self._balance = 500).

Q5: Account(-500) runs __init__ -> calls balance setter -> -500 < 0 raises ValueError("Negative balance"), interrupting initialization before __post_init__ runs.

Q6: During initialization, the property setter intercepts self.balance = balance to validate the initial value and store it in the backing attribute (self._balance) rather than letting raw unvalidated data in.

Q7: Mixing @dataclass with @property + setter is more complex than a plain @dataclass because you split logic across dataclass generation and descriptor descriptors, making frozen=True, field defaults/introspection, and attribute assignment rules harder to reason about.




PART 2 — DEBUGGING AND CODE REVIEW
Challenge 3: Find all the bugs

1. -> every object instance shares the same bonus list attribute and any can mutate it
   -> potentially invalid field values are permitted
   -> infinite recursive loop at name property getter

2. -> bonuses field uses a list directly instead of using field(default_factory=list)
   -> inadequate invariant enforcements for name, bonuses and salary
   -> returning self.name in name getter

3. Runtime errors happen when python code executes. Design weakness refer to overly-complex designs(over-enfineering) or designs that mishandle or exposes sensitive data. Dataclass specific issues refer to issues arising from data misrepresentation
'''

from dataclasses import dataclass, field

@dataclass
class Employee:
    name: str
    salary: float
    department: str = "General"
    bonuses: list[float] = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.department, str) or not self.department.strip():
            raise ValueError("Department must be a non-empty string.")
        self.department = self.department.strip()

        if not isinstance(self.bonuses, list):
            raise ValueError("Bonuses must be a list.")

        validated_bonuses: list[float] = []
        for bonus in self.bonuses:
            if type(bonus) not in (int, float) or bonus < 0:
                raise ValueError("Each bonus must be a non-negative number.")
            validated_bonuses.append(float(bonus))
        self.bonuses = validated_bonuses

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip()

    @property
    def salary(self) -> float:
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        if type(value) not in (int, float) or value < 0:
            raise ValueError("Salary must be a non-negative number.")
        self._salary = float(value)

    @property
    def annual_salary(self) -> float:
        return self.salary * 12

    @property
    def total_compensation(self) -> float:
        return self.annual_salary + sum(self.bonuses)

'''total_compensation should be a property because its returned value is derived from the salary and bonuses, it takes no extra arguments and creates no artifacts and it isn't complex enough to require being  a method.

Why total_compensation should be a @property: It derives a summary figure from existing attributes (annual_salary and bonuses), requires no extra arguments, causes no side effects, and reads naturally as an attribute.'''

# What needs fixing
# Categories in Task 3 (Runtime errors, design weaknesses, dataclass-specific issues): Your definitions for design weaknesses and dataclass-specific issues are too narrow. In this class:

# Dataclass-specific issue: Assigning a raw mutable default (bonuses: list = []) instead of field(default_factory=list), which @dataclass rejects (ValueError during class creation) to prevent shared mutable state across instances.

# Runtime errors: RecursionError in name's getter (return self.name.strip() calls itself endlessly), and TypeError when @dataclass runs on bonuses: list = [] (or TypeError if bonuses contains non-numeric values or salary is invalid on arithmetic).

# Design weaknesses: Validating salary only once in __post_init__ (allowing negative salaries via later assignment emp.salary = -100), missing validation on name (empty/whitespace strings), and no guard on negative/invalid bonuses entries.



'''Challenge 4:
user = User("john") -> succeeds - object initialization with expected field value stored in self.username

user.username = "jane" -> fails - raises FrozenInstanceError because the statement try to change the currently frozen attribute value "john"

user.roles.append("admin") -> succeeds -> mutates the list attribute since freezing dataclasses is not recursive or is shallow for this insatnce

user.roles = ["editor"] -> fails -> raises FrozeninstanceError because the statement attempts to replace the roles list with a new list'''

from dataclasses import dataclass, field

@dataclass(frozen=True)
class User:
    username: str
    roles: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self):
        if not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("Username must be a non-empty string.")
        object.__setattr__(self, "username", self.username.strip())

        if not isinstance(self.roles, tuple):
            raise ValueError("Roles must be a tuple.")

'''-> frozen = True ensures username cannot be reassigned
 -> roles: tuple["str"] => prevents role reassignment and modification through list operations
 
 What needs fixing
Tuple type hint syntax: tuple["str"] means a single-element tuple containing a string type (not a tuple of str values). Use tuple[str, ...] for a variable-length tuple of strings.

Data structure explanation: State clearly why a tuple fits: tuples are immutable sequences (no .append(), .clear(), or item assignment), and pairing field(default_factory=tuple) with frozen=True blocks both in-place edits and attribute reassignment while keeping each instance independent (since empty tuples are immutable anyway, field(default_factory=tuple) or roles: tuple[str, ...] = () avoids shared mutable state).


Why tuple[str, ...] with default_factory=tuple works here: frozen=True prevents reassigning username or roles (FrozenInstanceError), while a tuple has no list-mutating methods like .append(), preventing in-place edits to the roles collection. tuple[str, ...] accurately types a tuple of strings of any length, and field(default_factory=tuple) ensures clean per-instance initialization.'''


'''PART 3 — DESIGN AND ARCHITECTURE
Challenge 5: Dataclass or regular class?

A transaction record that should never change after creation ---> Frozen dataclass with __post_init__() -> More suitable for data that should remain immutable and __post_init__() handles validation, considered using properties without setters to make transaction records read-only, rejected because it would require more boiler-plate code (__init__()) and validation which dataclass __post_init__() already handles

A shopping cart whose items change frequently ---> Dataclass with properties and setters -> With dataclasses, useful endpoints like items are items(items in cart) are made available, mutation of items in the cart can be internally controlled, invariants can be enoforced like positive price and quantity, non-empty name. Also, other properties can be derived like total_cost(from price of items and quantity) -> Considered using a regular method, but rejected because one would have to remember to always call validation when ever a change is effected, this is more appropriately handled by @property setter during property reassignment. A regular method could expose class attributes to be mutated with wrong values, but a dataclass with properties enforces invariants as well as reduces boilerplate code.

A product whose price requires validation whenever modified ---> dataclass with properties and setters. To enforce price invariants whenever product price changes

A service responsible for sending emails ---> A regular method ---> calls to API endpoints, more complex and recieves more arguments (email file, target email address or reciever, current sender) ---> too complex for dataclasses

A customer record containing mostly structured information -> Dataclass with __post_init__() ---> best for simple data representation

A calculated account balance derived from transaction records ---> dataclass with properties

An API response object containing structured data ---> dataclass with __post_init__() best for representing data'''

'''What needs fixing
Missing explicit alternatives & rejection reasons on several items: The prompt asks for three parts per scenario: (1) why your chosen approach fits, (2) what alternative you considered, and (3) why you rejected that alternative. Items 3 through 7 only give partial or single-line answers without naming a concrete alternative and why it was rejected.

Email service option label: You wrote "A regular method"—the option in the list is Regular class (an email service/sender object managing SMTP/API clients, templates, or credentials, rather than a standalone method or dataclass).

Shopping cart item mutation: Even with a mutable dataclass and a property/setter on items, remember that if items holds a list, callers can still mutate list contents in place (cart.items.append(...)) unless guarded by methods (add_item, remove_item) or a protected internal list.

Correction
Transaction record that should never change after creation:

Choice: Frozen dataclass with __post_init__().

Why it fits: frozen=True blocks post-creation attribute rebinding (FrozenInstanceError), while __post_init__() validates fields (such as positive amount or valid type) right after construction.

Alternative & rejection: Considered a regular class with read-only @property attributes (no setters), but rejected it due to manual __init__, __repr__, and __eq__ boilerplate.

Shopping cart whose items change frequently:

Choice: Mutable dataclass with properties (and controlled mutation methods/setters where needed).

Why it fits: Generates __init__ and __repr__ cleanly while supporting computed @property values like total or item_count and controlled updates.

Alternative & rejection: Considered a frozen dataclass, but rejected it because a cart's contents change frequently—forcing full instance replacement on every item change adds friction.

Product whose price requires validation whenever modified:

Choice: Dataclass with @property and @price.setter (plus __post_init__() or setter-driven init validation).

Why it fits: Every reassignment (product.price = ...) runs through @price.setter, enforcing non-negative/positive price rules consistently after initialization as well.

Alternative & rejection: Considered a plain mutable dataclass with only __post_init__(), but rejected it because __post_init__() only runs during construction and wouldn't catch later product.price = ... updates.

Service responsible for sending emails:

Choice: Regular class.

Why it fits: An email service coordinates external I/O, client connections, retries, and delivery operations rather than modeling plain data.

Alternative & rejection: Considered a dataclass, but rejected it because dataclass features (__eq__ by field values, data-first framing) misalign with a behavioral service object.

Customer record containing mostly structured information:

Choice: Dataclass with __post_init__().

Why it fits: Ideal for structured fields (ID, name, contact details) with generated __init__, __repr__, and __eq__, while __post_init__() normalizes/validates required fields.

Alternative & rejection: Considered a regular class, but rejected it because writing __init__, __repr__, and __eq__ manually adds unnecessary boilerplate for a data record.

Calculated account balance derived from transaction records:

Choice: Dataclass (or class) with a read-only @property (and no setter).

Why it fits: Computes the balance dynamically from underlying transactions without storing duplicate, potentially out-of-sync state.

Alternative & rejection: Considered storing balance as a mutable dataclass field updated manually, but rejected it because keeping a stored balance in sync with transaction changes risks drift/bugs.

API response object containing structured data:

Choice: Dataclass (often frozen=True or with __post_init__() for shape/field normalization).

Why it fits: Clearly models typed response fields with readable __repr__, easy equality checks in tests, and optional __post_init__() normalization.

Alternative & rejection: Considered passing raw dict objects around, but rejected raw dicts because typed dataclass fields give clearer structure, autocomplete, and fewer typo-prone key lookups.'''

from typing import ClassVar
from dataclasses import dataclass
from enum import Enum
import math

class TransactionTypes(Enum):
    WITHDRAWAL = "withdrawal"
    DEPOSIT = "deposit"

@dataclass(frozen=True)
class TransactionRecord:
    amount: float | int
    transaction_type: TransactionTypes | str
    description: str = ""

    def __post_init__(self):
        if (    
            type(self.amount) not in (int, float)    
            or not math.isfinite(self.amount)    
            or self.amount <= 0
        ):    
            raise ValueError("Amount must be a finite number greater than zero.")
        object.__setattr__(self, "amount", float(self.amount))
    
        if isinstance(self.transaction_type, str):
            try:
                normalized = TransactionTypes(
                    self.transaction_type.strip().lower()
                )
            except ValueError:
                raise ValueError("Invalid transaction type.")
        elif isinstance(self.transaction_type, TransactionTypes):
            normalized = self.transaction_type
        else:
            raise TypeError("Invalid transaction type.")
        object.__setattr__(self, "transaction_type", normalized)

        if not isinstance(self.description, str):
            raise ValueError("Descripion must be a string.")
        object.__setattr__(self, "description", self.description.strip())

class Account:
    VALID_ACC_TYPES: ClassVar[tuple[str, ...]] = ("saving","business","current")

    def __init__(
        self,
        account_id: str,
        owner: str,
        account_type: str,
        is_active: bool = True,
        transactions: tuple[TransactionRecord, ...] | None = None,
    ) -> None:
        if not isinstance(account_id, str) or not account_id.strip():
            raise ValueError("Account ID must be a non-empty string.")
        self._account_id = account_id.strip()

        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("Owner must be a non-empty string.")
        self._owner = owner.strip()

        if not isinstance(account_type, str):
            raise ValueError("Account type must be a string")
        normalized_acc_type = account_type.strip().lower()
        if normalized_acc_type not in self.VALID_ACC_TYPES:
            raise ValueError(f"Account type must be one of valid types: {self.VALID_ACC_TYPES}")
        self._account_type = normalized_acc_type

        if not isinstance(is_active,bool):
            raise ValueError("Account status must be a boolean.")
        self._is_active = is_active

        if transactions is not None and not isinstance(transactions, tuple):
            raise TypeError("Invalid transactions collection or format.")

        if isinstance(transactions, tuple):
            for t in transactions:
                if not isinstance(t, TransactionRecord):
                    raise ValueError("Invalid transaction record format.")
        initial_transactions = transactions or ()
        self._check_overdraft(initial_transactions)
        self._transactions = initial_transactions

    @property
    def account_id(self):
        return self._account_id

    @property
    def owner(self):
        return self._owner

    @property
    def account_type(self):
        return self._account_type

    @property
    def is_active(self):
        return self._is_active

    @property
    def transactions(self):
        return self._transactions

    @property
    def available_balance(self):
        return self.total_deposits - self.total_withdrawals

    @property
    def transaction_count(self):
        return len(self.transactions)

    @property
    def total_deposits(self):
        return sum(
            t.amount for t in self.transactions
            if t.transaction_type == TransactionTypes.DEPOSIT
        )

    @property
    def total_withdrawals(self):
        return sum(
            t.amount for t in self.transactions
            if t.transaction_type == TransactionTypes.WITHDRAWAL
        )

    @property
    def is_funded(self):
        return self.available_balance > 0

    def deposit(self, amount, description=""):
        self._record_transaction(
            TransactionTypes.DEPOSIT, 
            amount, 
            description
        )
        return self

    def withdraw(self, amount, description=""):
        self._record_transaction(
            TransactionTypes.WITHDRAWAL,
            amount,
            description
        )
        return self

    def deactivate(self):
        self._is_active = False

    def activate(self):
        self._is_active = True

    def _ensure_active(self) -> None:
        if not self.is_active:
            raise PermissionError("Account is inactive.")

    def _record_transaction(self, transaction_type, amount, description=""):
        self._ensure_active()
        temp_trxs = list(self.transactions)
        temp_trxs.append(TransactionRecord(amount, transaction_type, description))
        self._check_overdraft(temp_trxs)
        self._transactions = tuple(temp_trxs)

    def _check_overdraft(self, trxs_list):
        balance = 0
        for t in trxs_list:
            if t.transaction_type == TransactionTypes.WITHDRAWAL:
                balance -= t.amount
                if balance < 0:
                    raise ValueError("Account balance cannot be negative")
            elif t.transaction_type == TransactionTypes.DEPOSIT:
                balance += t.amount
            else:
                raise ValueError("Invalid transaction type.")

    def __str__(self) -> str:
        return (
            f"account_id: {self.account_id}\n"
            f"owner: {self.owner}\n"
            f"account_type: {self.account_type}\n"
            f"transactions: {self.transactions}\n"
            f"is_active: {self.is_active}"
        )


# PART 5 — ADVANCED REASONING
# Challenge 7: Identify the design flaw
# 1. No
# 2. It overwrites the correctly derived total
# 3. The setter allows reassignment to the total property that simply should be derivable but not reassignable.
# 4. No
# 5. the total property should have not setter. The total price of items in the cart can be a derived property. Checks can be made __post_init__() to validate the items list

from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.items, list):
            raise ValueError("Items must be a list")

        for item in self.items:
            if not isinstance(item,dict):
                raise ValueError("Items must be dicts")
            if not "price" in item:
                raise ValueError("Items must have a price key")
            if (
                (
                    type(item["price"]) is not int and
                    type(item["price"]) is not float
                )
                or item["price"] < 0
            ):
                raise ValueError("Item price must be a positive number")

    @property
    def total(self):
        return sum(item["price"] for item in self.items)


'''
### What needs fixing

* **What happens on `cart.total = 500`:** It does not merely overwrite `total` directly—it calls `@total.setter`, which **replaces the entire `self.items` list** with a synthetic single-element dictionary `[{"price": 500}]`, wiping out every real item, name, quantity, or metadata that was in the cart.
* **Why it violates the meaning of `total`:** `total` is an aggregate/derived summary of the items in the cart, not an independent input that defines what items exist; inventing a fake item to force a target total corrupts the cart's contents.
* **Validation when adding items later & "positive" vs. "non-negative":** Validating `self.items` in `__post_init__()` only checks initial items passed at construction—adding items later (e.g., via an `add_item` method) also needs validation, and "positive" means greater than zero (`<= 0` rejected, not `< 0`). Also remember to include `from dataclasses import dataclass, field`.

### Correction

A shopping cart's `total` should always be computed from valid items rather than set directly. Making `total` a read-only `@property` and routing mutations through an explicit `add_item()` method (alongside `__post_init__()` validation) keeps the cart's contents honest and prevents accidental data loss.

```python
from dataclasses import dataclass, field


@dataclass
class Cart:
    items: list[dict] = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.items, list):
            raise ValueError("Items must be a list.")
        validated: list[dict] = []
        for item in self.items:
            validated.append(self._validate_item(item))
        self.items = validated

    @staticmethod
    def _validate_item(item: dict) -> dict:
        if not isinstance(item, dict) or "price" not in item:
            raise ValueError("Each item must be a dictionary with a 'price' key.")
        price = item["price"]
        if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Item price must be a number greater than zero.")
        return item

    def add_item(self, item: dict) -> None:
        self.items.append(self._validate_item(item))

    @property
    def total(self) -> float:
        return sum(item["price"] for item in self.items)

'''

'''1. self.price is assigned the value 100 by the generated __init__(). self.price = 100 calls the price.setter which assigns the value 100 to a backing attribute. After which __post_init__() runs checking if the price is less than or greater than 0.

2. Yes, the setter assigns the value of self.price to its backing attribute

3. Yes, a negative value can be assigned after initialization as __post_init__() only runs once after intialization but not after subsequent reassignments

4. No, the intended invariant will be best enforced by the price setter

from dataclasses import dataclass

@dataclass
class Product:
    price: float

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Price must be a number greater than zero.")
        self._price = value'''