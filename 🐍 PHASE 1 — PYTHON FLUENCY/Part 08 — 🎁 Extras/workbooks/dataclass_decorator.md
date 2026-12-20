# 🐍 Python Lesson 02: The `@dataclass` Decorator

**📚 Topic:** Python Dataclasses\
**🎯 Level:** Beginner → Intermediate\
**🏁 Objective:** Understand how to create clean, maintainable data-oriented classes using `@dataclass`, understand the methods it generates, and know when to use it instead of a regular class.

---

## 🧠 1. What is `@dataclass`?

`@dataclass` is a decorator provided by Python's built-in `dataclasses` module.

It simplifies the creation of classes primarily designed to store and represent data.

Consider a regular Python class:

python

```python
class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

employee = Employee("John", 30, 5000)
```

Notice how much code is required just to initialize three attributes.

Now consider the same class using `@dataclass`:

python

```python
from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    age: int
    salary: float

employee = Employee("John", 30, 5000)
```

✨ That's it\!

Python automatically generates the `__init__()` method and other useful methods for us.

**💡 Key idea:** `@dataclass` reduces boilerplate when creating classes whose primary responsibility is holding data.

## 🚀 2. Why use `@dataclass`?

Imagine developing an application with several domain models:

- 🏦 Account
- 💳 Transaction
- 👤 Customer
- 📦 Product
- 👨‍💼 Employee

Each model may contain several attributes.

Writing repetitive initialization methods, comparison methods and representations for every class introduces unnecessary boilerplate.

Dataclasses help by automatically generating commonly needed methods.

By default, `@dataclass` generates:

| Method | Purpose |
| --- | --- |
| `__init__()` | Initializes object attributes |
| `__repr__()` | Provides a useful string representation |
| `__eq__()` | Compares objects by their fields |

Other methods can be generated through configuration.

For example, ordering methods can be generated using `order=True`.

⚠️ **Important:** Dataclasses don't eliminate the need for business logic, validation or carefully designed class behavior.

They eliminate repetitive code.

---

## 🛠️ 3. How to create a dataclass

### 3.1 Basic syntax

python

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int
```

Create an instance:

python

```python
product = Product("Laptop", 1500.00, 5)
```

Access its attributes:

python

```python
print(product.name)
print(product.price)
print(product.quantity)
```

Python automatically generates an initializer equivalent in principle to:

python

```python
def __init__(self, name: str, price: float, quantity: int):
    self.name = name
    self.price = price
    self.quantity = quantity
```

You don't need to write that yourself. 🎉

### 3.2 Understanding type annotations

Look at this:

python

```python
name: str
price: float
quantity: int
```

These are type annotations.

They communicate the expected types of the attributes.

However, Python does not automatically enforce these types at runtime.

For example:

python

```python
product = Product(100, "expensive", "many")
```

This can execute successfully despite the values not matching the annotations.

**🤔 Why?**

Because type annotations are primarily metadata used by developers, IDEs and static type checkers.

If runtime validation is required, you must implement it yourself or use an appropriate validation library.

---

## ⚙️ 4. Understanding automatically generated methods

Let's examine the three important methods.

### 4.1 `__init__()` 🔧

The initializer assigns the supplied values to the instance.

python

```python
from dataclasses import dataclass

@dataclass
class Account:
    account_id: str
    account_name: str
    balance: int
```

Usage:

python

```python
account = Account("ACC001", "Savings", 500000)
```

Python effectively performs:

python

```python
account.account_id = "ACC001"
account.account_name = "Savings"
account.balance = 500000
```

No manual initializer is necessary.

### 4.2 `__repr__()` 🔍

The representation method provides a useful description of an object.

python

```python
print(account)
```

Output:

text

```text
Account(account_id='ACC001', account_name='Savings', balance=500000)
```

This is particularly useful when debugging.

You can inspect an object without manually printing every attribute.

### 4.3 `__eq__()` ⚖️

Dataclasses generate equality comparison based on their fields by default.

python

```python
account1 = Account("ACC001", "Savings", 500000)
account2 = Account("ACC001", "Savings", 500000)

print(account1 == account2)
```

Output:

text

```text
True
```

Why?

Because both objects contain identical field values.

Compare that with ordinary classes without a custom equality implementation:

python

```python
class Account:
    def __init__(self, account_id):
        self.account_id = account_id

account1 = Account("ACC001")
account2 = Account("ACC001")

print(account1 == account2)
```

Output:

text

```text
False
```

Ordinary classes use identity-based equality by default.

Dataclasses change this behavior by generating field-based equality.

⚠️ **Important:** Equality does not mean two variables refer to the same object.

python

```python
print(account1 is account2)
```

For two separately created objects, this returns `False`, even if their values are identical.

---

## 🎯 5. Default values

Dataclasses allow attributes to have default values.

python

```python
from dataclasses import dataclass

@dataclass
class Account:
    account_id: str
    account_name: str
    balance: int = 0
    is_active: bool = True
```

Usage:

python

```python
account = Account("ACC001", "Savings")

print(account.balance)    # 0
print(account.is_active)  # True
```

You can also override defaults:

python

```python
account = Account("ACC002", "Current", 500000, False)
```

### ⚠️ Important: Field ordering

Required fields must come before fields with default values.

Incorrect:

python

```python
@dataclass
class Account:
    balance: int = 0
    account_id: str
```

This raises a `TypeError` because a non-default field follows a default field.

Correct:

python

```python
@dataclass
class Account:
    account_id: str
    balance: int = 0
```

💡 Remember this rule when designing dataclasses.

---

## 🔥 6. Mutable defaults and `default_factory`

This is an important concept.

Consider:

python

```python
@dataclass
class ShoppingCart:
    items: list = []
```

This is invalid in modern Python dataclasses.

Dataclasses reject common mutable defaults such as lists and dictionaries because they can cause objects to share mutable state.

Instead, use `field(default_factory=...)`.

python

```python
from dataclasses import dataclass, field

@dataclass
class ShoppingCart:
    items: list = field(default_factory=list)
```

Now:

python

```python
cart1 = ShoppingCart()
cart2 = ShoppingCart()

cart1.items.append("Laptop")

print(cart1.items)  # ['Laptop']
print(cart2.items)  # []
```

Each instance receives its own list. 🎉

Compare:

python

```python
items: list = field(default_factory=list)
```

The `default_factory` tells Python to call `list()` separately whenever a new instance needs a default value.

For dictionaries:

python

```python
metadata: dict = field(default_factory=dict)
```

For sets:

python

```python
tags: set = field(default_factory=set)
```

**📌 Rule:** Use `default_factory` for mutable default values that should be created separately for every instance.

---

## 🧰 7. The `field()` function

The `field()` function allows you to configure individual dataclass attributes.

Import it:

python

```python
from dataclasses import dataclass, field
```

Some useful options:

| Option | Purpose |
| --- | --- |
| `default` | Supplies a default value |
| `default_factory` | Generates a default value |
| `init` | Controls whether the field appears in the generated initializer |
| `repr` | Controls whether the field appears in the generated representation |
| `compare` | Controls whether the field participates in equality comparisons |

### 🔐 Example: Hiding an attribute from `repr`

python

```python
@dataclass
class User:
    username: str
    password: str = field(repr=False)
```

Usage:

python

```python
user = User("john", "secret123")
print(user)
```

Output:

text

```text
User(username='john')
```

The password still exists. It is simply excluded from the generated representation.

This is useful for sensitive or verbose fields, although it is not a complete security mechanism.

### ⚙️ Example: Excluding a field from initialization

python

```python
@dataclass
class Employee:
    name: str
    employee_id: str
    department: str = field(init=False, default="General")
```

Usage:

python

```python
employee = Employee("John", "EMP001")

print(employee.department)  # General
```

You cannot supply `department` through the generated initializer.

You can still modify it later unless the class has other restrictions.

---

## 🧪 8. `__post_init__()`: Initialization after the generated initializer

What if you need validation or additional processing during object creation?

You can use `__post_init__()`.

python

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Price cannot be negative.")
```

Usage:

python

```python
product = Product("Laptop", 1500)
invalid_product = Product("Phone", -500)
```

The second instance raises a `ValueError`.

**🤔 Why?**

Because Python performs the following sequence:

1. Generates and executes `__init__()`.
2. Assigns the supplied values to the fields.
3. Calls `__post_init__()` automatically.
4. Executes your additional initialization logic.

This makes `__post_init__()` useful for validation and derived initialization.

⚠️ **Important:** `__post_init__()` runs automatically when the generated initializer is used. If you provide your own `__init__()`, Python does not automatically call `__post_init__()` for you.

---

## 🔒 9. Immutable dataclasses with `frozen=True`

By default, dataclass instances are mutable.

python

```python
@dataclass
class Product:
    name: str
    price: float

product = Product("Laptop", 1500)
product.price = 1800
```

This works.

But sometimes you want an object whose attributes cannot be reassigned after initialization.

Use `frozen=True`.

python

```python
@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    amount: int
    transaction_type: str
```

Usage:

python

```python
transaction = Transaction("TRX001", 50000, "INCOME")
transaction.amount = 100000
```

This raises a `FrozenInstanceError`.

**🤔 Why is this useful?**

Consider financial transaction records.

Once a transaction has been created, allowing arbitrary modifications could compromise the integrity of transaction history.

A frozen dataclass helps enforce immutability at the attribute-assignment level.

However, there is an important distinction:

`frozen=True` **does not recursively freeze mutable objects inside the dataclass.**

For example:

python

```python
@dataclass(frozen=True)
class User:
    name: str
    tags: list = field(default_factory=list)
```

This is still possible:

python

```python
user = User("John")
user.tags.append("Python")
```

The `tags` attribute cannot be reassigned, but its underlying list remains mutable.

---

## 📊 10. Ordering dataclasses

You can ask Python to generate comparison methods using `order=True`.

python

```python
@dataclass(order=True)
class Product:
    price: int
    name: str
```

Now:

python

```python
product1 = Product(500, "Phone")
product2 = Product(1000, "Laptop")

print(product1 < product2)  # True
```

Python compares fields in their declared order.

In this example:

1. It compares `price`.
2. If prices are equal, it compares `name`.

⚠️ Be careful: ordering is lexicographical by field declaration order, not automatically based on what makes business sense.

Only enable ordering when that comparison has a meaningful interpretation for your domain.

---

## 🏗️ 11. Using `@property` and `@dataclass` together

Now let's combine what we learned in the previous lesson.

A dataclass can also contain properties.

python

```python
from dataclasses import dataclass

@dataclass
class Rectangle:
    width: float
    height: float

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)
```

Usage:

python

```python
rectangle = Rectangle(10, 5)

print(rectangle.width)      # 10
print(rectangle.height)     # 5
print(rectangle.area)       # 50
print(rectangle.perimeter)  # 30
```

The dataclass generates the initializer and other methods.

The properties provide calculated attributes.

This is a useful combination when a class primarily represents data but also needs derived values.

### 💼 A more practical example

python

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    amount: int
    transaction_type: str

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Transaction amount must be positive.")

    @property
    def is_income(self):
        return self.transaction_type == "INCOME"

    @property
    def is_expense(self):
        return self.transaction_type == "EXPENSE"
```

Usage:

python

```python
transaction = Transaction("TRX001", 50000, "INCOME")

print(transaction.is_income)   # True
print(transaction.is_expense)  # False
```

Notice:

- `@dataclass` handles repetitive initialization.
- `frozen=True` prevents field reassignment.
- `__post_init__()` validates the transaction.
- Properties expose useful derived information.

This is a common pattern in domain modelling.

---

## 🎯 12. When should you use `@dataclass`?

Dataclasses are particularly useful for:

- 🏗️ Domain models.
- 📦 Data transfer objects (DTOs).
- ⚙️ Configuration objects.
- 🗂️ Structured application records.
- 🔒 Immutable value objects.
- 📋 Objects that primarily hold and represent data.

However, not every class should be a dataclass.

Consider:

python

```python
class EmailService:
    def send_email(self, recipient, message):
        # Sending logic
        pass
```

This class primarily performs operations.

A dataclass would offer little benefit here.

Compare:

python

```python
@dataclass
class EmailMessage:
    recipient: str
    subject: str
    body: str
```

This class primarily represents data.

A dataclass is appropriate.

**💡 Rule of thumb:**

- 📦 Primarily holding data? Consider `@dataclass`.
- ⚙️ Primarily performing operations? Consider a regular class.
- 🔄 Need both? A dataclass can still contain methods and properties.

---

## 🚨 13. Common mistakes and misconceptions

### ❌ Mistake 1: Assuming annotations enforce types

python

```python
@dataclass
class Product:
    price: float

product = Product("expensive")
```

This does not automatically raise a type error.

Annotations are not runtime validation.

### ❌ Mistake 2: Using mutable defaults

Incorrect:

python

```python
@dataclass
class Cart:
    items: list = []
```

Correct:

python

```python
@dataclass
class Cart:
    items: list = field(default_factory=list)
```

### ❌ Mistake 3: Forgetting field ordering

Incorrect:

python

```python
@dataclass
class User:
    age: int = 18
    name: str
```

Correct:

python

```python
@dataclass
class User:
    name: str
    age: int = 18
```

### ❌ Mistake 4: Assuming frozen means deeply immutable

python

```python
@dataclass(frozen=True)
class Example:
    values: list = field(default_factory=list)
```

The attribute cannot be reassigned, but the list can still be modified.

### ❌ Mistake 5: Assuming `__post_init__()` is a replacement for all validation

`__post_init__()` handles initialization-time validation.

If a mutable dataclass allows its fields to be reassigned later, those subsequent assignments can bypass the original validation.

You may need properties with setters, explicit methods or an immutable design.

---

## 📚 14. Quick reference

| Syntax | Purpose |
| --- | --- |
| `@dataclass` | Generates common class methods |
| `field()` | Configures individual fields |
| `default=` | Supplies a default value |
| `default_factory=` | Creates a fresh default value |
| `init=False` | Excludes a field from generated initialization |
| `repr=False` | Excludes a field from generated representation |
| `compare=False` | Excludes a field from generated equality comparisons |
| `frozen=True` | Prevents field reassignment |
| `order=True` | Generates ordering methods |
| `__post_init__()` | Runs additional logic after generated initialization |

---

# 🧠 15. Comprehension test

**🎯 Instructions:** Answer without running the code.

### ❓ Q1. What is the primary purpose of `@dataclass`?

A. To make all class attributes private.

B. To simplify the creation of data-oriented classes by generating common methods.

C. To enforce runtime type checking.

D. To prevent object modification.

### ❓ Q2. Which methods are generated by default?

A. `__init__()`, `__repr__()`, `__eq__()`.

B. `__init__()`, `__str__()`, `__del__()`.

C. `__getattr__()`, `__setattr__()`, `__call__()`.

D. Only `__init__()`.

### ❓ Q3. What is the purpose of `default_factory`?

A. To validate an attribute.

B. To create a new default value when needed for each instance.

C. To make an attribute read-only.

D. To generate the initializer.

### ❓ Q4. Does `@dataclass` automatically enforce type annotations at runtime?

Explain your answer.

### ❓ Q5. What happens when `frozen=True` is applied?

Explain what it prevents and what it does not prevent.

### ❓ Q6. What is the purpose of `__post_init__()`?

When does Python execute it?

### ❓ Q7. Consider:

python

```python
@dataclass
class Product:
    name: str
    price: int = 100
    quantity: int = 1
```

Is this valid? Explain why.

### ❓ Q8. Consider:

python

```python
@dataclass
class User:
    name: str
    tags: list = field(default_factory=list)
```

If we create two users, will they share the same list?

Explain why.

### ❓ Q9. What is the difference between these two declarations?

python

```python
balance: int = 0
```

python

```python
balance: int = field(default=0, init=False)
```

### ❓ Q10. When would you choose a regular class over a dataclass?

Give two practical examples.

---

# 🐛 16. Debugging labs

## 🔬 Lab 1: Mutable defaults

python

```python
from dataclasses import dataclass

@dataclass
class ShoppingCart:
    items: list = []
```

**Tasks:**

1. Identify the problem.
2. Explain why the implementation is problematic.
3. Correct it using the appropriate dataclasses utility.

## 🔬 Lab 2: Field ordering

python

```python
@dataclass
class Employee:
    salary: int = 5000
    name: str
    department: str = "General"
```

**Tasks:**

1. Why does this fail?
2. Correct the field ordering.
3. Explain the relationship between required and default fields.

## 🔬 Lab 3: Validation bypass

python

```python
@dataclass
class Account:
    balance: int

    def __post_init__(self):
        if self.balance < 0:
            raise ValueError("Invalid balance")
```

Consider:

python

```python
account = Account(5000)
account.balance = -1000
```

**Tasks:**

1. Does the assignment raise an exception?
2. Why or why not?
3. Provide two possible design approaches to prevent invalid balances.

## 🔬 Lab 4: Shallow immutability

python

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class User:
    username: str
    permissions: list = field(default_factory=list)
```

Consider:

python

```python
user = User("john")
user.username = "jane"
user.permissions.append("admin")
```

**Tasks:**

1. Which statement raises an exception?
2. Which statement succeeds?
3. Explain why.
4. Suggest a better design if the permissions collection must also be immutable.

---

# 💻 17. Independent exercises

## 🏋️ Exercise 1: Product

Create a `Product` dataclass with:

- `product_id: str`
- `name: str`
- `price: int`
- `quantity: int = 1`

**Requirements:**

1. Product ID and name are required.
2. Price must be positive.
3. Quantity must be positive.
4. Use `__post_init__()` for validation.
5. Add a read-only `total_value` property.

**Expected usage:**

python

```python
product = Product("PRD001", "Laptop", 500000, 2)

print(product.total_value)  # 1000000
```

## 🏋️ Exercise 2: Transaction

Create an immutable transaction dataclass.

**Attributes:**

- `transaction_id`
- `amount`
- `transaction_type`
- `description`

**Requirements:**

1. Use `frozen=True`.
2. Amount must be positive.
3. Transaction type must be either `INCOME` or `EXPENSE`.
4. Add an `is_income` property.
5. Add an `is_expense` property.

## 🏋️ Exercise 3: Student records

Create a `Student` dataclass with:

- `student_id`
- `name`
- `scores`

**Requirements:**

1. Scores should use `default_factory`.
2. Calculate the average score using a property.
3. Provide a property that returns the student's grade.
4. Validate scores to ensure they are between 0 and 100.

Choose reasonable grade boundaries and document them.

## 🏋️ Exercise 4: Account model

Create an `Account` dataclass with:

- `account_id`
- `account_name`
- `account_type`
- `created_at`
- `status`

**Requirements:**

1. Use appropriate type annotations.
2. Use defaults where sensible.
3. Validate required fields.
4. Prevent accidental modification after initialization.
5. Add a property that indicates whether the account is active.
6. Explain why you chose your dataclass configuration.

---

# 🌍 18. Practical application: Domain modelling

Consider how a transaction could be represented in a real application.

python

```python
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True, slots=True)
class Transaction:
    id: str
    amount: int
    transaction_date: date
    transaction_type: str
    description: str = ""

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount must be positive.")

        if not isinstance(self.transaction_date, date):
            raise TypeError("Invalid transaction date.")

    @property
    def is_income(self):
        return self.transaction_type == "INCOME"

    @property
    def is_expense(self):
        return self.transaction_type == "EXPENSE"
```

Three things deserve attention.

### 🔒 1. `frozen=True`

Prevents reassignment of transaction attributes.

### ⚡ 2. `slots=True`

Creates slots for declared attributes, reducing per-instance memory overhead and preventing arbitrary undeclared attributes from being added.

### 🏗️ 3. `@property`

Provides convenient access to derived information.

⚠️ One important limitation: `slots=True` and `frozen=True` do not replace business validation or guarantee complete immutability of nested mutable objects.

Also, in a production financial application, you would typically use an enum for transaction types rather than unrestricted strings.

This is a starting point for understanding how dataclasses fit into domain modelling, not a complete production implementation.

---

# 🏆 19. Completion checkpoint

Before moving on, demonstrate that you can:

- [ ]Explain what `@dataclass` generates.
- [ ]Understand field annotations and default values.
- [ ]Use `default_factory` correctly.
- [ ]Explain `field()` configuration.
- [ ]Apply `__post_init__()` for validation.
- [ ]Understand `frozen=True` and its limitations.
- [ ]Combine dataclasses with properties.
- [ ]Decide when a dataclass is appropriate.
- [ ]Recognize when a regular class is a better choice.

### 🎓 Final submission

Complete the comprehension test, debugging labs and independent exercises.

Submit your work for assessment.

**🚀 Remember:** Writing Python code is one thing. Understanding why your code works, recognizing potential problems, and designing maintainable solutions is what makes you a better Python developer.

**Happy coding\! 🐍💻**