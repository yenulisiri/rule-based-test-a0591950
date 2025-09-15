import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys

from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        self.assertEqual(self.calculator.add(5.0, 3.0), 8.0)
        self.assertEqual(self.calculator.result, 8.0)

    def test_subtract(self):
        self.assertEqual(self.calculator.subtract(5.0, 3.0), 2.0)
        self.assertEqual(self.calculator.result, 2.0)

    def test_multiply(self):
        self.assertEqual(self.calculator.multiply(5.0, 3.0), 15.0)
        self.assertEqual(self.calculator.result, 15.0)

    def test_divide(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_add_precision(self):
        result = self.calculator.add(1.000000001, 2.000000002)
        self.assertTrue(abs(result - 3.000000003) < 1e-9)

    def test_multiply_precision(self):
        result = self.calculator.multiply(1.123456789, 2.234567890)
        self.assertTrue(abs(result - 2.50976604677407021) < 1e-9)
        
    def test_initial_result(self):
        calculator = Calculator(10.0)
        self.assertEqual(calculator.getResult(), 10.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held_output = None

    def tearDown(self):
        if self.held_output:
            sys.stdout = self.held_output

    def test_start_and_exit(self):
        with patch('builtins.input', side_effect=['6']), \
             patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("Goodbye!", stdout_mock.getvalue())

    def test_start_clear(self):
         with patch('builtins.input', side_effect=['5', '6']), \
              patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("Calculator cleared. Current result: 0.0", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), 0.0)

    def test_start_add(self):
         with patch('builtins.input', side_effect=['1', '2', '3', '6']), \
              patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("2.0 + 3.0 = 5.0", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), 5.0)

    def test_start_subtract(self):
         with patch('builtins.input', side_effect=['2', '2', '3', '6']), \
              patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("2.0 - 3.0 = -1.0", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), -1.0)

    def test_start_multiply(self):
         with patch('builtins.input', side_effect=['3', '2', '3', '6']), \
              patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("2.0 * 3.0 = 6.0", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), 6.0)

    def test_start_divide(self):
         with patch('builtins.input', side_effect=['4', '6', '2', '6']), \
              patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("6.0 / 2.0 = 3.0", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), 3.0)

    def test_start_divide_by_zero_ui(self):
        with patch('builtins.input', side_effect=['4', '10', '0', '6']), \
             patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("Error: Cannot divide by zero.", stdout_mock.getvalue())
            self.assertEqual(self.calculator.getResult(), 0.0)
        
    def test_start_invalid_choice(self):
        with patch('builtins.input', side_effect=['7', '6']), \
             patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            self.ui.start()
            self.assertIn("Invalid choice. Please try again.", stdout_mock.getvalue())

    def test_getNumberInput_valid(self):
        with patch('builtins.input', return_value='3.14'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 3.14)

    def test_getNumberInput_invalid_then_valid(self):
        with patch('builtins.input', side_effect=['abc', '3.14']), \
             patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 3.14)
            self.assertIn("Invalid input. Please enter a valid number.", stdout_mock.getvalue())

    def test_calculator_ui_default_init(self):
        ui = CalculatorUI()
        self.assertIsNone(ui.calculator)

    def test_calculator_ui_start_no_calculator(self):
        ui = CalculatorUI()
        with patch('builtins.input', side_effect=['6']), \
             patch('sys.stdout', new_callable=StringIO) as stdout_mock:
            ui.calculator = Calculator()
            ui.start()
            self.assertIn("Goodbye!", stdout_mock.getvalue())

    def test_calculator_ui_with_calculator_instance(self):
        calculator = Calculator()
        ui = CalculatorUI(calculator)
        self.assertIs(ui.calculator, calculator)