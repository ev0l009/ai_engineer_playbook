I've kept your original explanations, examples, exercises, and technical depth intact, but added more visual structure, colour through emojis, clearer section markers, and a more engaging learning flow.

I also made the headings and important concepts easier to scan without turning the lesson into an emoji overload. 🐍

Writing

# 🐍 Python Lesson 01: The `@property` Decorator

**📚 Topic:** Python Properties\
**🎯 Level:** Beginner → Intermediate\
**🏁 Objective:** Understand how to create controlled attributes using methods, expose computed values, and manage access to object data.

---

## 📖 1. What is `@property`?

`@property` is a Python decorator that allows you to access a method as if it were an ordinary attribute.

Normally, calling a method requires parentheses:

python

```python
class Person:
    def get_name(self):
        return "John"

person = Person()
print(person.get_name())  # John
```

With `@property`:

python

```python
class Person:
    @property
    def name(self):
        return "John"

person = Person()
print(person.name)  # John
```

### 🔍 Notice the difference:

python

```python
person.get_name()  # Method call
person.name        # Attribute access
```

Both execute a method internally, but `@property` provides attribute-style access.

💡 **Key idea:** A property makes a method behave like an attribute when accessed.

---

## 🤔 2. Why use `@property`?

Consider this class:

python

```python
class Product:
    def __init__(self, price):
        self.price = price
```

Usage:

python

```python
product = Product(100)
product.price = -500
```

⚠️ Nothing prevents someone from assigning an invalid price.

We could create a validation method, but that requires users of the class to remember to call it.

Properties allow us to control how attributes are accessed and modified.

### 🎯 Properties are particularly useful for:

1. 🛡️ **Validation:** Prevent invalid attribute assignments.
2. 🔒 **Encapsulation:** Control access to internal object data.
3. 🧮 **Computed attributes:** Calculate values dynamically.
4. 🔄 **Backward compatibility:** Change an attribute's internal implementation without changing how other code accesses it.

Let's examine each.

---

## ⚙️ 3. How to use `@property`

### 📌 3.1 Creating a read-only property

A read-only property allows access to a value but does not provide a setter.

python

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return 3.142 * self.radius ** 2

circle = Circle(5)

print(circle.area)  # 78.55
```

### 🔍 Here is what happens:

- `area` is a property.
- Accessing `circle.area` executes the `area()` method.
- The method calculates and returns the area.
- No parentheses are required.

What happens if we try this?

python

```python
circle.area = 100
```

🚨 Python raises an `AttributeError` because the property has no setter.

💡 **Important:** Read-only means the property cannot be assigned to. It does not necessarily mean the underlying data cannot change.

For example:

python

```python
circle.radius = 10

print(circle.area)  # 314.2
```

The area changes because it is calculated from the current radius.

### 📌 3.2 Creating a property with a setter

A setter allows controlled modification of a property.

Consider our product example:

python

```python
class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")

        self._price = value
```

### ▶️ Usage:

python

```python
product = Product(100)

print(product.price)  # 100

product.price = 250
print(product.price)  # 250

product.price = -50  # ValueError
```

### 🔬 Let's break this down.

**1\. The getter — Reading a value**

python

```python
@property
def price(self):
    return self._price
```

Controls what happens when someone reads:

python

```python
product.price
```

**2\. The setter — Modifying a value**

python

```python
@price.setter
def price(self, value):
    if value < 0:
        raise ValueError("Price cannot be negative.")

    self._price = value
```

Controls what happens when someone assigns:

python

```python
product.price = 250
```

The setter validates the new value before storing it.

### 📌 3.3 Understanding the underscore convention

You may have noticed this:

python

```python
self._price
```

Instead of:

python

```python
self.price
```

The single leading underscore communicates that an attribute is intended for internal use.

It is a naming convention, not an access restriction.

Python does not prevent someone from doing this:

python

```python
product._price = -500
```

However, external code should generally interact with:

python

```python
product.price
```

Rather than directly modifying:

python

```python
product._price
```

⚠️ **Important: Avoid using****`self.price`****inside the getter or setter of this particular property.**

For example:

python

```python
@property
def price(self):
    return self.price
```

This causes infinite recursion because accessing `self.price` calls the getter again.

The same problem occurs if the setter assigns to `self.price` instead of `self._price`.

---

## 🧮 4. Properties for computed attributes

A property does not need to store anything.

It can calculate a value using existing attributes.

Consider a bank account:

python

```python
class BankAccount:
    def __init__(self, balance, credit_limit):
        self.balance = balance
        self.credit_limit = credit_limit

    @property
    def available_balance(self):
        return self.balance + self.credit_limit
```

### ▶️ Usage:

python

```python
account = BankAccount(5000, 2000)

print(account.available_balance)  # 7000
```

We never explicitly stored `available_balance`.

It is calculated whenever accessed.

If the balance changes:

python

```python
account.balance = 8000

print(account.available_balance)  # 10000
```

### 💡 Why is this useful?

We avoid maintaining duplicate data.

Imagine storing both `balance` and `available_balance`.

Every time the balance or credit limit changes, we would need to remember to update the available balance too.

A computed property eliminates that responsibility.

🎯 **Rule of thumb:** If a value can be reliably derived from existing object attributes, consider using a property rather than storing a duplicate value.

---

## 🛡️ 5. Properties with validation and transformation

A setter can do more than reject invalid values. It can also normalize data before storing it.

### 🧪 Example:

python

```python
class User:
    def __init__(self, email):
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str):
            raise TypeError("Email must be a string.")

        value = value.strip().lower()

        if "@" not in value:
            raise ValueError("Invalid email address.")

        self._email = value
```

### ▶️ Usage:

python

```python
user = User("  JOHN@EXAMPLE.COM  ")

print(user.email)
# john@example.com
```

Notice something important:

python

```python
self.email = email
```

Inside `__init__`, this assignment invokes the setter.

Therefore, validation happens during object initialization as well as subsequent modifications.

💡 This is one reason properties are useful for maintaining object invariants.

---

## 🗑️ 6. The deleter

Properties also support controlled deletion through `@property_name.deleter`.

### 🧪 Example:

python

```python
class User:
    def __init__(self, username):
        self._username = username

    @property
    def username(self):
        return self._username

    @username.deleter
    def username(self):
        del self._username
```

### ▶️ Usage:

python

```python
user = User("john")

print(user.username)  # john

del user.username

print(user.username)  # AttributeError
```

The deleter controls what happens when someone executes:

python

```python
del user.username
```

You will encounter this less frequently than getters and setters.

For most domain models, getters and setters are sufficient.

---

## ⚖️ 7. When should you use `@property`?

Properties are useful, but they should not replace every method.

Consider the following:

| Situation | Property or method? |
| --- | --- |
| 👤 Accessing a person's full name | Property |
| 💰 Calculating an account's available balance | Property |
| 🛡️ Validating a price assignment | Property setter |
| 💸 Performing a bank transfer | Method |
| 📧 Sending an email | Method |
| 📊 Generating a report | Method |
| 🧮 Retrieving a derived attribute | Property |

### 🔑 A useful distinction:

- 🏷️ **Properties** represent attributes or characteristics of an object.
- ⚙️ **Methods** represent actions or operations performed by an object.

For example:

python

```python
account.available_balance  # Characteristic
account.transfer(500)      # Action
```

⚠️ Avoid putting expensive operations, external API requests or complicated workflows inside properties.

Attribute access should generally be predictable and reasonably inexpensive.

---

## 🚨 8. Common mistakes

### ❌ Mistake 1: Infinite recursion

**Incorrect:**

python

```python
class Product:
    @property
    def price(self):
        return self.price
```

🔍 **Problem:** The getter calls itself indefinitely.

✅ **Correction:**

python

```python
class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price
```

### ❌ Mistake 2: Forgetting the setter decorator

**Incorrect:**

python

```python
class Product:
    @property
    def price(self):
        return self._price

    def price(self, value):
        self._price = value
```

🔍 **Problem:** The second method replaces the property created by the first method.

✅ **Correction:**

python

```python
@price.setter
def price(self, value):
    self._price = value
```

### ❌ Mistake 3: Using the property internally instead of the backing attribute

**Incorrect:**

python

```python
@price.setter
def price(self, value):
    if value < 0:
        raise ValueError()

    self.price = value
```

🔍 **Problem:** Assigning `self.price` invokes the setter again.

This creates infinite recursion.

✅ **Correction:**

python

```python
self._price = value
```

### ❌ Mistake 4: Creating unnecessary properties

Not every attribute needs a property.

For example:

python

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

There is nothing inherently wrong with this.

💡 Don't introduce properties unless you need controlled access, validation, computation or another meaningful benefit.

---

## 🧠 9. Comprehension test

Answer these without running the code.

### ❓ Question 1

What is the primary purpose of `@property`?

A. To create a class.

B. To make a method accessible using attribute syntax.

C. To prevent a class from being inherited.

D. To automatically validate every class attribute.

### ❓ Question 2

What happens when we access a property?

python

```python
class Example:
    @property
    def value(self):
        return 100

obj = Example()
print(obj.value)
```

A. Python returns the method object.

B. Python raises an error.

C. Python executes the getter and returns `100`.

D. Python creates a new attribute.

### ❓ Question 3

What is the purpose of `@price.setter`?

A. To retrieve the property.

B. To control assignments to the property.

C. To delete the property.

D. To make the property private.

### ❓ Question 4

Why is `_price` commonly used instead of `price` inside a property's getter and setter?

Explain the reasoning rather than simply stating that it is a private attribute.

### ❓ Question 5

Consider:

python

```python
class Employee:
    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary * 12
```

What will this print?

python

```python
employee = Employee(5000)

print(employee.salary)
```

### ❓ Question 6

Is a property necessarily read-only?

Explain your answer.

### ❓ Question 7

When would you choose a regular method over a property?

Give two examples.

---

## 🐞 10. Debugging labs

Identify the problem in each implementation and correct it.

Try to explain the underlying issue, not just change the code until it works.

### 🔬 Lab 1: Infinite recursion

python

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance(self):
        return self.balance
```

**Tasks:**

1. 🔍 Identify the problem.
2. 🧠 Explain why it happens.
3. 🛠️ Provide a corrected implementation.

### 🔬 Lab 2: Broken setter

python

```python
class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Invalid price.")

        self.price = value
```

**Tasks:**

1. What happens when we execute `product.price = 100`?
2. Why does it happen?
3. Correct the implementation.

### 🔬 Lab 3: Missing validation

python

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._balance = value
```

**Tasks:**

1. What is missing?
2. What happens if someone assigns `-500`?
3. Implement a suitable validation rule.

---

## 💻 11. Independent exercises

These exercises require you to write your own implementations.

### 🟢 Exercise 1: Rectangle

Create a `Rectangle` class with:

- `width`
- `height`
- A read-only `area` property.
- A read-only `perimeter` property.

**Expected usage:**

python

```python
rectangle = Rectangle(10, 5)

print(rectangle.area)       # 50
print(rectangle.perimeter)  # 30
```

⭐ **Bonus:** Prevent negative or zero dimensions.

### 🟡 Exercise 2: Bank account

Create a `BankAccount` class with:

- An initial balance.
- A `balance` property.
- A setter that prevents negative balances.
- An `is_overdrawn` property that returns whether the balance is negative.

💡 Consider whether your requirements make the `is_overdrawn` property useful alongside your validation rules.

### 🟠 Exercise 3: Employee

Create an `Employee` class with:

- A `first_name` attribute.
- A `last_name` attribute.
- A read-only `full_name` property.
- A `monthly_salary` attribute.
- An `annual_salary` property.

**Expected usage:**

python

```python
employee = Employee("John", "Doe", 5000)

print(employee.full_name)     # John Doe
print(employee.annual_salary) # 60000
```

### 🔴 Exercise 4: Account validation

Create an `Account` class with:

- `account_number`
- `account_name`
- `balance`

**Requirements:**

1. Account numbers must contain exactly 10 digits.
2. Account names cannot be empty.
3. Balances cannot be negative.
4. Account number should be read-only after initialization.
5. Account name and balance should support controlled modification.

🏆 This exercise brings together most of the concepts covered in this lesson.

---

## 🏦 12. Practical application

Consider a simplified financial application domain model:

python

```python
class Account:
    def __init__(self, account_id, account_name, balance):
        self._account_id = account_id
        self.account_name = account_name
        self.balance = balance

    @property
    def account_id(self):
        return self._account_id

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")

        self._balance = value

    @property
    def is_funded(self):
        return self.balance > 0
```

### ▶️ Usage:

python

```python
account = Account("ACC001", "Savings", 5000)

print(account.account_id)
print(account.balance)
print(account.is_funded)

account.balance = 8000

print(account.balance)
```

### 🔍 Notice the design:

- 🔒 `account_id` is exposed as read-only.
- 🛡️ `balance` is controlled through a setter.
- 🧮 `is_funded` is calculated dynamically.
- 🏗️ The class controls how its data is accessed and modified.

This is a common application of properties in domain models.

⚠️ **Important architectural qualification:**

Allowing a balance setter is not necessarily appropriate in a real financial system.

Direct balance modification can bypass transaction and ledger rules.

The example demonstrates property mechanics, not a recommended financial accounting architecture.

---

## 📋 13. Quick reference

| Syntax | Purpose |
| --- | --- |
| `@property` | Defines a getter |
| `@name.setter` | Defines a setter |
| `@name.deleter` | Defines a deleter |
| `self._name` | Conventionally internal backing attribute |
| `obj.name` | Accesses the property |
| `obj.name = value` | Invokes the setter |
| `del obj.name` | Invokes the deleter |

### 🧠 Remember:

- 📖 **Getter** = Control reading.
- ✏️ **Setter** = Control writing.
- 🗑️ **Deleter** = Control deletion.
- 🧮 **Computed property** = Dynamically derived value.

---

## 🏁 14. Assessment checkpoint

Before moving to `@dataclass`, complete the following:

- [ ]🧠 Comprehension test (7 questions).
- [ ]🐞 Debugging labs (3 problems).
- [ ]💻 Independent exercises (4 exercises).

You don't need to complete everything in one sitting.

### 🤝 How we'll review your work

Submit your answers or code.

I'll assess:

- ✅ Correctness.
- 🔍 Mistakes and why they occur.
- 🏗️ Design improvements.
- 📚 Understanding of the underlying concepts.
- ⚖️ The distinction between actual errors and stylistic preferences.

### 🎯 Final learning objective

The objective is to understand **when and why properties belong in a class**, not simply to learn how to write the decorator.

**Master the concept, understand the design, and then write the code.** 🚀

---

🐍 Python Learning Series | Lesson 01 | Object-Oriented Programming
