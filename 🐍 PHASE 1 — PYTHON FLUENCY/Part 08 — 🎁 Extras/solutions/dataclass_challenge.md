# PART 1 — COMPREHENSION AND EXECUTION TRACING

## Challenge 1: Understand the Execution Flow

### Answers and Explanations

**Q1. Which methods are generated automatically by the dataclass?**

- `__init__()`
- `__eq__()`
- `__repr__()`

**Q2. When does `__post_init__()` execute?**

`__post_init__()` executes immediately after the generated `__init__()` method.

**Q3. Why is the given `__post_init__()` implementation redundant?**

The implementation is redundant because the generated `__init__()` already assigns the field values to their respective object attributes.

`__post_init__()` should generally handle validation, normalization, or additional initialization logic rather than repeat assignments that have already been performed.

Therefore, the implementation does nothing relevant.

**Q4. What is the expected output?**

```text
4500
```

**Q5. What is the expected output?**

```text
7500
```

**Q6. Should the calculated attribute be a dataclass field?**

No. It is a derived or computed property because its returned value can be calculated from the object's existing state.

**Q7. Why should the calculated attribute be implemented as a property rather than a dataclass field?**

Because its returned value can be derived from the object's existing state (price and quantity).

Making it an independent dataclass field would require maintaining two separate states. This could introduce stale values, inconsistencies, and unnecessary complexity.

A property ensures that the calculated value always reflects the current state of the object.

---

## Challenge 2: Property Dispatch and Initialization

### Answers and Explanations

**Q1. Is the implementation valid Python?**

Yes. The implementation is valid Python.

However, it is unconventional because it combines dataclass field declarations with a property using the same name.

**Q2. What happens when Python processes the class definition?**

Python processes `balance: float` as a dataclass field declaration.

The subsequent `@property` definition replaces the class attribute `balance` with a property descriptor.

The dataclass still discovers the annotated field, while the property controls attribute access and assignment.

**Q3. Does the generated initializer invoke the property setter?**

Yes.

The generated initializer effectively performs:

```python
self.balance = balance
```

This assignment invokes the property's setter rather than directly assigning an instance attribute.

**Q4. What happens when `Account(500)` is instantiated?**

The object is instantiated successfully.

Execution flow:

1. The generated initializer assigns `500` to `self.balance`.
2. The property setter is triggered.
3. The validation `500 < 0` evaluates to `False`.
4. The value is stored in `self._balance`.

**Q5. What happens when `Account(-500)` is instantiated?**

It raises the following exception:

```python
ValueError: Negative balance
```

The setter is triggered during initialization, detects that the value is negative, and raises the exception.

**Q6. What is the purpose of the property setter?**

The property setter enforces the non-negative balance invariant during initialization and subsequent assignments.

It ensures that invalid values cannot be assigned through the `balance` property.

**Q7. Why is this pattern more complicated than a conventional dataclass?**

This pattern introduces additional complexity because of the interaction between dataclass field processing and property descriptors.

- The property replaces the original class attribute with the same name.
- Dataclasses still discover the annotated field.
- The generated initializer interacts with the property setter.
- Property objects can introduce unexpected behaviour during default-value handling.
- Additional care is needed when combining properties with frozen dataclasses.

A conventional dataclass is simpler, but validation requires additional implementation, such as `__post_init__()` or custom assignment logic.

### Additional Observation: Redundant `__post_init__()`

The following implementation is redundant:

```python
def __post_init__(self):
    self.balance = self.balance
```

The generated initializer has already assigned `balance` through the property setter.

Reassigning it in `__post_init__()` simply triggers the setter a second time.

---

# PART 2 — DEBUGGING AND CODE REVIEW

## Challenge 3: Find All the Bugs

### 1. Implementation Problems

The original implementation contains the following problems:

- Shared mutable default for `bonuses`.
- Infinite recursion in the `name` getter.
- `salary` can be changed to an invalid negative value after initialization.
- Missing input validation in the `name` setter.
- The original `name` setter can raise an unintended `AttributeError` when given a non-string value.

### 2. Why Each Problem Occurs

**Problem 1: Shared Mutable Default**

```python
bonuses = []
```

Mutable defaults are shared in ordinary Python class definitions.

Modern dataclasses reject this unhashable default during class creation.

Correction:

```python
bonuses: list = field(default_factory=list)
```

**Problem 2: Infinite Recursion**

```python
return self.name.strip()
```

The getter calls itself repeatedly because it attempts to access `self.name` from within the `name` property.

This eventually causes:

```python
RecursionError
```

**Problem 3: Missing Salary Validation**

Nothing prevents negative salary assignments after initialization.

**Problem 4: Missing Name Validation**

Empty strings, whitespace-only strings, and non-string inputs are not handled properly.

### 3. Runtime Errors, Design Weaknesses, and Dataclass-Specific Issues

These problems can be classified into three categories.

**Runtime Errors**

Errors occurring during execution, such as:

- `RecursionError`
- `AttributeError`
- `TypeError`

**Design Weaknesses**

Problems affecting:

- Maintainability.
- Consistency.
- Validation.
- Overall code quality.

**Dataclass-Specific Issues**

Problems arising from dataclass behaviour, including:

- Generated initializers.
- Field discovery.
- Mutable defaults.

A dataclass-specific issue can also produce a class-definition or runtime error.

### 4. Corrected Implementation

```python
from dataclasses import dataclass, field
import math


@dataclass
class Employee:
    name: str
    salary: float
    department: str = "General"
    bonuses: list = field(default_factory=list)

    def __setattr__(self, key, value):
        if key == "name":
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Name must be a non-empty string.")

            value = value.strip()

        elif key == "salary":
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or value < 0
            ):
                raise ValueError(
                    "Salary must be a finite non-negative number."
                )

        object.__setattr__(self, key, value)

    @property
    def annual_salary(self):
        return self.salary * 12

    @property
    def total_compensation(self):
        return self.annual_salary + sum(self.bonuses)
```

### 5. How Can Shared Bonuses Lists Be Prevented?

Using:

```python
bonuses: list = field(default_factory=list)
```

ensures every employee receives an independent list.

Example:

```python
employee1 = Employee("John", 5000)
employee2 = Employee("Mary", 6000)

employee1.bonuses.append(1000)

print(employee1.bonuses)  # [1000]
print(employee2.bonuses)  # []
```

Each employee has a separate bonuses list.

### 6. How Can Invalid Salary Assignments Be Prevented?

The custom `__setattr__()` validates salary both during initialization and whenever it is subsequently reassigned.

Example:

```python
employee = Employee("John", 5000)

employee.salary = -1000
# ValueError
```

Using `object.__setattr__()` performs the actual assignment without recursively invoking the custom assignment handler.

### 7. Should `total_compensation` Be a Property or Method?

A property is appropriate because `total_compensation` represents a derived attribute calculated from existing employee data.

Usage:

```python
employee.total_compensation
```

A method would be more appropriate if calculating compensation involved complex operations, external data retrieval, or significant computation.

### Key Lessons

1. Use `default_factory` for mutable dataclass defaults.
2. Understand how properties interact with dataclass field discovery.
3. `__post_init__()` validates initialization, not subsequent assignments.
4. Use controlled assignment when an attribute must maintain an invariant throughout an object's lifetime.

---

## Challenge 4: Frozen Dataclass Investigation

### 1. Mental Execution

**Statement 1: Object Initialization**

```python
user = User("john")
```

Expected result: Successful execution.

The object is instantiated successfully. The username is initialized to `"john"`.

**Statement 2: Attribute Reassignment**

```python
user.username = "jane"
```

Expected result: `FrozenInstanceError`.

A frozen dataclass prevents reassignment of instance attributes after initialization.

**Statement 3: Modifying a Mutable Attribute**

```python
user.roles.append("admin")
```

Expected result: Successful execution, assuming `roles` is a list.

Although the dataclass is frozen, the `roles` attribute references a mutable list.

`frozen=True` prevents attribute reassignment, not mutation of objects referenced by attributes.

**Statement 4: Reassigning the Attribute**

```python
user.roles = ["editor"]
```

Expected result: `FrozenInstanceError`.

Reassigning an attribute is prohibited by the frozen dataclass restriction.

### 2. Corrected Implementation

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)
class User:
    username: str
    roles: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self):
        if not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("Username must be a non-empty string.")

        object.__setattr__(
            self, "username", self.username.strip()
        )

        if not isinstance(self.roles, tuple):
            raise ValueError("Roles must be a tuple.")

        normalized_roles = []

        for role in self.roles:
            if not isinstance(role, str) or not role.strip():
                raise ValueError("Role must be a non-empty string.")

            normalized_roles.append(role.strip().lower())

        object.__setattr__(
            self, "roles", tuple(normalized_roles)
        )
```

### 3. Why Does This Implementation Work?

- `frozen=True`: Prevents reassignment of instance attributes after initialization.
- `tuple`: Prevents modification of the `roles` collection through list operations or item assignment.
- `default_factory=tuple`: Provides an independent default immutable collection for every instance.
- `__post_init__()`: Performs validation and normalization after initialization.
- `object.__setattr__()`: Allows controlled assignment during initialization despite the frozen restriction.

### 4. Expected Behaviour

```python
user = User("jane", ("admin", "user"))

user.username = "john"       # FrozenInstanceError
user.roles = ("editor",)     # FrozenInstanceError
user.roles.append("admin")   # AttributeError
user.roles[0] = "editor"     # TypeError
```

### 5. Why Is a Tuple the Appropriate Data Structure?

A tuple is appropriate because the `roles` collection must not be modified after initialization.

Unlike lists, tuples do not support adding, removing, or replacing elements.

Important distinction: Tuples can contain mutable objects, but here the elements are strings, which are themselves immutable.

### Key Lessons

1. `frozen=True` prevents attribute reassignment.
2. Immutable data structures prevent modification of attribute contents.
3. `default_factory` provides independent default collections.
4. `object.__setattr__()` permits controlled initialization of frozen attributes.
5. Always ensure your declared data structure matches the object you actually assign to it.

---

# PART 3 — DESIGN AND ARCHITECTURE

## Challenge 5: Dataclass or Regular Class?

### 1. Transaction Record That Should Never Change After Creation

**Recommended Approach: Frozen dataclass.**

A frozen dataclass is appropriate because transaction records should remain unchanged after creation.

It also reduces boilerplate code while providing attribute reassignment protection.

**Alternative Rejected:** Mutable dataclass or regular class, because they allow attributes to be reassigned after initialization.

### 2. Shopping Cart Whose Items Change Frequently

**Recommended Approach: Mutable dataclass.**

A shopping cart requires frequent state changes, such as adding, removing, and updating items.

A mutable dataclass reduces boilerplate while allowing these operations.

Properties can expose calculated attributes such as total cost and item count.

**Alternative Rejected:** Frozen dataclass, because it prevents ordinary state modifications.

### 3. Product Whose Price Requires Validation Whenever Modified

**Recommended Approach: Dataclass with properties and setters.**

A property setter can enforce price validation during initialization and subsequent assignments.

**Alternative Rejected:** Dataclass with only `__post_init__()`, because it validates values during initialization but does not automatically protect subsequent assignments.

### 4. Service Responsible for Sending Emails

**Recommended Approach: Regular class.**

An email service primarily performs operations rather than representing structured data.

A regular class is suitable for implementing its behaviour, dependencies, and methods.

**Alternative Rejected:** Dataclass, because automatic field-based initialization and representation are not particularly useful for an object whose primary responsibility is performing actions.

### 5. Customer Record Containing Mostly Structured Information

**Recommended Approach: Mutable dataclass with `__post_init__()` where validation is required.**

A customer record primarily represents structured information.

A mutable dataclass provides convenient initialization and representation while allowing customer information to be updated.

**Alternative Rejected:** Regular class, because it introduces unnecessary boilerplate for a primarily data-oriented object.

A frozen dataclass would also be appropriate if the customer record must remain immutable.

### 6. Calculated Account Balance Derived from Transaction Records

**Recommended Approach: Dataclass with a calculated property.**

The balance can be derived from the underlying transaction records without maintaining a separate balance value.

Implementation:

```python
@property
def balance(self):
    return sum(transaction.amount for transaction in self.transactions)
```

**Alternative Rejected:** Storing the balance independently, because it could become inconsistent with the underlying transaction records.

### 7. API Response Object Containing Structured Data

**Recommended Approach: Dataclass with `__post_init__()` where validation or normalization is necessary.**

A dataclass is suitable because API responses primarily contain structured information.

`__post_init__()` can validate and normalize incoming values.

A frozen dataclass can be used when the response should remain immutable.

**Alternative Rejected:** Regular class, because it introduces unnecessary implementation overhead for straightforward structured data.

### Key Architectural Lessons

1. Dataclasses aren't exclusively for immutable data. Mutable dataclasses are perfectly legitimate and often preferable.
2. Properties aren't exclusive to dataclasses. Regular classes support properties, getters, and setters too.
3. `__post_init__()` validates initialization. It does not automatically validate subsequent attribute assignments.
4. Frozen dataclasses provide shallow immutability. Mutable objects stored inside them can still be modified.
5. Don't overengineer data models. Not every field needs a property, and not every dataclass needs `__post_init__()`.
6. Separate data from behaviour. Dataclasses are particularly useful for structured data, while regular classes are often preferable for objects whose primary responsibility is performing operations.

> **Golden Rule:** Choose the simplest implementation that satisfies the requirements.

---

# PART 4 — PRACTICAL BUILD

## Challenge 6: Build a Financial Account Model

```python
from dataclasses import dataclass, field
from typing import ClassVar
from enum import Enum
import math


class TransactionTypes(Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"


@dataclass(frozen=True)
class Transaction:
    amount: int | float
    transaction_type: TransactionTypes
    description: str

    def __post_init__(self) -> None:
        if (
            isinstance(self.amount, bool)
            or not isinstance(self.amount, (int, float))
            or not math.isfinite(self.amount)
            or self.amount <= 0
        ):
            raise ValueError(
                "Amount must be a finite positive number."
            )

        if not isinstance(self.transaction_type, TransactionTypes):
            raise ValueError("Invalid transaction type.")

        if not isinstance(self.description, str):
            raise ValueError("Description must be a string.")

        object.__setattr__(
            self, "description", self.description.strip()
        )


@dataclass
class Account:

    VALID_ACC_TYPES: ClassVar[tuple[str, ...]] = (
        "savings",
        "current",
        "business"
    )

    _account_id: str = field(repr=False)
    _owner: str = field(repr=False)
    _account_type: str = field(repr=False)
    _balance: int | float = field(default=0, repr=False)
    _transactions: list[Transaction] = field(
        default_factory=list, repr=False
    )
    _is_active: bool = field(default=True, repr=False)

    def __post_init__(self) -> None:

        # Account ID validation
        if (
            not isinstance(self._account_id, str)
            or not self._account_id.strip()
        ):
            raise ValueError("Account ID must be a non-empty string.")

        self._account_id = self._account_id.strip()

        # Owner validation
        if (
            not isinstance(self._owner, str)
            or not self._owner.strip()
        ):
            raise ValueError("Owner must be a non-empty string.")

        self._owner = self._owner.strip()

        # Account type validation
        if not isinstance(self._account_type, str):
            raise ValueError("Account type must be a string.")

        self._account_type = self._account_type.strip().lower()

        if self._account_type not in self.VALID_ACC_TYPES:
            raise ValueError(
                f"Account type must be one of {self.VALID_ACC_TYPES}."
            )

        # Balance validation
        self.balance = self._balance

        # Transaction validation
        if not isinstance(self._transactions, list):
            raise ValueError("Transactions must be a list.")

        if not all(
            isinstance(t, Transaction) for t in self._transactions
        ):
            raise ValueError(
                "Each transaction must be a Transaction instance."
            )

        # Account status validation
        if not isinstance(self._is_active, bool):
            raise ValueError("Account status must be a boolean.")

    # Account ID: read-only
    @property
    def account_id(self) -> str:
        return self._account_id

    @account_id.setter
    def account_id(self, value):
        raise AttributeError("Account ID cannot be reassigned.")

    # Owner
    @property
    def owner(self) -> str:
        return self._owner

    # Account type
    @property
    def account_type(self) -> str:
        return self._account_type

    # Balance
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

    # Transactions: expose an immutable view
    @property
    def transactions(self) -> tuple[Transaction, ...]:
        return tuple(self._transactions)

    # Account status
    @property
    def is_active(self) -> bool:
        return self._is_active

    # Available balance
    @property
    def available_balance(self) -> int | float:
        return self.balance

    # Number of transactions
    @property
    def transaction_count(self) -> int:
        return len(self._transactions)

    # Total deposits
    @property
    def total_deposits(self) -> int | float:
        return sum(
            t.amount
            for t in self._transactions
            if t.transaction_type == TransactionTypes.DEPOSIT
        )

    # Total withdrawals
    @property
    def total_withdrawals(self) -> int | float:
        return sum(
            t.amount
            for t in self._transactions
            if t.transaction_type == TransactionTypes.WITHDRAWAL
        )

    # Funding status
    @property
    def is_funded(self) -> bool:
        return self.balance > 0

    # Deposit
    def deposit(
        self,
        amount: int | float,
        desc: str = ""
    ) -> None:

        if not self._is_active:
            raise ValueError("Account is inactive.")

        transaction = Transaction(
            amount,
            TransactionTypes.DEPOSIT,
            desc
        )

        self.balance += amount
        self._transactions.append(transaction)

    # Withdrawal
    def withdraw(
        self,
        amount: int | float,
        desc: str = ""
    ) -> None:

        if not self._is_active:
            raise ValueError("Account is inactive.")

        transaction = Transaction(
            amount,
            TransactionTypes.WITHDRAWAL,
            desc
        )

        if amount > self.balance:
            raise ValueError("Insufficient funds.")

        self.balance -= amount
        self._transactions.append(transaction)

    # Deactivate account
    def deactivate(self) -> None:
        self._is_active = False

    # Activate account
    def activate(self) -> None:
        self._is_active = True


# Example usage
account = Account(
    account_id="ACC001",
    owner="John Doe",
    account_type="savings",
    balance=5000
)

account.deposit(2000, "Salary")
account.withdraw(1500, "Shopping")

print(account.balance)             # 5500
print(account.available_balance)   # 5500
print(account.transaction_count)   # 2
print(account.total_deposits)      # 2000
print(account.total_withdrawals)   # 1500
print(account.is_funded)           # True
print(account.transactions)
```

---

# PART 5 — ADVANCED REASONING

## Challenge 7: Identify the Design Flaw

### 1. Is the setter logically sound?

No. The setter violates the intended responsibility of the `total` property.

### 2. What happens when someone executes `cart.total = 500`?

The setter replaces the existing `self.items` list with a new list containing a single dictionary:

```python
[{"price": 500}]
```

Consequently, all previously stored cart items are lost.

### 3. Why might this violate the intended meaning of `total`?

`total` is intended to represent the combined cost of all items in the cart. It should be a derived value calculated from the existing cart contents, not an attribute that directly modifies or replaces those contents.

### 4. Should `total` have a setter?

No. `total` should be a read-only, computed property because its value is derived from the items currently in the cart.

### 5. Corrected Implementation

```python
from dataclasses import dataclass, field
import math
from typing import Self


@dataclass
class Item:
    _name: str
    _price: int | float
    _quantity: int

    def __post_init__(self) -> None:
        self.name = self._name
        self.price = self._price
        self.quantity = self._quantity

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                "Item name must be a non-empty string."
            )

        self._name = value.strip()

    @property
    def price(self) -> int | float:
        return self._price

    @price.setter
    def price(self, value: int | float) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError(
                "Item price must be a finite positive number."
            )

        self._price = value

    @property
    def quantity(self) -> int:
        return self._quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or value <= 0
        ):
            raise ValueError(
                "Item quantity must be a positive integer."
            )

        self._quantity = value

    @property
    def total(self) -> int | float:
        return self.price * self.quantity


@dataclass
class Cart:
    _items: list[Item] = field(
        default_factory=list,
        repr=False
    )

    def __post_init__(self) -> None:
        if not isinstance(self._items, list):
            raise TypeError("Items must be a list.")

        for item in self._items:
            if not isinstance(item, Item):
                raise TypeError(
                    "Each cart item must be an Item instance."
                )

    @property
    def items(self) -> tuple[Item, ...]:
        return tuple(self._items)

    @property
    def total(self) -> int | float:
        return sum(item.total for item in self.items)

    def add_item(self, item: Item) -> Self:
        if not isinstance(item, Item):
            raise TypeError(
                "Only Item instances can be added to the cart."
            )

        self._items.append(item)
        return self
```

### Suggested Implementation and Design Defence

- **Separate Item Model:** Create an independent `Item` dataclass to represent individual cart items. Implement validation for its attributes and expose relevant properties to control access and subsequent assignments.
- **Encapsulate the Items Collection:** Use `_items` as the internal backing attribute in the `Cart` dataclass. Expose the collection through an `items` property without a setter. This avoids potential dataclass/property naming conflicts and prevents reassignment through the public property interface.

  > **Note:** This does not enforce complete immutability. It prevents reassignment through `cart.items`, but the internal `_items` attribute remains mutable. Internal methods can therefore update the collection as required.

- **Validate Initial Items:** Use `__post_init__()` to validate the initial items collection, ensuring it is a list and that every element is an instance of the `Item` class.
- **Use Derived Properties:** Implement a `total` property in the `Item` class to calculate the subtotal of an individual item (`price × quantity`). The `Cart.total` property should then sum the individual item subtotals to calculate the overall cart value.
- **Control Cart Modifications:** Implement an `add_item()` method to validate incoming objects before adding them to the internal items collection. This ensures that only valid `Item` instances can be added through the public interface.

### Design Principle

> The `total` property should represent the state of the cart, not control or modify it. Cart modifications should happen through dedicated methods, while derived properties should calculate and expose information about the current state.

#### Quick tips to remember
- Separation of responsibility: Let each class manage its own data and calculations.-
- Derived properties: Don't store values that can reliably be calculated from existing attributes.
- Encapsulation: Exposing a tuple protects the collection, not necessarily its contents.
- Exception selection: Use TypeError for incorrect types and ValueError for invalid values.
- Method chaining: Returning self allows calls like cart.add_item(item1).add_item(item2).

---

```markdown
# PART 5 — ADVANCED REASONING

## Challenge 8: The Initialization Trap

### 1. What happens when `Product(100)` is instantiated?

Python's dataclass machinery generates an `__init__()` method that assigns the supplied value to `self.price`.

Since `price` is a property with a setter, this assignment invokes the setter, which stores the value in the backing attribute `_price`.

After initialization, `__post_init__()` executes and validates the stored price.

### 2. Is the setter being used?

Yes. The generated dataclass `__init__()` assigns through `self.price`, triggering the property setter.

### 3. Can a negative price be assigned after initialization?

Yes. The original setter performs no validation, so subsequent assignments can introduce negative values.

### 4. Does the implementation enforce the intended invariant?

No. Although `__post_init__()` validates the initial value, it does not protect subsequent assignments.

To enforce the invariant consistently, validation should be implemented in the property setter.

### 5. Corrected Implementation

```python
from dataclasses import dataclass
import math


@dataclass
class Product:
    _price: float | int

    def __post_init__(self) -> None:
        self.price = self._price

    @property
    def price(self) -> int | float:
        return self._price

    @price.setter
    def price(self, value: float | int) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError("Price must be a finite positive number.")

        self._price = value
```

### Key Design Principle

> When a dataclass uses a property setter for validation, ensure that initialization and subsequent assignments both pass through the same validation mechanism.
>
> `__post_init__()` provides an opportunity to route the initial backing-field value through the property setter, ensuring the invariant is consistently enforced.

---

# PART 6 — FINAL DESIGN EXERCISE

## Challenge 9: Build a Small Inventory System

*Answers pending.*

---

*END OF ANSWER SHEET*