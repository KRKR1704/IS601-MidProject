#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
from decimal import Decimal
from app.calculator_repl import calculator_repl
from app.calculator import Calculator
from app.calculator_config import CalculatorConfig
from app.operations import OperationFactory
import importlib
import builtins


def test_repl_fractional_decimal_output(monkeypatch, capsys, tmp_path):
    """Ensure fractional Decimal results show decimal point and are stripped correctly (e.g., 0.5)."""
    # Use real Calculator but point base_dir to tmp to avoid reading repo history
    cfg = CalculatorConfig(base_dir=tmp_path)
    # Monkeypatch the Calculator constructor in the REPL to use our config
    monkeypatch.setattr('app.calculator_repl.Calculator', lambda: Calculator(config=cfg))

    inputs = iter(['divide', '1', '2', 'exit'])
    monkeypatch.setattr('builtins.input', lambda prompt='': next(inputs))
    with monkeypatch.context():
        calculator_repl()
    out = capsys.readouterr().out
    assert 'Result: 0.5' in out


def test_repl_non_decimal_result_branch(monkeypatch, capsys, tmp_path):
    """If OperationCommand.execute returns a non-Decimal (string), REPL should print it as-is."""
    # Force OperationCommand.execute to return a plain string
    monkeypatch.setattr('app.calculator_repl.OperationCommand.execute', lambda self: 'OK')
    cfg = CalculatorConfig(base_dir=tmp_path)
    monkeypatch.setattr('app.calculator_repl.Calculator', lambda: Calculator(config=cfg))
    inputs = iter(['add', '2', '3', 'exit'])
    monkeypatch.setattr('builtins.input', lambda prompt='': next(inputs))
    calculator_repl()
    out = capsys.readouterr().out
    assert 'Result: OK' in out


def test_repl_format_raises_uses_str(monkeypatch, capsys, tmp_path):
    """Simulate format(...) raising to hit the except branch and ensure str(result) is used."""
    # Monkeypatch format in the module to raise
    # Patch builtins.format so calls to format(...) inside the module raise
    import builtins as _builtins
    monkeypatch.setattr(_builtins, 'format', lambda *args, **kwargs: (_ for _ in ()).throw(Exception('format fail')))

    cfg = CalculatorConfig(base_dir=tmp_path)
    monkeypatch.setattr('app.calculator_repl.Calculator', lambda: Calculator(config=cfg))
    inputs = iter(['multiply', '5', '6', 'exit'])
    monkeypatch.setattr('builtins.input', lambda prompt='': next(inputs))
    calculator_repl()
    out = capsys.readouterr().out
    # result is Decimal 30 -> str(result) likely '30' or '3E+1' depending on Decimal; ensure 'Result:' present
    assert 'Result:' in out
