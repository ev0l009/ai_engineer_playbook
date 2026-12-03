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


'''Challenge 5
Strengths => items is not exposed
          => it's value is internally assigned

2. Weaknesses => No checks on items added to cart

3. Yes. Though it's value is internally assigned and can change internally, without a setter, it cannot be assinged to directly

4. total and item_count should be properties because their values are derived/computed from items

5. No. Adding a setter for total would complicate the logic as it would require updating the backing attribute _total

6. Add check for validity of item added to the cart

Correction
Two design strengths:

total and item_count are read-only properties derived on demand from self._items, avoiding stale cached state and preventing direct overwrites.

add_item provides a clear entry point for adding items to the cart rather than forcing callers to manipulate internal attributes directly.

Two potential design weaknesses:

add_item performs no validation on item (for example, checking that it is a mapping with a non-negative numeric "price"), which can cause KeyError, TypeError, or negative totals.

Returning self._items directly exposes the mutable underlying list, allowing callers to modify cart contents in place (cart.items.append(...) or cart.items.clear()) and bypass any checks in add_item.

Is items genuinely read-only? Only at the attribute-reassignment level (cart.items = ... raises AttributeError because there is no setter). The contents of the returned list are still mutable unless you return a copy such as list(self._items).

Properties vs. methods for total and item_count: Keep both as @property—each takes no arguments, has no side effects, and computes a lightweight summary value from current cart state.

Setter for total? No—total is derived from the items in the cart, so a setter would introduce conflicting/duplicated state and awkward rules about how setting a total alters individual items.

Simple improvements: Validate item in add_item (ensure item is a dict/mapping with a numeric "price" that is not negative) and return list(self._items) from items.'''
