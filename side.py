PART 5 — ADVANCED REASONING
Challenge 8: The Initialization Trap
1. What happens when Product(100) is instantiated?

Python's dataclass machinery generates an __init__() method that assigns the supplied value to self.price.

Since price is a property with a setter, this assignment invokes the setter, which stores the value in the backing attribute _price.

After initialization, __post_init__() executes and validates the stored price.

2. Is the setter being used?

Yes. The generated dataclass __init__() assigns through self.price, triggering the property setter.

3. Can a negative price be assigned after initialization?

Yes. The original setter performs no validation, so subsequent assignments can introduce negative values.

4. Does the implementation enforce the intended invariant?

No. Although __post_init__() validates the initial value, it does not protect subsequent assignments.

To enforce the invariant consistently, validation should be implemented in the property setter.

5. Corrected Implementation
python
from dataclasses import dataclass
import math


@dataclass
class Product:
    _price: float | int

    def __post_init__(self) -> None:
        self.price = self._price

    @property
    def price(self) -> int | float:
        return self._price

    @price.setter
    def price(self, value: float | int) -> None:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError("Price must be a finite positive number.")

        self._price = value

Key Design Principle

When a dataclass uses a property setter for validation, ensure that initialization and subsequent assignments both pass through the same validation mechanism.

__post_init__() provides an opportunity to route the initial backing-field value through the property setter, ensuring the invariant is consistently enforced.



PART 6 — FINAL DESIGN EXERCISE
Challenge 9: Build a small inventory system