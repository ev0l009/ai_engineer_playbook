"""❓ Question 1
What is the primary purpose of @property?
B. To make a method accessible using attribute syntax."""

"""❓ Question 2
What happens when we access a property?

class Example:
    @property
    def value(self):
        return 100
obj = Example()
print(obj.value)
C. Python executes the getter and returns 100."""

"""❓ Question 3
What is the purpose of @price.setter?

B. To control assignments to the property."""

"""❓ Question 4
Why is _price commonly used instead of price inside a property's getter and setter? Explain the reasoning rather than simply stating that it is a private attribute.

The _price naming is a convention that tells developers that the price attribute is internally accessed and should not be exposed. Since property getter usually uses 'price', calling self.price would trigger the getter and cause an infinite loop. The same goes for the setter. Hence, during initialization, a price attempts to get assigned to the price getter, this then triggers the price.setter which assigns the value to _price if validation or normalization checks and then gets returned by the price.getter."""

'''❓ Question 5
Consider:
class Employee:
    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary * 12
What will this print?

employee = Employee(5000)

print(employee.salary)

60000'''


'''❓ Question 6
Is a property necessarily read-only? Explain your answer.

No. Property controls assignments to but does not guarantee immutability. Basically, you can read (getter) and assign to based on set rules (setter), but the property itself can change.
'''

'''❓ Question 7
When would you choose a regular method over a property? Give two examples.

I would prefer a regular method over a property when I have to perform more complex logic aside just wanting to access the method as I would an attribute. For example;
=> ID generation ----> method
=> Ledger calculated balance ----> method

=> Normalize, validate and return fullname ---> @property
=> Calculate total total cost of an item ---> @property
'''


'''Debugging labs
🔬 Lab 1: Infinite recursion
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    @property
    def balance(self):
        return self.balance
Tasks:
🔍 Identify the problem.
🧠 Explain why it happens.
🛠️ Provide a corrected implementation.

Problem => Infinite recursion
Why => During initalization, self.balance triggers balance.getter which returns again self.balance thus triggering a RecursionError.
Fix => Store 'balance' in a backing variable 'self._balance' and return the backing attribute from the property.

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance
The backing attribute no longer collides with the balance getter attribute.




🔬 Lab 2: Broken setter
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

Tasks:
What happens when we execute product.price = 100?
An infinite recursion.
Why does it happen?
Executing product.price = 100 calls the getter which triggers the setter. While 100 checks fine, self.price = value once again calls the getter and this becomes an infinite recursion.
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
    during intialization, the getter is called, it then triggers the setter which runs check and assings the value to a backing attribute which the getter returns




🔬 Lab 3: Missing validation
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        self._balance = value
Tasks:

What is missing?
Checks for balance validity
What happens if someone assigns -500?
It gets assigned successfully though its invalid
Implement a suitable validation rule.
if balance < 0:
    raise ValueError("Balance cannot be negative")
'''




'''Independent exercises
These exercises require you to write your own implementations.
🟢 Exercise 1: Rectangle
Create a Rectangle class with:
width
height
A read-only area property.
A read-only perimeter property.
Expected usage:
rectangle = Rectangle(10, 5)
print(rectangle.area)       # 50
print(rectangle.perimeter)  # 30
⭐ Bonus: Prevent negative or zero dimensions.'''
class Rectangle:
    def __init__(self, width, height) -> None:
        self.area = width*height
        self.perimeter = 2*(width+height)

    @property
    def area(self):
        return self._area
    
    @area.setter
    def area(self, value):
        if value <= 0:
            raise ValueError("Width and height must be greater than zero.")
        self._area = value



'''🟡 Exercise 2: Bank account
Create a BankAccount class with:

An initial balance.
A balance property.
A setter that prevents negative balances.
An is_overdrawn property that returns whether the balance is negative.
💡 Consider whether your requirements make the is_overdrawn property useful alongside your validation rules.'''
class BankAccount:
    def __init__(self, ini_bal) -> None:
        self.is_overdrawn = ini_bal

    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, value):
        self._balance = value

    @property
    def is_overdrawn(self):
        return self._is_overdrawn
    
    @is_overdrawn.setter
    def is_overdrawn(self, value):
        if value < 0:
            self._balance = 0
            self._is_overdrawn = True

        self._balance = value
        self._is_overdrawn = False



'''🟠 Exercise 3: Employee
Create an Employee class with:
A first_name attribute.
A last_name attribute.
A read-only full_name property.
A monthly_salary attribute.
An annual_salary property.
Expected usage:
employee = Employee("John", "Doe", 5000)

print(employee.full_name)     # John Doe
print(employee.annual_salary) # 60000
'''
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
    



'''🔴 Exercise 4: Account validation
Create an Account class with:
account_number
account_name
balance
Requirements:
Account numbers must contain exactly 10 digits.
Account names cannot be empty.
Balances cannot be negative.
Account number should be read-only after initialization.
Account name and balance should support controlled modification.
🏆 This exercise brings together most of the concepts covered in this lesson.'''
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
