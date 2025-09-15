# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum.",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference.",
      "The system shall perform multiplication of two floating-point numbers, return and store the product.",
      "The system shall perform division of two floating-point numbers, return and store the quotient, and raise ValueError when the divisor is zero.",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it.",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option.",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and display the current result.",
      "The system shall handle user menu selection (accept choices 1-6) and floating-point number input, validating input format and handling invalid entries.",
      "The system shall execute selected operations by getting two numbers from the user, performing the operation, and displaying the result in the format \"num1 operator num2 = result\".",
      "The system shall manage application startup (display welcome message and enter main loop), continuously display the menu until exit is selected, and handle termination gracefully with a goodbye message."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "The application shall not exceed 50MB of RAM.",
      "The application shall start within 3 seconds.",
      "The system shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "The system shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "The system shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to the main menu after each operation.",
      "The application shall follow object-oriented design principles.",
      "Business logic shall be separated from the user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application is limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectMenuOption(\"1\") (Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(5.0)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(3.0)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "performCalculation(\"1\", 5.0, 3.0)"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(5.0, 3.0)"
        },
        {
          "order": 10,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return 8.0"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "displayResult(\"5.0 + 3.0 = 8.0\")"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A1"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC-Add"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC-Subtract"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC-Multiply"
          },
          {
            "name": "Perform Division",
            "alias": "UC-Divide"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC-Clear"
          },
          {
            "name": "View Calculator Menu",
            "alias": "UC-ViewMenu"
          },
          {
            "name": "Exit Application",
            "alias": "UC-Exit"
          }
        ]
      },
      "associations": [
        {
          "from": "A1",
          "to": "UC-Add"
        },
        {
          "from": "A1",
          "to": "UC-Subtract"
        },
        {
          "from": "A1",
          "to": "UC-Multiply"
        },
        {
          "from": "A1",
          "to": "UC-Divide"
        },
        {
          "from": "A1",
          "to": "UC-Clear"
        },
        {
          "from": "A1",
          "to": "UC-ViewMenu"
        },
        {
          "from": "A1",
          "to": "UC-Exit"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-a0591950/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-a0591950/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
