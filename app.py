from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from calculator import ScientificCalculator
import re

app = Flask(__name__)
CORS(app)
calc = ScientificCalculator()

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json
    op = data.get('operation')
    args = data.get('args', [])

    try:
        # Map frontend operations to calculator methods
        methods = {
            'add': calc.add, 'sub': calc.subtract, 'mul': calc.multiply, 'div': calc.divide,
            'sin': calc.sin, 'cos': calc.cos, 'tan': calc.tan, 'log': calc.log,
            'ln': calc.ln, 'sqrt': calc.sqrt, 'pow': calc.power, 'fact': calc.factorial
        }

        if op in methods:
            result = methods[op](*args)
            return jsonify({'success': True, 'result': result})
        return jsonify({'success': False, 'error': 'Unknown operation'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/ai-assistant', methods=['POST'])
def ai_assistant():
    """Simple heuristic-based 'AI' to handle natural language queries."""
    query = request.json.get('query', '').lower()

    # Simple NLP rules
    if 'add' in query or 'plus' in query or '+' in query:
        nums = re.findall(r'\d+\.?\d*', query)
        if len(nums) >= 2:
            res = calc.add(float(nums[0]), float(nums[1]))
            return jsonify({'answer': f"The sum of {nums[0]} and {nums[1]} is {res}."})

    if 'factorial' in query or '!' in query:
        nums = re.findall(r'\d+', query)
        if nums:
            res = calc.factorial(int(nums[0]))
            return jsonify({'answer': f"The factorial of {nums[0]} is {res}."})

    if 'sine' in query or 'sin' in query:
        nums = re.findall(r'\d+\.?\d*', query)
        if nums:
            res = calc.sin(float(nums[0]))
            return jsonify({'answer': f"The sine of {nums[0]} radians is {res}."})

    return jsonify({'answer': "I'm not sure about that calculation yet. Try something like 'What is the factorial of 5?'"})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Predictive suggestions based on partial input."""
    text = request.json.get('text', '').lower()
    suggestions = []

    all_ops = ['add', 'subtract', 'multiply', 'divide', 'sin', 'cos', 'tan', 'log', 'ln', 'sqrt', 'power', 'factorial']
    for op in all_ops:
        if text and op.startswith(text):
            suggestions.append(op)

    return jsonify({'suggestions': suggestions[:3]})

if __name__ == '__main__':
    app.run(port=5000)
