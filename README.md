# IS601 - Midterm Project  
**Advanced Modular Calculator with Design Patterns, Undo/Redo, Logging, and CI/CD**  
Author: *Roopesh Kumar Reddy Kaipa*  
Date: *10/24/2025*  

---

## 📘 Project Overview  

This project is an **Advanced Calculator Application** built entirely in Python as part of the **IS601 Midterm Project**.  
It demonstrates advanced programming concepts, robust architecture, and **software engineering best practices** through multiple **design patterns** and **automated CI/CD workflows**.  

### ore Objectives  

The project implements a command-line calculator with features such as:  
- Comprehensive arithmetic operations  
- Undo/Redo functionality (Memento Pattern)  
- Real-time logging and auto-save using observers  
- Dynamic configuration with `.env`  
- Complete input validation and exception handling  
- Persistent calculation history using `pandas`  
- Automated testing and GitHub Actions for CI/CD  

---

## Features Implemented  

### Arithmetic Operations  
Supports both basic and advanced mathematical operations:  
- **Addition, Subtraction, Multiplication, Division**  
- **Power (aⁿ)**  
- **Root (n√a)**  
- **Modulus (a mod b)**  
- **Integer Division (//)**  
- **Percentage ((a/b)x100)**  
- **Absolute Difference (|a−b|)**  

Each operation is dynamically created using the **Factory Design Pattern**, ensuring scalability and clean modularity.  

---

### Design Patterns Used  

| Pattern | Purpose |
|----------|----------|
| **Factory Pattern** | Dynamically creates operation instances |
| **Memento Pattern** | Enables undo/redo of previous calculations |
| **Observer Pattern** | Automates logging and history saving |
| **Decorator Pattern** *(optional feature)* | Dynamically generates help menu |
| **Command Pattern** *(optional feature)* | Encapsulates user commands for flexible control |

---

### History Management  

- Undo/Redo supported via **Memento Pattern**.  
- Persistent history stored as **pandas DataFrame**.  
- Auto-save enabled through **Observer Pattern** (`AutoSaveObserver`).  
- Manual save and load commands are available in the REPL interface.  

---

### Configuration Management  

Environment variables are stored in `.env` and managed via `python-dotenv`.  
Example configuration:  


```bash
# Calculator environment configuration (use relative paths; avoid absolute file paths)
CALCULATOR_BASE_DIR=.
CALCULATOR_LOG_DIR=logs
CALCULATOR_HISTORY_DIR=history
CALCULATOR_LOG_FILE=logs/calculator.log
CALCULATOR_HISTORY_FILE=history/calculator_history.csv
CALCULATOR_MAX_HISTORY_SIZE=1000
CALCULATOR_AUTO_SAVE=true
CALCULATOR_PRECISION=10
CALCULATOR_MAX_INPUT_VALUE=1e999
CALCULATOR_DEFAULT_ENCODING=utf-8
CALCULATOR_COLOR_OUTPUT=true
CALCULATOR_LOG_LEVEL=INFO
```

---

### Error Handling and Validation  

- Robust validation ensures only valid numerical inputs.  
- Handles overflows, zero division, and invalid configurations.  
- Custom exceptions (`OperationError`, `ValidationError`, etc.) used for clarity.  

---

### Logging  

- Implemented via Python’s `logging` module.  
- All calculations, warnings, and errors are logged to files.  
- `LoggingObserver` automatically records new events to log files.  

---

### Command-Line REPL Interface  

Available commands:  

| Command | Description |
|----------|-------------|
| `add`, `subtract`, `multiply`, `divide`, `power`, `root`, `modulus`, `int_divide`, `percent`, `abs_diff` | Perform calculations |
| `undo` / `redo` | Undo or redo last operation |
| `history` | Display all previous calculations |
| `clear` | Clear calculation history |
| `save` / `load` | Manually save/load history using pandas |
| `help` | Display available commands |
| `exit` | Exit the program |

---


# Project Setup  

## 1️⃣ Clone the Repository  

```bash
git clone <repository-url>
cd <repository-directory>
```

---

## 2️⃣ Create and Activate Virtual Environment  

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate.bat  # Windows
```

---

## 3️⃣ Install Dependencies  

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Configure Environment Variables  

Create a `.env` file in your project root and add the following:  

```bash
CALCULATOR_LOG_DIR=logs
CALCULATOR_HISTORY_DIR=history
CALCULATOR_MAX_HISTORY_SIZE=100
CALCULATOR_AUTO_SAVE=true
CALCULATOR_PRECISION=3
CALCULATOR_DEFAULT_ENCODING=utf-8
```

---

## 5️⃣ Run the Application  

```bash
python main.py
```

Use the REPL interface to interact with the calculator. 
Example:  

```
Enter command: add
Enter numbers (or 'cancel' to abort):
First number: 5
Second number: 4
Result: 9

Enter command: power
Enter numbers (or 'cancel' to abort):
First number: 3
Second number: 4
Result: 81

Enter command: undo
Operation undone
```

---

## 6️⃣ Run Unit Tests  

```bash
pytest
```

---

## 7️⃣ CI/CD Pipeline  

Your GitHub Actions workflow automatically runs on every push or pull request to the `main` branch.  
It ensures all tests pass and enforces a **100% coverage**.  

---

# 🎨 Optional Enhancements Implemented  

✅ **Dynamic Help Menu (Decorator Pattern)**  
✅ **Color-Coded Output using Colorama**  
✅ **Command Pattern for encapsulated REPL commands**  

---

# 🧾 Notes  

- Maintain a clear and descriptive **Git commit history**.  
- Ensure `.env` and directory paths are properly configured before running.  
- Coverage exceptions use `# pragma: no cover` for intentionally skipped lines.  

---

# 📎 References  

- [Python Logging Docs](https://docs.python.org/3/library/logging.html)  
- [GitHub Actions Docs](https://docs.github.com/en/actions)  
- [Pandas Docs](https://pandas.pydata.org/docs/)  
- [Python-dotenv Docs](https://pypi.org/project/python-dotenv/)  
