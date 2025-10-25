#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
import pytest
from unittest.mock import Mock, patch
from app.calculation import Calculation
from app.history import LoggingObserver, AutoSaveObserver
from app.calculator import Calculator
from app.calculator_config import CalculatorConfig

# Sample setup for mock calculation
calculation_mock = Mock(spec=Calculation)
calculation_mock.operation = "addition"
calculation_mock.operand1 = 5
calculation_mock.operand2 = 3
calculation_mock.result = 8

# Test cases for LoggingObserver

@patch('logging.info')
def test_logging_observer_logs_calculation(logging_info_mock):
    observer = LoggingObserver()
    observer.update(calculation_mock)
    logging_info_mock.assert_called_once_with("Calculation performed: addition (5, 3) = 8")

def test_logging_observer_no_calculation():
    observer = LoggingObserver()
    with pytest.raises(AttributeError):
        observer.update(None)  # Passing None should raise an exception as there's no calculation

# Test cases for AutoSaveObserver

def test_autosave_observer_triggers_save():
    calculator_mock = Mock(spec=Calculator)
    calculator_mock.config = Mock(spec=CalculatorConfig)
    calculator_mock.config.auto_save = True
    observer = AutoSaveObserver(calculator_mock)
    
    observer.update(calculation_mock)
    calculator_mock.save_history.assert_called_once()

def test_configure_logging_creates_file(tmp_path):
    # Ensure configure_logging creates the log file and writes initialization line
    from app.logger import configure_logging
    from app.calculator_config import CalculatorConfig
    cfg = CalculatorConfig(base_dir=tmp_path)
    # Use cfg values for log_file
    configure_logging(cfg)
    log_file = cfg.log_file
    assert log_file.exists()
    # Check file contains the initialization message
    content = log_file.read_text()
    assert 'Logging initialized at' in content


def test_configure_logging_with_default_config(monkeypatch, tmp_path):
    # Ensure calling configure_logging() with no args uses default CalculatorConfig
    # We set CALCULATOR_BASE_DIR so the default config writes into tmp_path
    monkeypatch.setenv('CALCULATOR_BASE_DIR', str(tmp_path))
    from app.logger import configure_logging
    from app.calculator_config import CalculatorConfig

    configure_logging()

    cfg = CalculatorConfig()
    log_file = cfg.log_file
    assert log_file.exists()
    assert 'Logging initialized at' in log_file.read_text()


@patch('logging.info')
def test_autosave_observer_logs_autosave(logging_info_mock):
    calculator_mock = Mock(spec=Calculator)
    calculator_mock.config = Mock(spec=CalculatorConfig)
    calculator_mock.config.auto_save = True
    observer = AutoSaveObserver(calculator_mock)
    
    observer.update(calculation_mock)
    logging_info_mock.assert_called_once_with("History auto-saved")

def test_autosave_observer_does_not_trigger_save_when_disabled():
    calculator_mock = Mock(spec=Calculator)
    calculator_mock.config = Mock(spec=CalculatorConfig)
    calculator_mock.config.auto_save = False
    observer = AutoSaveObserver(calculator_mock)
    
    observer.update(calculation_mock)
    calculator_mock.save_history.assert_not_called()

# Additional negative test cases for AutoSaveObserver

def test_autosave_observer_invalid_calculator():
    with pytest.raises(TypeError):
        AutoSaveObserver(None)  # Passing None should raise a TypeError

def test_autosave_observer_no_calculation():
    calculator_mock = Mock(spec=Calculator)
    calculator_mock.config = Mock(spec=CalculatorConfig)
    calculator_mock.config.auto_save = True
    observer = AutoSaveObserver(calculator_mock)
    
    with pytest.raises(AttributeError):
        observer.update(None)  # Passing None should raise an exception
