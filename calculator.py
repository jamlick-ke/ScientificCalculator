import math

class ScientificCalculator:
    PI = math.pi
    E = math.e

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def sin(self, x):
        """Returns the sine of x (x in radians)."""
        return math.sin(x)

    def cos(self, x):
        """Returns the cosine of x (x in radians)."""
        return math.cos(x)

    def tan(self, x):
        """Returns the tangent of x (x in radians)."""
        return math.tan(x)

    def log(self, x):
        """Returns the base-10 logarithm of x."""
        if x <= 0:
            raise ValueError("Logarithm undefined for non-positive values")
        return math.log10(x)

    def ln(self, x):
        """Returns the natural logarithm of x."""
        if x <= 0:
            raise ValueError("Natural logarithm undefined for non-positive values")
        return math.log(x)

    def sqrt(self, x):
        """Returns the square root of x."""
        if x < 0:
            raise ValueError("Square root undefined for negative values")
        return math.sqrt(x)

    def power(self, x, y):
        """Returns x raised to the power of y."""
        return math.pow(x, y)

    def factorial(self, n):
        """Returns the factorial of n."""
        if n < 0:
            raise ValueError("Factorial undefined for negative values")
        if not float(n).is_integer():
            raise ValueError("Factorial undefined for non-integer values")
        return math.factorial(int(n))
