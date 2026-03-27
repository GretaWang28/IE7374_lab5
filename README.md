# IE7374_lab5 — Python Logging: Online Store Simulation

## Overview

This project demonstrates the use of Python's built-in `logging` library through a simulated online store application. The script covers all eight core concepts of Python logging, including log levels, custom loggers, exception logging, file output, log level control, and log handlers.

---

## Files

| File | Description |
|---|---|
| `onlinestore_logging.py` | Main Python script containing all logging demonstrations |
| `store.log` | Output log file included in this repository |
| `README.md` | Project documentation |

---

## How to Run

**Requirements:** Python 3.x (no external libraries required)

1. Navigate to the project folder in your terminal:
   ```
   cd path/to/lab5
   ```
2. Run the script:
   ```
   python onlinestore_logging.py
   ```
3. Output will print to the console and be saved to `store.log` in the same folder.

---

## Section Breakdown

### Importing the Logging Library
The `logging` module is imported at the top of the script. It is part of Python's standard library and requires no installation.

### Basic Logging Configuration
The root logger is configured using `logging.basicConfig()` with two handlers: a `StreamHandler` for console output and a `FileHandler` for file output. All messages use the format:
```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

### Logging Messages (All 5 Log Levels)
All five log levels are demonstrated using realistic online store scenarios:
- `DEBUG` — App startup and catalog loading
- `INFO` — Store is open and ready
- `WARNING` — Expiring discount coupon
- `ERROR` — Payment gateway failure
- `CRITICAL` — Database outage

### Using Custom Loggers
Two custom loggers are created using `logging.getLogger()` to represent separate components of the store:
- `inventory` — logs product stock checks
- `orders` — logs order processing and confirmations

### Logging Exceptions
Two exceptions are intentionally triggered and logged using `logging.exception()`, which captures the full traceback automatically:
- `ZeroDivisionError` — caused by a discount rate of zero
- `KeyError` — caused by looking up a non-existent product ID

### Logging to a File
All log messages are written to `store.log` via a `FileHandler` configured with `mode="w"` so the file is refreshed on each run.

### Controlling Log Levels
The root logger's level is temporarily raised to `WARNING` using `setLevel()`, which suppresses `DEBUG` and `INFO` messages. The level is then reset to `DEBUG` to resume full logging.

### Log Handlers
A dedicated `checkout` logger is created with both a `StreamHandler` and a `FileHandler` attached. `propagate = False` is set to prevent duplicate log entries from being passed up to the root logger.

