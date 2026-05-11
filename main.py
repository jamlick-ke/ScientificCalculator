from calculator import ScientificCalculator

def main():
    calc = ScientificCalculator()
    print("Scientific Calculator")
    print("Type 'exit' to quit.")
    print("Supported operations: add, sub, mul, div, sin, cos, tan, log, ln, sqrt, pow, fact")
    print("Constants: pi, e")

    operations = {
        'add': (calc.add, 2),
        'sub': (calc.subtract, 2),
        'mul': (calc.multiply, 2),
        'div': (calc.divide, 2),
        'sin': (calc.sin, 1),
        'cos': (calc.cos, 1),
        'tan': (calc.tan, 1),
        'log': (calc.log, 1),
        'ln': (calc.ln, 1),
        'sqrt': (calc.sqrt, 1),
        'pow': (calc.power, 2),
        'fact': (calc.factorial, 1),
    }

    constants = {
        'pi': calc.PI,
        'e': calc.E
    }

    def parse_value(v):
        if v in constants:
            return constants[v]
        return float(v)

    while True:
        try:
            user_input = input("\ncalc > ").strip().lower()
            if user_input == 'exit':
                break

            parts = user_input.split()
            if not parts:
                continue

            op = parts[0]

            if op in operations:
                func, num_args = operations[op]
                if len(parts) - 1 != num_args:
                    print(f"Error: {op} requires {num_args} arguments")
                    continue

                args = [parse_value(p) for p in parts[1:]]
                print(func(*args))
            else:
                print(f"Unknown operation: {op}")
        except EOFError:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
