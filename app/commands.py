#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, List, Optional

from app.calculator import Calculator
from app.operations import OperationFactory


class Command(ABC):
    """Abstract Command interface for calculator commands."""

    @abstractmethod
    def execute(self) -> Any:
        pass


class OperationCommand(Command):
    """Command encapsulating an operation request (operation + operands)."""

    def __init__(self, calculator: Calculator, operation: str, a: Any, b: Any):
        self.calculator = calculator
        self.operation = operation
        self.a = a
        self.b = b

    def execute(self):
        op = OperationFactory.create_operation(self.operation)
        self.calculator.set_operation(op)
        return self.calculator.perform_operation(self.a, self.b)


class CommandQueue:
    """Simple FIFO queue to collect and execute commands."""

    def __init__(self):
        self._queue: List[Command] = []

    def enqueue(self, cmd: Command) -> None:
        self._queue.append(cmd)

    def execute_all(self) -> List[Any]:
        results = []
        while self._queue:
            cmd = self._queue.pop(0)
            results.append(cmd.execute())
        return results
