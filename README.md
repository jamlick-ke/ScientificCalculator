# ScientificCalculator

A simple command-line scientific calculator implemented in Python.

## Features

- **Basic Arithmetic**: addition, subtraction, multiplication, division.
- **Trigonometric Functions**: sine, cosine, tangent (input in radians).
- **Logarithmic Functions**: base-10 logarithm, natural logarithm.
- **Power and Root**: square root, exponentiation (x^y).
- **Factorial**: for non-negative integers.
- **Constants**: PI and E.

## Usage

Run the calculator using:

```bash
python3 main.py
```

### Supported Operations

- `add <a> <b>`: Add two numbers.
- `sub <a> <b>`: Subtract `b` from `a`.
- `mul <a> <b>`: Multiply two numbers.
- `div <a> <b>`: Divide `a` by `b`.
- `sin <x>`: Sine of `x` (radians).
- `cos <x>`: Cosine of `x` (radians).
- `tan <x>`: Tangent of `x` (radians).
- `log <x>`: Base-10 logarithm of `x`.
- `ln <x>`: Natural logarithm of `x`.
- `sqrt <x>`: Square root of `x`.
- `pow <x> <y>`: `x` raised to the power of `y`.
- `fact <n>`: Factorial of `n`.

Type `exit` to quit the application.

## Testing

Run the unit tests with:

```bash
python3 -m unittest test_calculator.py
```
