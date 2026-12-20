PART 1 — COMPREHENSION AND EXECUTION TRACING

Challenge 1: Understand the execution flow
Q1. __init__(), __eq__() and __repr__()
Q2. __post_init__() executes after the generated __init__()
Q3. They are redundant or no-ops. The generated __init__() already assigns the field values to their respective object attributes. __post_init__() should handle validations or normalization, not try to initialized the field values to attributes. So basically, this code does nothing relevant.
Q4. 4500
Q5. 7500
Q6. No, it is a derived/computed prperty since its returned value can be derived from the objects state.
Q7. No, since it's returned value can be derived from object state (`price` and `quantity`), it should be a property. Making it a dataclass field would require tracking two states and would introduce stale values and unecessary complexity.



Challenge 2: Property Dispatch and Initialization

Q1.

Yes, the implementation is valid Python. However, it is unconventional because it combines dataclass field declarations with a property using the same name.

Q2.

Python processes balance: float as a dataclass field declaration. The subsequent @property definition replaces the class attribute balance with a property descriptor.

The dataclass still discovers the annotated field, while the property controls attribute access and assignment.

Q3.

Yes. The generated initializer effectively performs:

python

self.balance = balance

This assignment invokes the property's setter rather than directly assigning an instance attribute.

Q4.

Account(500) instantiates successfully.

- The generated initializer assigns 500 to self.balance.
- The property setter is triggered.
- The validation 500 < 0 evaluates to False.
- The value is stored in self._balance.

Q5.

Account(-500) raises:

python

ValueError: Negative balance

The setter is triggered during initialization, detects that the value is negative and raises the exception.

Q6.

The property setter enforces the non-negative balance invariant during initialization and subsequent assignments.

It ensures that invalid values cannot be assigned through the balance property.

Q7.

This pattern is more complicated because of the interaction between dataclass field processing and property descriptors.

- The property replaces the original class attribute with the same name.
- Dataclasses still discover the annotated field.
- The generated initializer interacts with the property setter.
- Property objects can introduce unexpected behaviour during default-value handling.
- Additional care is needed when combining properties with frozen dataclasses.

A conventional dataclass is simpler, but validation requires additional implementation, such as __post_init__ or custom assignment logic.

Additional observation:

The following __post_init__ implementation is redundant:

python

def __post_init__(self):
    self.balance = self.balance

The generated initializer has already assigned balance through the property setter. Reassigning it in __post_init__ simply triggers the setter a second time.



PART 2 — DEBUGGING AND CODE REVIEW
Challenge 3: Find All the Bugs — Corrected Answers

1. Implementation problems

- Shared mutable default for bonuses.
- Infinite recursion in the name getter.
- Salary can be changed to an invalid negative value after initialization.
- Missing input validation in the name setter.
- The original name setter can raise an unintended AttributeError when given a non-string value.

2. Why each problem occurs

- bonuses = []: Mutable defaults are shared in ordinary Python class definitions. Modern dataclasses reject this unhashable default during class creation. Use field(default_factory=list).
- return self.name.strip(): The getter calls itself repeatedly, eventually causing RecursionError.
- Missing salary validation: Nothing prevents negative salary assignments after initialization.
- Missing name validation: Empty strings, whitespace-only strings and non-string inputs are not handled properly.

3. Runtime errors, design weaknesses and dataclass-specific issues

- Runtime errors: Errors occurring during execution, such as RecursionError, AttributeError and TypeError.
- Design weaknesses: Problems affecting maintainability, consistency, validation and overall code quality.
- Dataclass-specific issues: Problems arising from dataclass behaviour, including generated initializers, field discovery and mutable defaults.

A dataclass-specific issue can also produce a class-definition or runtime error.

4. Corrected implementation

python

from dataclasses import dataclass, field
import math


@dataclass
class Employee:
    name: str
    salary: float
    department: str = "General"
    bonuses: list = field(default_factory=list)

    def __setattr__(self, key, value):
        if key == "name":
            if not isinstance(value, str) or not value.strip():
                raise ValueError("Name must be a non-empty string.")
            value = value.strip()

        elif key == "salary":
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or value < 0
            ):
                raise ValueError(
                    "Salary must be a finite non-negative number."
                )

        object.__setattr__(self, key, value)

    @property
    def annual_salary(self):
        return self.salary * 12

    @property
    def total_compensation(self):
        return self.annual_salary + sum(self.bonuses)

5. Preventing shared bonuses lists

Using:

python

bonuses: list = field(default_factory=list)

ensures every employee receives an independent list.

For example:

python

employee1 = Employee("John", 5000)
employee2 = Employee("Mary", 6000)

employee1.bonuses.append(1000)

print(employee1.bonuses)  # [1000]
print(employee2.bonuses)  # []

6. Preventing invalid salary assignments

The custom __setattr__ validates salary both during initialization and whenever it is subsequently reassigned.

python

employee = Employee("John", 5000)

employee.salary = -1000
# ValueError

Using object.__setattr__ performs the actual assignment without recursively invoking the custom assignment handler.

7. Should total_compensation be a property or method?

A property is appropriate because total_compensation represents a derived attribute calculated from existing employee data.

python

employee.total_compensation

A method would be more appropriate if calculating compensation involved complex operations, external data retrieval or significant computation.

Key lessons:

1. Use default_factory for mutable dataclass defaults.
2. Understand how properties interact with dataclass field discovery.
3. __post_init__ validates initialization, not subsequent assignments.
4. Use controlled assignment when an attribute must maintain an invariant throughout an object's lifetime.

Challenge 4: Frozen Dataclass Investigation — Corrected Answers

1. Mental execution

Statement 1:

python

user = User("john")

SucceedsThe object is instantiated successfully. The username is initialized to "john".

Statement 2:

python

user.username = "jane"

FailsRaises FrozenInstanceError.

A frozen dataclass prevents reassignment of instance attributes after initialization.

Statement 3:

python

user.roles.append("admin")

SucceedsAlthough the dataclass is frozen, the roles attribute references a mutable list.

frozen=True prevents attribute reassignment, not mutation of objects referenced by attributes.

Statement 4:

python

user.roles = ["editor"]

FailsRaises FrozenInstanceError.

Reassigning an attribute is prohibited by the frozen dataclass restriction.

2. Corrected implementation

python

from dataclasses import dataclass, field


@dataclass(frozen=True)
class User:
    username: str
    roles: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self):
        if not isinstance(self.username, str) or not self.username.strip():
            raise ValueError("Username must be a non-empty string.")

        object.__setattr__(
            self, "username", self.username.strip()
        )

        if not isinstance(self.roles, tuple):
            raise ValueError("Roles must be a tuple.")

        normalized_roles = []

        for role in self.roles:
            if not isinstance(role, str) or not role.strip():
                raise ValueError("Role must be a non-empty string.")

            normalized_roles.append(role.strip().lower())

        object.__setattr__(
            self, "roles", tuple(normalized_roles)
        )

3. Why this implementation works

- frozen=True: Prevents reassignment of instance attributes after initialization.
- tuple: Prevents modification of the roles collection through list operations or item assignment.
- default_factory=tuple: Provides an independent default immutable collection for every instance.
- __post_init__: Performs validation and normalization after initialization.
- object.__setattr__: Allows controlled assignment during initialization despite the frozen restriction.

4. Expected behaviour

python

user = User("jane", ("admin", "user"))

user.username = "john"       # FrozenInstanceError
user.roles = ("editor",)     # FrozenInstanceError
user.roles.append("admin")   # AttributeError
user.roles[0] = "editor"     # TypeError

5. Choice of data structure

A tuple is appropriate because the roles collection must not be modified after initialization.

Unlike lists, tuples do not support adding, removing or replacing elements.

One important distinction: tuples can contain mutable objects, but here the elements are strings, which are themselves immutable.

Key lessons

1. frozen=True prevents attribute reassignment.
2. Immutable data structures prevent modification of attribute contents.
3. default_factory provides independent default collections.
4. object.__setattr__ permits controlled initialization of frozen attributes.
5. Always ensure your declared data structure matches the object you actually assign to it.


PART 3 — DESIGN AND ARCHITECTURE

Challenge 5: Dataclass or Regular Class — Corrected Answers

1. Transaction record that should never change after creation

Approach: Frozen dataclass.

A frozen dataclass is appropriate because transaction records should remain unchanged after creation. It also reduces boilerplate code while providing attribute reassignment protection.

Alternative rejected: Mutable dataclass or regular class, because they allow attributes to be reassigned after initialization.

2. Shopping cart whose items change frequently

Approach: Mutable dataclass.

A shopping cart requires frequent state changes, such as adding, removing and updating items. A mutable dataclass reduces boilerplate while allowing these operations.

Properties can expose calculated attributes such as total cost and item count.

Alternative rejected: Frozen dataclass, because it prevents ordinary state modifications.

3. Product whose price requires validation whenever modified

Approach: Dataclass with properties and setters.

A property setter can enforce price validation during initialization and subsequent assignments.

Alternative rejected: Dataclass with only __post_init__(), because it validates values during initialization but does not automatically protect subsequent assignments.

4. Service responsible for sending emails

Approach: Regular class.

An email service primarily performs operations rather than representing structured data. A regular class is suitable for implementing its behaviour, dependencies and methods.

Alternative rejected: Dataclass, because automatic field-based initialization and representation are not particularly useful for an object whose primary responsibility is performing actions.

5. Customer record containing mostly structured information

Approach: Mutable dataclass with __post_init__() where validation is required.

A customer record primarily represents structured information. A mutable dataclass provides convenient initialization and representation while allowing customer information to be updated.

Alternative rejected: Regular class, because it introduces unnecessary boilerplate for a primarily data-oriented object.

A frozen dataclass would also be appropriate if the customer record must remain immutable.

6. Calculated account balance derived from transaction records

Approach: Dataclass with a calculated property.

The balance can be derived from the underlying transaction records without maintaining a separate balance value.

python

@property
def balance(self):
    return sum(transaction.amount for transaction in self.transactions)

Alternative rejected: Storing the balance independently, because it could become inconsistent with the underlying transaction records.

7. API response object containing structured data

Approach: Dataclass with __post_init__() where validation or normalization is necessary.

A dataclass is suitable because API responses primarily contain structured information. __post_init__() can validate and normalize incoming values.

A frozen dataclass can be used when the response should remain immutable.

Alternative rejected: Regular class, because it introduces unnecessary implementation overhead for straightforward structured data.

Tips and key architectural lessons

1. Dataclasses aren't exclusively for immutable data. Mutable dataclasses are perfectly legitimate and often preferable.
2. Properties aren't exclusive to dataclasses. Regular classes support properties, getters and setters too.
3. __post_init__() validates initialization. It does not automatically validate subsequent attribute assignments.
4. Frozen dataclasses provide shallow immutability. Mutable objects stored inside them can still be modified.
5. Don't overengineer data models. Not every field needs a property, and not every dataclass needs __post_init__().
6. Separate data from behaviour. Dataclasses are particularly useful for structured data, while regular classes are often preferable for objects whose primary responsibility is performing operations.

Golden rule: Choose the simplest implementation that satisfies the requirements.