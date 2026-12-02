"""❓ Question 1
B. To make a method accessible using attribute syntax."""

"""❓ Question 2
C. Python executes the getter and returns 100."""

"""❓ Question 3
B. To control assignments to the property."""

"""❓ Question 4
Why is _price commonly used instead of price inside a property's getter and setter? Explain the reasoning rather than simply stating that it is a private attribute.

The _price naming is a convention that tells developers that the price attribute is internally accessed and should not be exposed. Since property getter usually uses 'price', calling self.price would trigger the getter and cause an infinite loop. The same goes for the setter. Hence, during initialization, a price attempts to get assigned to the price getter, this then triggers the price.setter which assigns the value to _price if validation or normalization checks and then gets returned by the price.getter.

Correction: Using _price avoids infinite recursion because the property name (price) and the backing attribute (_price) are distinct. Inside @property def price, reading self.price would invoke the getter again, and inside @price.setter, assigning self.price = value would invoke the setter again—both leading to a RecursionError. Storing the underlying data in self._price follows the convention for internal attributes and gives the getter and setter a separate target to read from and write to (including when __init__ assigns to self.price after defining a setter)."""

'''❓ Question 5
60000'''


'''❓ Question 6
Is a property necessarily read-only? Explain your answer.

No. Property controls assignments to but does not guarantee immutability. Basically, you can read (getter) and assign to based on set rules (setter), but the property itself can change.

Correction
No. A @property is read-only only when no setter is defined. Adding a @<name>.setter allows assignment under custom validation or rules, and the returned value can also change over time if underlying state or computed inputs change.
'''

'''❓ Question 7
When would you choose a regular method over a property? Give two examples.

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



'''Challenge 2: Identify and Correct the Bugs
- class args name and salary are stored in backing attributes instead of going validation in name.setter and salary.setters respectively
- RecursionError at name.getter
- name.setter lacks invariant enforcement
- salary.setter runs checks on salary.getter instead of value
- RecursionError at salary.setter
- return self.name in name.setter runs name.setter again, thus a recursive loop
- self.salary = value in salary.setter runs salary.setter again, so a recursive loop
- annual_salary.getter is using the unvalidated value returned from salary.setter
'''

class Employee:
    def __init__(self, name: str, salary: float) -> None:
        self.name = name
        self.salary = salary

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def salary(self) -> float:
        return self._salary

    @salary.setter
    def salary(self, value: float) -> None:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Salary cannot be negative.")
        self._salary = value

    @property
    def annual_salary(self) -> float:
        return self.salary * 12
    

'''because its value can be computed

Why annual_salary needs no backing attribute: It is a derived/computed value calculated on demand from self.salary * 12. Storing it separately would duplicate state and risk going out of sync whenever salary changes.'''


'''Challenge 3: Design Decisions
A. property => full name can be computed and derived from first and last name
B. method => more complex operation, requires many arguments
C. property => property to enforce invariant
D. method => more complex operation#
E. property => age can be computed and derived from date of birth
F. method => requires calling an API, more complex operation

Correction
A (full_name): Property — computed dynamically from first_name and last_name with no arguments or side effects.
B (transfer): Method — mutates state across accounts, takes arguments (recipient and amount), and performs an action rather than reading a value.
C (selling_price): Property with setter — exposes a managed attribute while @selling_price.setter enforces the non-negative invariant on initialization and updates.
D (generate_pdf_receipt): Method — generates an external artifact/file (a side effect) and may accept formatting or output options.
E (age): Property — derived dynamically from date_of_birth and the current date without requiring arguments or mutating state.
F (get_transaction_history): Method — triggers network I/O to an external API, which can be slow or fail and shouldn't be disguised as simple attribute access.'''


'''Challenge 4: Build a Validated Account Model'''
class Account:
    VALID_ACCOUNT_TYPES = ("savings", "current", "business")

    def __init__(self, account_id, account_name, balance, account_type):
        if account_id is None or (isinstance(account_id, str) and not account_id.strip()):
            raise ValueError("Account ID is required.")
        self._account_id = account_id

        self.account_name = account_name
        self.balance = balance
        self.account_type = account_type

    @property
    def account_id(self):
        return self._account_id

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Account name must be a non-empty string.")
        self._account_name = value.strip()

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Balance must be a number.")
        if value < 0:
            raise ValueError("Account balance cannot be less than zero.")
        self._balance = value

    @property
    def account_type(self):
        return self._account_type

    @account_type.setter
    def account_type(self, value):
        if value not in self.VALID_ACCOUNT_TYPES:
            raise ValueError("Invalid account type.")
        self._account_type = value

    @property
    def is_funded(self):
        return self.balance > 0
