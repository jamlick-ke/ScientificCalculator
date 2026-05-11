# Quantum Calc Pro AI - Scientific Calculator

A premium, modern scientific calculator featuring AI integration and predictive calculations.

## ✨ Features

- **Premium Web Interface**: Sleek "Glassmorphism" design with responsive layout.
- **AI Assistant**: Natural language processing to handle calculations (e.g., "What is the factorial of 5?").
- **Predictive Engine**: Auto-suggests mathematical operations as you type.
- **Full Scientific Suite**:
  - Basic Arithmetic
  - Trigonometry (sin, cos, tan)
  - Logarithms (log10, ln)
  - Power & Roots
  - Factorials
- **CLI Mode**: Legacy command-line interface still available.

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- Flask and Flask-CORS

```bash
pip install flask flask-cors
```

### Running the Web App

1. Start the backend server:
   ```bash
   python3 app.py
   ```
2. Open your browser and navigate to `http://localhost:5000`.

### Running the CLI

```bash
python3 main.py
```

## 🧪 Testing

Run the core logic unit tests:

```bash
python3 -m unittest test_calculator.py
```

## 🛠 Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, Tailwind CSS, FontAwesome, Vanilla JS
- **AI/NLP**: Heuristic-based regex processing
