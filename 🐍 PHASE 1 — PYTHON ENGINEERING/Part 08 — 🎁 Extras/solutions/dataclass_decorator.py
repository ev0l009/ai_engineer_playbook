# 🧠 9. Comprehension test solutions

❓ Question 1
What is the primary purpose of @property?
B. To make a method accessible using attribute syntax.

❓ Question 2
What happens when we access a property?
python
class Example:
    @property
    def value(self):
        return 100

obj = Example()
print(obj.value)
C. Python executes the getter and returns 100.

❓ Question 3
What is the purpose of @price.setter?
B. To control assignments to the property.

❓ Question 4
Why is `_price` commonly used instead of `price` inside a property’s getter and setter?
Mainly to prevent an infinite recursion error. Usually, `obj.price` should be the property while the backing attribute `obj._price` holds the value. So calling `obj.price` again in the `price.setter` or `price.getter` will cause a `RecursionError`. Also, it's standard convention for `obj._attribute` to hold values with properties being assessed through `obj.attribute`.

❓ Question 5
Consider:
python
class Employee:
    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary * 12
What will this print?
python
employee = Employee(5000)
print(employee.salary)

60000

❓ Question 6
Is a property necessarily read-only?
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


❓ Question 7
When would you choose a regular method over a property?
A regular method is preferable to a property when;
- many arguments are involved
- artifacts are produced
- calls are made to APIs
- multi-step processing is involved

For example;
- annual salary derived from salary attribute ---> property
- product availability in stock by checking if quantity is greater than 0 ----> property

- sending/reading emails ---> regular method
- reading pdfs ---> regular method
- validating transaction history ---> regular method