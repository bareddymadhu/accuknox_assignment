# Accuknox Django Trainee Assignment

## Overview

This repository contains my solutions for the Accuknox Django Trainee assignment. It covers Django Signals and Custom Classes in Python.

## Technologies Used

- Python 3.11
- Django
- SQLite
- Git and GitHub

---

# Part 1: Django Signals

This section demonstrates the behavior of Django signals through practical code examples.

### Question 1: Are Django signals synchronous or asynchronous by default?

**Answer:** Django signals with synchronous receivers execute synchronously by default.

**Implementation:**

- Used Django's `post_save` signal.
- Added `time.sleep(3)` inside the receiver.
- Measured execution time before and after creating a model object.

**Observation:** The receiver finishes execution before the caller continues. The total execution time includes the three-second delay.

### Question 2: Do Django signals run in the same thread as the caller?

**Answer:** Yes, synchronous signal receivers execute in the same thread as the caller.

**Implementation:**

- Used Python's `threading.get_ident()`.
- Printed the thread ID in the caller.
- Printed the thread ID inside the signal receiver.

**Observation:** Both thread IDs are identical, demonstrating that the synchronous receiver executes in the caller's thread.

### Question 3: Do Django signals run in the same database transaction as the caller?

**Answer:** A synchronous signal receiver participates in the caller's active database transaction.

**Implementation:**

- Used Django's `transaction.atomic()`.
- Created a model object inside an atomic block.
- Raised an intentional exception from the signal receiver.
- Repeated the test outside an explicit atomic block.

**Observation:**

| Scenario                       | Result                            |
| ------------------------------ | --------------------------------- |
| Inside `transaction.atomic()`  | Database record rolled back       |
| Outside `transaction.atomic()` | Database record remains committed |

This demonstrates Django's default autocommit behavior and how transactions affect signal-triggered operations.

---

# Part 2: Custom Classes in Python

## Rectangle Class

Created an iterable `Rectangle` class with the following requirements:

1. Accepts `length` and `width` as integer arguments during initialization.
2. Supports iteration using the `__iter__()` method.
3. Returns the length dictionary first.
4. Returns the width dictionary second.

**Implementation:**

```python
class Rectangle:

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}


rectangle = Rectangle(10, 5)

for item in rectangle:
    print(item)
```

**Expected Output:**

```text
{'length': 10}
{'width': 5}
```

---

# Project Structure

```text
Accuknox_Django_Trainee_assignment/
│
├── accuknox_assignment/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── signals_demo/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── signals.py
│   └── test_signal.py
│
├── rectangle.py
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation and Setup

### 1. Clone the repository

```bash
https://github.com/bareddymadhu/accuknox_assignment.git
cd Accuknox_Django_Trainee_assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
venv\Scripts\Activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Check the Django project

```bash
python manage.py check
```

---

# Running the Django Signals Demonstrations

Start Django shell:

```bash
python manage.py shell
```

Import the test functions:

```python
from signals_demo.test_signal import (
    test_synchronous_signal,
    test_thread_signal,
    test_transaction_signal
)
```

Run each demonstration:

```python
test_synchronous_signal()
test_thread_signal()
test_transaction_signal()
```

---

# Running the Rectangle Program

Run:

```bash
python rectangle.py
```

---

## Author

**Bareddy Madhu Sudhan Reddy**

B.Tech – Computer Science and Engineering

GitHub: [bareddymadhu](https://github.com/bareddymadhu)

---

## Conclusion

This assignment helped demonstrate Django signal execution, thread behavior, database transaction management, and Python object iteration using custom classes.
