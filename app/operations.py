########################
# Operation Classes    #
########################
#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Dict, List, Optional
from app.exceptions import ValidationError


# Decorator-based registration helpers
_pending_registrations: List[tuple] = []


def register_operation(name: Optional[str] = None, aliases: Optional[List[str]] = None, help_text: Optional[str] = None):
    """
    Class decorator to register an Operation with the OperationFactory and
    store optional aliases and help text for dynamic help generation.

    Usage:
        @register_operation('add', aliases=['+'], help_text='Add two numbers')
        class Addition(Operation):
            ...
    """
    aliases = aliases or []

    def decorator(cls):
        # Determine primary name (use class name lowercased if no name provided)
        primary = (name or cls.__name__).lower()
        # Attach help_text and alias metadata to the class for discovery
        setattr(cls, '__help_text__', help_text or (cls.__doc__ or '').strip())
        setattr(cls, '__primary_name__', primary)
        setattr(cls, '__aliases__', [a.lower() for a in aliases])
        # Defer actual registration until OperationFactory is defined
        _pending_registrations.append((primary, [a.lower() for a in aliases], cls))
        return cls

    return decorator




class Operation(ABC):
    """
    Abstract base class for calculator operations.

    Defines the interface for all arithmetic operations. Each operation must
    implement the execute method and can optionally override operand validation.
    """

    @abstractmethod
    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Execute the operation.

        Performs the arithmetic operation on the provided operands.

        Args:
            a (Decimal): First operand.
            b (Decimal): Second operand.

        Returns:
            Decimal: Result of the operation.

        Raises:
            OperationError: If the operation fails.
        """
        pass  # pragma: no cover

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        """
        Validate operands before execution.

        Can be overridden by subclasses to enforce specific validation rules
        for different operations.

        Args:
            a (Decimal): First operand.
            b (Decimal): Second operand.

        Raises:
            ValidationError: If operands are invalid.
        """
        pass

    def __str__(self) -> str:
        """
        Return operation name for display.

        Provides a string representation of the operation, typically the class name.

        Returns:
            str: Name of the operation.
        """
        return self.__class__.__name__


@register_operation('add', aliases=['+'], help_text='Add two numbers')
class Addition(Operation):
    """
    Addition operation implementation.

    Performs the addition of two numbers.
    """

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Add two numbers.

        Args:
            a (Decimal): First operand.
            b (Decimal): Second operand.

        Returns:
            Decimal: Sum of the two operands.
        """
        self.validate_operands(a, b)
        return a + b




@register_operation('subtract', aliases=['-'], help_text='Subtract second number from first')
class Subtraction(Operation):
    """
    Subtraction operation implementation.

    Performs the subtraction of one number from another.
    """

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Subtract one number from another.

        Args:
            a (Decimal): First operand.
            b (Decimal): Second operand.

        Returns:
            Decimal: Difference between the two operands.
        """
        self.validate_operands(a, b)
        return a - b


@register_operation('multiply', aliases=['*', 'x'], help_text='Multiply two numbers')
class Multiplication(Operation):
    """
    Multiplication operation implementation.

    Performs the multiplication of two numbers.
    """

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Multiply two numbers.

        Args:
            a (Decimal): First operand.
            b (Decimal): Second operand.

        Returns:
            Decimal: Product of the two operands.
        """
        self.validate_operands(a, b)
        return a * b


@register_operation('divide', aliases=['/', 'div'], help_text='Divide first number by second (division by zero is disallowed)')
class Division(Operation):
    """
    Division operation implementation.

    Performs the division of one number by another.
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        """
        Validate operands, checking for division by zero.

        Overrides the base class method to ensure that the divisor is not zero.

        Args:
            a (Decimal): Dividend.
            b (Decimal): Divisor.

        Raises:
            ValidationError: If the divisor is zero.
        """
        super().validate_operands(a, b)
        if b == 0:
            raise ValidationError("Division by zero is not allowed")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Divide one number by another.

        Args:
            a (Decimal): Dividend.
            b (Decimal): Divisor.

        Returns:
            Decimal: Quotient of the division.
        """
        self.validate_operands(a, b)
        return a / b


@register_operation('power', aliases=['pow', '^'], help_text='Raise first number to the power of second')
class Power(Operation):
    """
    Power (exponentiation) operation implementation.

    Raises one number to the power of another.
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        """
        Validate operands for power operation.

        Overrides the base class method to ensure that the exponent is not negative.

        Args:
            a (Decimal): Base number.
            b (Decimal): Exponent.

        Raises:
            ValidationError: If the exponent is negative.
        """
        super().validate_operands(a, b)
        if b < 0:
            raise ValidationError("Negative exponents not supported")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Calculate one number raised to the power of another.

        Args:
            a (Decimal): Base number.
            b (Decimal): Exponent.

        Returns:
            Decimal: Result of the exponentiation.
        """
        self.validate_operands(a, b)
        # Use Decimal exponentiation to avoid float conversion and preserve
        # Decimal precision/semantics where possible.
        return a ** b


@register_operation('root', aliases=['rt'], help_text='Calculate the nth root (second operand is degree)')
class Root(Operation):
    """
    Root operation implementation.

    Calculates the nth root of a number.
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        """
        Validate operands for root operation.

        Overrides the base class method to ensure that the number is non-negative
        and the root degree is not zero.

        Args:
            a (Decimal): Number from which the root is taken.
            b (Decimal): Degree of the root.

        Raises:
            ValidationError: If the number is negative or the root degree is zero.
        """
        super().validate_operands(a, b)
        if a < 0:
            raise ValidationError("Cannot calculate root of negative number")
        if b == 0:
            raise ValidationError("Zero root is undefined")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        """
        Calculate the nth root of a number.

        Args:
            a (Decimal): Number from which the root is taken.
            b (Decimal): Degree of the root.

        Returns:
            Decimal: Result of the root calculation.
        """
        self.validate_operands(a, b)
        # Compute nth root as a ** (1 / b) using Decimal arithmetic to avoid
        # unnecessary float conversions.
        return a ** (Decimal('1') / b)


class OperationFactory:
    """
    Factory class for creating operation instances.

    Implements the Factory pattern by providing a method to instantiate
    different operation classes based on a given operation type. This promotes
    scalability and decouples the creation logic from the Calculator class.
    """

    # Dictionary mapping operation identifiers to their corresponding classes
    _operations: Dict[str, type] = {
        'add': Addition,
        'subtract': Subtraction,
        'multiply': Multiplication,
        'divide': Division,
        'power': Power,
        'root': Root
    }

    @classmethod
    def list_registered_operations(cls) -> List[str]:
        """Return a deduplicated list of primary operation names."""
        # Deduplicate by primary class attribute if present
        seen = set()
        result = []
        for name, klass in cls._operations.items():
            primary = getattr(klass, '__primary_name__', klass.__name__.lower())
            if primary in seen:
                continue
            seen.add(primary)
            result.append(primary)
        return sorted(result)

    @classmethod
    def get_operations_help(cls) -> Dict[str, Dict[str, str]]:
        """Return a mapping of primary operation name to metadata (aliases, help)."""
        metadata = {}
        # Walk through registered operations and pick unique classes
        seen = set()
        for name, klass in cls._operations.items():
            primary = getattr(klass, '__primary_name__', klass.__name__.lower())
            if primary in seen:
                continue
            seen.add(primary)
            aliases = getattr(klass, '__aliases__', [])
            help_text = getattr(klass, '__help_text__', (klass.__doc__ or '').strip())
            metadata[primary] = {
                'aliases': aliases,
                'help': help_text
            }
        return metadata


    @classmethod
    def register_operation(cls, name: str, operation_class: type) -> None:
        """
        Register a new operation type.

        Allows dynamic addition of new operations to the factory.

        Args:
            name (str): Operation identifier (e.g., 'modulus').
            operation_class (type): The class implementing the new operation.

        Raises:
            TypeError: If the operation_class does not inherit from Operation.
        """
        if not issubclass(operation_class, Operation):
            raise TypeError("Operation class must inherit from Operation")
        cls._operations[name.lower()] = operation_class

    @classmethod
    def create_operation(cls, operation_type: str) -> Operation:
        """
        Create an operation instance based on the operation type.

        This method retrieves the appropriate operation class from the
        _operations dictionary and instantiates it.

        Args:
            operation_type (str): The type of operation to create (e.g., 'add').

        Returns:
            Operation: An instance of the specified operation class.

        Raises:
            ValueError: If the operation type is unknown.
        """
        operation_class = cls._operations.get(operation_type.lower())
        if not operation_class:
            raise ValueError(f"Unknown operation: {operation_type}")
        return operation_class()


# Pending registrations will be processed after all operation classes are
# defined (at the end of this module) to ensure classes declared below are
# included. This avoids registering too early.


@register_operation('modulus', aliases=['mod', '%'], help_text='Remainder after dividing first number by second')
class Modulus(Operation):
    """
    Modulus operation implementation.

    Computes the remainder of division (a % b).
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        super().validate_operands(a, b)
        if b == 0:
            raise ValidationError("Division by zero is not allowed")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        self.validate_operands(a, b)
        return a % b


@register_operation('int_divide', aliases=['intdiv', '//'], help_text='Integer (floor) division of first number by second')
class IntegerDivision(Operation):
    """
    Integer Division operation implementation.

    Performs integer division and returns the integer quotient (floor division behavior similar to //).
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        super().validate_operands(a, b)
        if b == 0:
            raise ValidationError("Division by zero is not allowed")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        self.validate_operands(a, b)
        # Use floor division directly with Decimal semantics and return the
        # Decimal result (already integral after floor division).
        return a // b


@register_operation('percent', aliases=['percentage'], help_text='Compute (a / b) * 100')
class Percentage(Operation):
    """
    Percentage calculation implementation.

    Computes (a / b) * 100. Raises on division by zero.
    """

    def validate_operands(self, a: Decimal, b: Decimal) -> None:
        super().validate_operands(a, b)
        if b == 0:
            raise ValidationError("Division by zero is not allowed")

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        self.validate_operands(a, b)
        return (a / b) * Decimal('100')


@register_operation('abs_diff', aliases=['absdiff', 'abs'], help_text='Absolute difference between two numbers')
class AbsoluteDifference(Operation):
    """
    Absolute difference implementation.

    Returns abs(a - b).
    """

    def execute(self, a: Decimal, b: Decimal) -> Decimal:
        self.validate_operands(a, b)
        return abs(a - b)

for primary, aliases, klass in _pending_registrations:
    OperationFactory.register_operation(primary, klass)
    for a in aliases:
        OperationFactory.register_operation(a.lower(), klass)


