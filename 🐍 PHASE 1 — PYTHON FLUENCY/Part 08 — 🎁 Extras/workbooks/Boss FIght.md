# Python Consolidation Challenge: `@property` + `@dataclass`

**Level:** Intermediate  
**Assessment type:** Practical coding and conceptual reasoning  
**Objective:** Demonstrate independent understanding of properties, dataclasses, validation, encapsulation, immutability and object design.

---

# PART 1 — COMPREHENSION AND EXECUTION TRACING

## Challenge 1: Understand the execution flow

Study this implementation:

```python
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1

    def __post_init__(self):
        self.price = self.price
        self.quantity = self.quantity

    @property
    def total(self):
        return self.price * self.quantity
```

Answer the following without executing the code.

**Q1.** What methods does Python generate automatically?

**Q2.** Does `__post_init__()` execute before or after the generated `__init__()`?

**Q3.** What is the purpose of these two statements?

```python
self.price = self.price
self.quantity = self.quantity
```

Are they useful in this implementation? Explain.

**Q4.** Calculate the output:

```python
product = Product("Laptop", 1500, 3)

print(product.total)
```

**Q5.** What happens here?

```python
product.quantity = 5

print(product.total)
```

**Q6.** Is `total` stored as an instance attribute? Explain.

**Q7.** Would adding `total: float` as another dataclass field be a good design decision? Why or why not?

---

## Challenge 2: Property dispatch and initialization

Consider:

```python
from dataclasses import dataclass


@dataclass
class Account:
    balance: float

    def __post_init__(self):
        self.balance = self.balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Negative balance")

        self._balance = value
```

**Q1.** Is this implementation valid?

**Q2.** What happens when Python processes the `balance` field declaration?

**Q3.** Does the generated initializer still behave as expected?

**Q4.** What happens when `Account(500)` is instantiated?

**Q5.** What happens when `Account(-500)` is instantiated?

**Q6.** Explain the role of the property setter during initialization.

**Q7.** Why is this pattern more complicated than a conventional dataclass?

---

# PART 2 — DEBUGGING AND CODE REVIEW

## Challenge 3: Find all the bugs

A developer created this employee model:

```python
from dataclasses import dataclass, field


@dataclass
class Employee:
    name: str
    salary: float
    department: str = "General"
    bonuses: list = []

    def __post_init__(self):
        if self.salary < 0:
            raise ValueError("Invalid salary")

    @property
    def annual_salary(self):
        return self.salary * 12

    @property
    def total_compensation(self):
        return self.annual_salary + sum(self.bonuses)

    @property
    def name(self):
        return self.name.strip()

    @name.setter
    def name(self, value):
        self._name = value.strip()
```

Tasks:

1. Identify every implementation problem.
2. Explain why each problem occurs.
3. Distinguish between runtime errors, design weaknesses and dataclass-specific issues.
4. Rewrite the entire class correctly.
5. Ensure that two employees cannot accidentally share the same bonuses list.
6. Ensure that invalid salaries cannot be assigned after initialization.
7. Explain whether `total_compensation` should be a property or a method.

**Additional requirement:** Your corrected class must still use `@dataclass`.

---

## Challenge 4: Frozen dataclass investigation

Examine:

```python
from dataclasses import dataclass, field


@dataclass(frozen=True)
class User:
    username: str
    roles: list = field(default_factory=list)
```

Now execute these statements mentally:

```python
user = User("john")

user.username = "jane"

user.roles.append("admin")

user.roles = ["editor"]
```

For each statement, indicate:

- Does it succeed or fail?
- If it fails, what exception occurs?
- Why?

**Follow-up:**

Redesign the class so that:

1. The username cannot be reassigned.
2. Roles cannot be reassigned.
3. Roles cannot be modified through list operations.
4. Every user gets an independent default collection.

Explain your choice of data structure.

---

# PART 3 — DESIGN AND ARCHITECTURE

## Challenge 5: Dataclass or regular class?

For each scenario, choose an appropriate implementation approach.

Your options:

- Regular class.
- Mutable dataclass.
- Frozen dataclass.
- Dataclass with properties and setters.
- Dataclass with `__post_init__()`.

You may combine approaches where necessary.

| Scenario | Your decision |
|---|---|
| A transaction record that should never change after creation | ? |
| A shopping cart whose items change frequently | ? |
| A product whose price requires validation whenever modified | ? |
| A service responsible for sending emails | ? |
| A customer record containing mostly structured information | ? |
| A calculated account balance derived from transaction records | ? |
| An API response object containing structured data | ? |

For each, explain:

1. Why your chosen approach fits.
2. What alternative you considered.
3. Why you rejected that alternative.

---

# PART 4 — PRACTICAL BUILD

## Challenge 6: Build a financial account model

This is the main coding challenge.

Design a financial account model using `@dataclass` and `@property`.

### Requirements

**Attributes:**

| Attribute | Type | Requirements |
|---|---|---|
| `account_id` | str | Required, cannot be reassigned |
| `owner` | str | Required, cannot be empty |
| `account_type` | str | Must be savings, current or business |
| `balance` | float | Cannot be negative |
| `transactions` | list | Each account gets its own list |
| `is_active` | bool | Defaults to True |

### Property requirements

Implement:

**1. `available_balance`**

Returns the current account balance.

For this exercise, it is simply an alias for `balance`.

**2. `transaction_count`**

Returns the number of transactions.

**3. `total_deposits`**

Returns the sum of all deposit transactions.

**4. `total_withdrawals`**

Returns the sum of all withdrawal transactions.

**5. `is_funded`**

Returns True if the account balance is greater than zero.

### Behaviour requirements

Implement the following methods:

**1. `deposit(amount)`**

- Amount must be positive.
- Increase the account balance.
- Record the transaction.

**2. `withdraw(amount)`**

- Amount must be positive.
- Withdrawal cannot exceed available balance.
- Reduce the account balance.
- Record the transaction.

**3. `deactivate()`**

- Marks the account as inactive.

**4. `activate()`**

- Reactivates the account.

### Additional rules

1. An inactive account cannot deposit or withdraw.
2. Account ID must be read-only.
3. Owner cannot be empty or whitespace.
4. Account type must be validated.
5. Balance validation must also apply to subsequent assignments.
6. Transaction records should contain an amount, transaction type and description.
7. Each account must maintain its own transaction collection.
8. Use sensible exceptions.
9. Avoid unnecessary attributes and duplicated data.

### Expected usage

```python
account = Account(
    account_id="ACC001",
    owner="John Doe",
    account_type="savings",
    balance=5000
)

account.deposit(2000)
account.withdraw(1500)

print(account.balance)
# 5500

print(account.available_balance)
# 5500

print(account.transaction_count)
# 2

print(account.total_deposits)
# 2000

print(account.total_withdrawals)
# 1500

print(account.is_funded)
# True
```

**Important:** Think carefully about how you structure your transaction records and whether they should also be dataclasses.

---

# PART 5 — ADVANCED REASONING

## Challenge 7: Identify the design flaw

Consider this implementation:

```python
from dataclasses import dataclass, field


@dataclass
class Cart:
    items: list = field(default_factory=list)

    @property
    def total(self):
        return sum(item["price"] for item in self.items)

    @total.setter
    def total(self, value):
        self.items = [{"price": value}]
```

Answer:

1. Is the setter logically sound?
2. What happens when someone executes `cart.total = 500`?
3. Why might this violate the intended meaning of `total`?
4. Should `total` have a setter?
5. Suggest a better implementation.

There is no requirement to preserve the original design. Defend your solution.

---

## Challenge 8: The initialization trap

Consider:

```python
from dataclasses import dataclass


@dataclass
class Product:
    price: float

    def __post_init__(self):
        if self.price <= 0:
            raise ValueError("Invalid price")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = value
```

Answer:

1. What happens when `Product(100)` is instantiated?
2. Is the setter being used?
3. Can a negative price be assigned after initialization?
4. Does the implementation enforce the intended invariant?
5. Rewrite the class to enforce positive prices both during construction and subsequent assignments.

---

# PART 6 — FINAL DESIGN EXERCISE

## Challenge 9: Build a small inventory system

This is your final independent implementation.

Create two dataclasses:

### Product

Attributes:

- `product_id`
- `name`
- `price`
- `stock_quantity`

Requirements:

- Product ID is read-only.
- Name cannot be empty.
- Price must be positive.
- Stock quantity cannot be negative.
- Price and stock quantity must remain validated after initialization.
- `is_available` property indicates whether stock is greater than zero.
- `stock_value` property calculates total stock value.

### Inventory

Attributes:

- `products`, using `default_factory`.

Requirements:

1. Add a product.
2. Remove a product by ID.
3. Find a product by ID.
4. Calculate total inventory value.
5. Return the number of products.
6. Prevent duplicate product IDs.

### Expected usage

```python
inventory = Inventory()

product1 = Product("P001", "Laptop", 500000, 5)
product2 = Product("P002", "Mouse", 15000, 20)

inventory.add_product(product1)
inventory.add_product(product2)

print(inventory.product_count)
# 2

print(inventory.total_inventory_value)
# 2800000

print(inventory.find_product("P001"))
# Product(...)
```

Explain which parts of the implementation benefit from `@dataclass`, which benefit from `@property`, and which require ordinary methods.

---

# SUBMISSION AND ASSESSMENT CRITERIA

| Assessment area | Weight |
|---|---:|
| Conceptual understanding | 15% |
| Execution tracing | 10% |
| Debugging accuracy | 15% |
| Dataclass design | 15% |
| Property implementation | 15% |
| Validation and encapsulation | 15% |
| Practical application and code quality | 15% |
| **Total** | **100%** |

### Completion standard

**90–100%:** Strong understanding. Ready to progress.

**80–89%:** Good understanding. Minor gaps to address.

**70–79%:** Functional understanding. Revisit weaker areas.

**Below 70%:** Additional targeted practice recommended.

### Submission instructions

- Attempt the challenges independently.
- Explain your reasoning where requested.
- Include complete code for the practical builds.
- Do not skip questions simply because they appear difficult.
- You may split your submission into multiple parts.

**Final objective:** Be able to look at a class-design problem and independently decide whether to use a regular class, a dataclass, properties, setters, `__post_init__()` or a combination of these tools.