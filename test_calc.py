import sys
from pathlib import Path
import pytest
from unittest.mock import MagicMock, patch
import tkinter

# PATH SETUP
REPO_ROOT = Path(__file__).parent.parent.parent / "Calculator"
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent / "Calculator"
sys.path.insert(0, str(PROJECT_ROOT))

# NOW ADD PROJECT-SPECIFIC IMPORTS
from calculator import Calculator
import tkinter

class TestCalculator:
    def test_calculator_initialization(self):
        """Test successful Calculator construction."""
        calc = Calculator()
        assert isinstance(calc, Calculator)

    def test_add_to_expression_valid_input(self):
        """Test add_to_expression with valid input."""
        calc = Calculator()
        calc.add_to_expression("5")
        assert calc.current_expression == "5"

    def test_add_to_expression_operator(self):
        """Test add_to_expression with an operator."""
        calc = Calculator()
        calc.add_to_expression("+")
        assert calc.current_expression == "+"

    def test_append_operator_valid_input(self):
        """Test append_operator with valid input."""
        calc = Calculator()
        calc.current_expression = "10"
        calc.append_operator("+")
        assert calc.current_expression == "10+"

    def test_evaluate_valid_expression(self):
        """Test evaluate with a valid expression."""
        calc = Calculator()
        calc.current_expression = "2+3"
        with patch("builtins.eval") as mock_eval:
            mock_eval.return_value = 10
            calc.evaluate()
            assert calc.total_expression == "2+3"
            assert calc.current_expression == "10"

    def test_evaluate_division_by_zero(self):
        """Test evaluate with division by zero."""
        calc = Calculator()
        calc.current_expression = "1/0"
        with patch("builtins.eval") as mock_eval:
            mock_eval.side_effect = ZeroDivisionError
            calc.evaluate()
            assert "Error" in calc.current_expression

    def test_clear_method(self):
        """Test clear method."""
        calc = Calculator()
        calc.current_expression = "10"
        calc.total_expression = "2+3"
        calc.clear()
        assert calc.current_expression == ""
        assert calc.total_expression == ""

    def test_square_method(self):
        """Test square method."""
        calc = Calculator()
        calc.current_expression = "5"
        with patch("builtins.eval") as mock_eval:
            mock_eval.return_value = 25
            calc.square()
            assert calc.current_expression == "25"

    def test_sqrt_method(self):
        """Test sqrt method."""
        calc = Calculator()
        calc.current_expression = "9"
        with patch("builtins.eval") as mock_eval:
            mock_eval.return_value = 3.0
            calc.sqrt()
            assert calc.current_expression == "3.0"

    def test_update_label_method(self):
        """Test update_label method."""
        calc = Calculator()
        calc.label = tkinter.Label(text="Initial Text")
        calc.current_expression = "New Expression"
        calc.update_label()
        assert calc.label.cget("text") == "New Expression"

    def test_update_total_label_method(self):
        """Test update_total_label method."""
        calc = Calculator()
        calc.total_label = tkinter.Label(text="Initial Text")
        calc.total_expression = "2+3"
        calc.update_total_label()
        assert calc.total_label.cget("text") == "2+3"