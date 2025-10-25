#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
from decimal import Decimal
import importlib

from app.calculator import Calculator
from app.calculator_config import CalculatorConfig
from app.commands import Command, OperationCommand, CommandQueue
from app.operations import OperationFactory


def test_operation_command_executes_and_updates_history(tmp_path):
    # Use a temporary base_dir so Calculator doesn't pick up repo history files
    cfg = CalculatorConfig(base_dir=tmp_path)
    calc = Calculator(config=cfg)
    # start with empty history
    assert calc.history == []

    cmd = OperationCommand(calc, 'add', '2', '3')
    result = cmd.execute()
    assert Decimal(result) == Decimal('5')
    assert len(calc.history) == 1
    assert 'Addition' in calc.history[0].operation or 'add' in calc.history[0].operation.lower()


def test_command_queue_executes_all(tmp_path):
    cfg = CalculatorConfig(base_dir=tmp_path)
    calc = Calculator(config=cfg)
    q = CommandQueue()
    q.enqueue(OperationCommand(calc, 'add', '1', '1'))
    q.enqueue(OperationCommand(calc, 'multiply', '3', '4'))
    results = q.execute_all()
    assert len(results) == 2
    assert Decimal(results[0]) == Decimal('2')
    assert Decimal(results[1]) == Decimal('12')
    assert len(calc.history) >= 2


def test_operation_factory_help_metadata():
    meta = OperationFactory.get_operations_help()
    assert isinstance(meta, dict)
    assert 'add' in meta or 'addition' in meta
    some = next(iter(meta.values()))
    assert 'aliases' in some and 'help' in some


def test_list_registered_operations_and_base_execute_coverage():
    names = OperationFactory.list_registered_operations()
    assert isinstance(names, list)
    assert len(names) > 0

    class Dummy(Command):
        def execute(self):
            super().execute()
            return 'ok'

    d = Dummy()
    assert d.execute() == 'ok'
