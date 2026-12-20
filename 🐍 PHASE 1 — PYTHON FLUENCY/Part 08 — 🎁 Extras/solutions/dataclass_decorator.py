# 🧠 9. Comprehension test solutions
❓ Question 1
B. To make a method accessible using attribute syntax.

❓ Question 2
C. Python executes the getter and returns 100.

❓ Question 3
B. To control assignments to the property.

❓ Question 4
Mainly to prevent an infinite recursion error. Usually, `obj.price` should be the property while the backing attribute `obj._price` holds the value. So calling `obj.price` again in the `price.setter` or `price.getter` will cause a `RecursionError`. Also, it's standard convention for `obj._attribute` to hold values with properties being assessed through `obj.attribute`.
NOTE: `_price` does not technically prevent recursion by itself. It's the decision to access `_price` inside the getter and setter instead of `price` that prevents recursion.

❓ Question 5
60000

❓ Question 6
No, a property provides controlled access and modification but it's value can still change either when a setter is provided or the an attribute from which the property is derived changes. Consider for example;
class Person:
    def __init__(self, first_name, last_name):
        if (
            not isinstance(first_name, str) 
            or not isinstance(last_name,str) 
            or not first_name.strip() 
            or not last_name.strip()
        ):
            raise ValueError("Names must be non-empty strings.")
        self._first_name = first_name
        self._last_name = last_name

    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"

person = Person("Jon", "Doe")   # intializes an instance with self._first_name = "Jon" and self._last_name = "Doe"
print(person.full_name)         # "Jon Doe" as derived property value
person.full_name = "Jane Doe"   # AttributeError as there is no setter, so the property is read-only 
person._last_name = "Susan"     # atribute from which full_name is derived changes
print(person.full_name)         # "Jon Susan" is the new value

- A property without a setter cannot be directly assigned to.
- A property can still return different values when its underlying attributes change.
NOTE: A property is read-only through that property interface, not necessarily immutable.

❓ Question 7
Prefer a regular method when:
- Multiple arguments are required.
- The operation performs a significant action or has side effects.
- The operation involves expensive computation or external API calls.
- The operation requires explicit execution rather than appearing to be simple attribute access.

For example;
- annual salary derived from salary attribute ---> property
- product availability in stock by checking if quantity is greater than 0 ----> property

- sending/reading emails ---> regular method
- reading pdfs ---> regular method
- validating transaction history ---> regular method

One nuance: expensive computation alone doesn't automatically rule out a property, but it is a good reason to consider a method.
# Rating 9/10


# 🐞 10. Debugging labs
🔍 Identify the problem.
Problem 1: AttributeError during initialization
Problem 2: RecursionError when balance.getter is called

🧠 Explain why it happens.
Problem 1: There is no setter and so assignments cannot be made to the balance property.
Problem 2: The balance getter returns `self.balance` which is a call to itself - a recursive loop

🛠️ Provide a corrected implementation.
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

-> Store the balance value in a backing attribue (self._balance) in __init__()
-> Return the backing attribute in the getter


🔬 Lab 2: Broken setter
What happens when we execute product.price = 100?
A RecursionError is raised

Why does it happen?
`self.price = value` in price.setter triggers price.setter again, so a recursive loop.

Correct the implementation.
class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Invalid price.")
        self._price = value

-> Assign `value` in price.setter to the backing attribute(self._price)
-> Also, assign `price` to `self.price` to trigger price.setter in __init__() to prevent instances with invalid price values.


🔬 Lab 3: Missing validation
What is missing?
Validation or invariant enforcement in the balance setter.

What happens if someone assigns -500?
It succeeds even though it's invalid.

Implement a suitable validation rule.
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be less than 0.")
        self._balance = value
-> Call balance.setter in __init__() so instaances with invalid balance values are not created in the first place.
# Rating 9.5/10



💻 11. Independent exercises
🟢 Exercise 1: Rectangle
class Rectangle:
    def __init__(self, width: int | float, height: int | float):
        self.width = width
        self.height = height

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Width must be a number greater than 0.") 
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Height must be a number greater than 0.") 
        self._height = value

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * (self.width + self.height)
# Rating -> 9.5/10


🟡 Exercise 2: Bank account
import math

class BankAccount:
    def __init__(self, balance: float | int) -> None:
        self.balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float)) 
            or value < 0 
            or not math.isfinite(value)
        ):
            raise ValueError("Balance must be a finite non-negative number.")
        self._balance = float(value)

    @property
    def is_overdrawn(self) -> bool:
        return self.balance < 0

'''is_overdrawn property is not quite useful since it will always evaluate to False for every object instance because negative balance values are always rejected.'''
# Rating -> 10/10


🟠 Exercise 3: Employee
import math

class Employee:
    def __init__( self,  first_name: str, last_name: str, monthly_salary: int | float) -> None:
        if (
            not isinstance(first_name, str)
            or not isinstance(last_name, str)
            or not first_name.strip()
            or not last_name.strip()
        ):
            raise ValueError("First and last names must be non-empty strings.")
        self.first_name = first_name.strip().capitalize()
        self.last_name = last_name.strip().capitalize()

        if (
            isinstance(monthly_salary, bool)
            or not isinstance(monthly_salary, (int, float))
            or not math.isfinite(monthly_salary)
            or monthly_salary <= 0
        ):
            raise ValueError("Monthly salary must be greater than 0.")
        self.monthly_salary = monthly_salary

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    @property
    def annual_salary(self) -> int | float:
        return self.monthly_salary * 12
# Rating 9.5/10


🔴 Exercise 4: Account validation
import math

class Account:
    def __init__(
        self, 
        account_number: int, 
        account_name: str, 
        balance: int | float
    ) -> None:
        if type(account_number) is not int or len(str(account_number)) != 10 or account_number < 0:
            raise ValueError("Account number must contain exactly 10 digits.")
        self._account_number = str(abs(account_number))

        self.account_name = account_name
        self.balance = balance

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def account_name(self) -> str:
        return self._account_name

    @account_name.setter
    def account_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Account name must be a non-empty string.")
        self._account_name = value.strip().title()

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value):
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float)) 
            or not math.isfinite(value)
            or value < 0
        ):
            raise ValueError("Balance must be a finite non-negative number.")
        self._balance = float(value)
# Rating 8.5/10