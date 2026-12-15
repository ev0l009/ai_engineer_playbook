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