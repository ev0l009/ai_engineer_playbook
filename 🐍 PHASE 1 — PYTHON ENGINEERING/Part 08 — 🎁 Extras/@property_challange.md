# Python — `@property` Final Challenge Workbook

**Level:** Intermediate\
**Purpose:** Consolidate understanding before progressing to `@dataclass`.

## Challenge 1: Execution Tracing

Study the code. Do not execute it initially.

```
class Wallet:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance(self):
        print("Getter executed")
        return self._balance

    @balance.setter
    def balance(self, value):
        print("Setter executed")

        if value < 0:
            raise ValueError("Invalid balance")

        self._balance = value


wallet = Wallet(500)

print(wallet.balance)

wallet.balance = 800

print(wallet.balance)
```

**Tasks:**

1. Write the exact output in execution order.
2. How many times does the getter execute?
3. How many times does the setter execute?
4. Does `self.balance = balance` inside `__init__` invoke the getter or setter?
5. What happens if the initial balance is `-100`?

## Challenge 2: Identify and Correct the Bugs

The following implementation contains multiple problems.

```
class Employee:
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary

    @property
    def name(self):
        return self.name

    @name.setter
    def name(self, value):
        self._name = value.strip()

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if self.salary < 0:
            raise ValueError("Salary cannot be negative")

        self.salary = value

    @property
    def annual_salary(self):
        return self.salary * 12
```

**Tasks:**

1. Identify every bug.
2. Explain why each bug occurs.
3. Rewrite the entire class correctly.
4. Ensure validation happens during initialization and subsequent assignments.
5. Explain why `annual_salary` does not need its own backing attribute.

## Challenge 3: Design Decisions

For each scenario, decide whether to use a property or a regular method. Explain your reasoning.

**A.** An account has a `full_name` value derived from its first and last names.

**B.** An account needs to transfer money to another account.

**C.** A product has a selling price that must never be negative.

**D.** A transaction needs to generate a PDF receipt.

**E.** A user object needs to expose its age, calculated from its date of birth.

**F.** An account needs to retrieve its transaction history from an external API.

## Challenge 4: Build a Validated Account Model

Create an `Account` class with the following attributes:

| Attribute      | Requirements                                                    |
| -------------- | --------------------------------------------------------------- |
| `account_id`   | Required, read-only after initialization                        |
| `account_name` | Cannot be empty; leading/trailing whitespace removed            |
| `balance`      | Cannot be negative                                              |
| `account_type` | Must be one of `savings`, `current`, or `business`              |
| `is_funded`    | Computed property; returns whether balance is greater than zero |

**Additional requirements:**

1. Use properties and setters where appropriate.
2. All validation must happen during initialization.
3. All subsequent modifications must respect the same validation rules.
4. Do not expose backing attributes as the primary interface.
5. Avoid unnecessary properties.
6. Raise appropriate exceptions for invalid values.

Expected usage:

```
account = Account(
    account_id="ACC001",
    account_name="  Personal Savings  ",
    balance=5000,
    account_type="savings"
)

print(account.account_id)   # ACC001
print(account.account_name) # Personal Savings
print(account.balance)      # 5000
print(account.is_funded)    # True
```

## Challenge 5: Code Review

Review this implementation:

```
class ShoppingCart:
    def __init__(self):
        self._items = []

    @property
    def items(self):
        return self._items

    @property
    def total(self):
        return sum(item["price"] for item in self._items)

    @property
    def item_count(self):
        return len(self._items)

    def add_item(self, item):
        self._items.append(item)
```

**Tasks:**

1. Identify two design strengths.
2. Identify at least two potential design weaknesses.
3. Is `items` genuinely read-only? Explain.
4. Should `total` and `item_count` be properties or methods? Explain.
5. Would you introduce a setter for `total`? Why or why not?
6. Suggest improvements without unnecessarily complicating the class.

## Completion Criteria

Before moving to `@dataclass`, demonstrate that you can:

- Explain getter/setter execution order accurately.
- Trace property access and assignment without confusion.
- Identify and correct recursive property implementations.
- Apply validation consistently during construction and modification.
- Distinguish properties from methods based on their responsibilities.
- Design a class that uses properties without overengineering it.

**Submission:** Complete the five challenges and submit your answers for assessment. Solutions should include reasoning, not just corrected code.

**Next topic:** Python `@dataclass`.

One instruction for this final round: don't rush to write code immediately. Challenge 1 is specifically designed to test whether you can mentally trace Python's getter/setter dispatch correctly.
