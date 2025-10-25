#Author: Roopesh Kumar Reddy Kaipa
#Date: 10/24/2025
"""Centralized logging configuration for the calculator application."""
from pathlib import Path
import logging
from typing import Optional

from app.calculator_config import CalculatorConfig


def configure_logging(config: Optional[CalculatorConfig] = None) -> None:
    """
    Configure Python logging using settings from CalculatorConfig.

    Ensures the log directory exists and sets up file logging with INFO level.
    """
    if config is None:
        config = CalculatorConfig()

    log_dir = Path(config.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = Path(config.log_file)

    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        force=True
    )
    logging.info(f"Logging initialized at: {log_file}")
