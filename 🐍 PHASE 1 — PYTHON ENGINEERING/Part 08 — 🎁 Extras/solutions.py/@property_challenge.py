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
