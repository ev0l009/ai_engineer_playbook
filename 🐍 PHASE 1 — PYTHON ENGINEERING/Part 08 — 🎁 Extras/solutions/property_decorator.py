"""❓ Question 1
B. To make a method accessible using attribute syntax."""

"""❓ Question 2
C. Python executes the getter and returns 100."""

"""❓ Question 3
B. To control assignments to the property."""

"""❓ Question 4
The _price naming is a convention that tells developers that the price attribute is internally accessed and should not be exposed. Since property getter usually uses 'price', calling self.price would trigger the getter and cause an infinite loop. The same goes for the setter. Hence, during initialization, a price attempts to get assigned to the price getter, this then triggers the price.setter which assigns the value to _price if validation or normalization checks and then gets returned by the price.getter.

Correction: Using _price avoids infinite recursion because the property name (price) and the backing attribute (_price) are distinct. Inside @property def price, reading self.price would invoke the getter again, and inside @price.setter, assigning self.price = value would invoke the setter again—both leading to a RecursionError. Storing the underlying data in self._price follows the convention for internal attributes and gives the getter and setter a separate target to read from and write to (including when __init__ assigns to self.price after defining a setter)."""

'''❓ Question 5
60000'''


'''❓ Question 6
No. Property controls assignments to but does not guarantee immutability. Basically, you can read (getter) and assign to based on set rules (setter), but the property itself can change.

Correction
No. A @property is read-only only when no setter is defined. Adding a @<name>.setter allows assignment under custom validation or rules, and the returned value can also change over time if underlying state or computed inputs change.
'''

'''❓ Question 7
I would prefer a regular method over a property when I have to perform more complex logic aside just wanting to access the method as I would an attribute. For example;
=> ID generation ----> method
=> Ledger calculated balance ----> method

=> Normalize, validate and return fullname ---> @property
=> Calculate total total cost of an item ---> @property

Correction
Choose a regular method when the action has side effects, requires arguments, generates new values/IDs, or performs non-trivial work that callers shouldn't mistake for cheap attribute access.

ID generation (e.g., generate_ticket_id()): creates a new value/state on each call rather than reading an existing attribute.

Parameterized or heavy ledger calculation (e.g., balance_as_of(date)): takes arguments or runs a noticeable computation over transaction history.
'''

'''Debugging labs
🔬 Lab 1: Infinite recursion
Problem => Infinite recursion
Why => During initalization, self.balance triggers balance.getter which returns again self.balance thus triggering a RecursionError.
Fix => Store 'balance' in a backing variable 'self._balance' and return the backing attribute from the property.

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance
Reading account.balance calls the balance getter once and returns self._balance without re-invoking the getter.




🔬 Lab 2: Broken setter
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
Executing product.price = 100 invokes @price.setter directly, validates value > 0, and writes to self._price.




🔬 Lab 3: Missing validation
What is missing?
Checks for balance validity
What happens if someone assigns -500?
It gets assigned successfully though its invalid
Implement a suitable validation rule.
if value < 0:
    raise ValueError("Balance cannot be negative")
'''




'''Independent exercises
🟢 Exercise 1: Rectangle'''
class Rectangle:
    def __init__(self, width, height) -> None:
        self.width = width
        self.height = height
    
    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        if value <= 0:
            raise ValueError("Width must be greater than zero.")
        self._width = value

    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be greater than zero.")
        self._height = value

    @property
    def area(self):
        return self.width * self.height
    
    @property
    def perimeter(self):
        return 2 * (self.width + self.height)



'''🟡 Exercise 2: Bank account'''
class BankAccount:
    def __init__(self, initial_balance: float = 0.0) -> None:
        self.balance = initial_balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    @property
    def is_overdrawn(self) -> bool:
        return self.balance < 0
    
account=BankAccount(-10)
print(account.is_overdrawn)



'''🟠 Exercise 3: Employee'''
class Employee:
    def __init__(self, first_name, last_name, monthly_salary) -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.monthly_salary = monthly_salary
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def annual_salary(self):
        return self.monthly_salary*12
    



'''🔴 Exercise 4: Account validation'''
class Account:
    def __init__(
        self, 
        account_number, 
        account_name, 
        balance
    ) -> None:
        
        if len(account_number) != 10 or not account_number.isascii() or not account_number.isdigit():
            raise ValueError("Inavlid account number")
        self._account_number = account_number

        self.account_name = account_name

        self.balance = balance

    @property
    def account_number(self):
        return self._account_number
    
    @property
    def account_name(self):
        return self._account_name
    
    @account_name.setter
    def account_name(self,value):
        if not value.strip():
            raise ValueError("Account name cannot be empty.")
        self._account_name = value

    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Account balance cannot be negative")
        self._balance = value