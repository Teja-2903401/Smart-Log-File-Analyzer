# 📊 Smart Log File Analyzer

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-emerald.svg)](https://github.com/Teja-2903401/Smart-Log-File-Analyzer)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)]()

> A lightweight, efficient Python tool designed to parse, inspect, search, and analyze server log files in real-time.

---

## 📌 Overview

**Smart Log File Analyzer** automates the tedious process of manual log inspection. It parses log entries, categorizes them by severity level (`INFO`, `WARNING`, `ERROR`), detects the most frequent error occurrences, provides search functionality with query history logging, and exports structured reports for system diagnostics.

---

## ✨ Features

- 🔍 **Severity Categorization**: Automatically filters and counts `INFO`, `WARNING`, and `ERROR` logs.
- 🚨 **Error Aggregation**: Extracts error messages and highlights critical system failures.
- 📈 **Frequency Analysis**: Identifies the most common recurring error and its occurrence count using `collections.Counter`.
- 🔎 **Case-Insensitive Search**: Search through logs by keyword, with queries and timestamps automatically tracked in `search_history.txt`.
- 📝 **Automated Report Generation**: Exports a formatted summary report to `report.txt` for auditing and team sharing.
- 🖥️ **Interactive CLI Menu**: Clean, numbered command-line interface for ease of use.

---

## 📁 Repository Structure

```text
Smart-Log-File-Analyzer/
├── analyzer.py            # Core Python script containing parser and CLI menu
├── server.log             # Sample server log file for testing
├── report.txt             # Auto-generated analysis report
├── search_history.txt     # Log of past search queries with timestamps
├── .gitignore             # Git ignore configuration
└── README.md              # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.8+** installed on your system.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Teja-2903401/Smart-Log-File-Analyzer.git
   cd Smart-Log-File-Analyzer
   ```

2. **Run the analyzer**:
   ```bash
   python analyzer.py
   ```

---

## 💻 Usage & Menu Options

When launched, the script presents an interactive menu:

```text
==============================
      LOG FILE ANALYZER
==============================
1. View Log Summary
2. View Error Messages
3. View Most Frequent Error
4. Generate Report
5. Search Logs
6. Exit
```

### 1. View Log Summary
Displays the total counts for each log severity level (`INFO`, `WARNING`, `ERROR`).

### 2. View Error Messages
Filters and lists all log lines containing `ERROR` tags.

### 3. View Most Frequent Error
Analyzes all recorded error occurrences and reveals the top failure reason along with its count:
```text
===== MOST FREQUENT ERROR =====
Database connection failed
Occurred : 2 times
```

### 4. Generate Report
Creates or updates `report.txt` with current statistics and top errors:
```text
===== LOG REPORT =====

INFO : 5
WARNING : 3
ERROR : 6

===== MOST FREQUENT ERROR =====
Database connection failed
Occurred : 2 times
```

### 5. Search Logs
Prompts for a search keyword and prints matching lines. Appends timestamped query logs to `search_history.txt`:
```text
2026-09-03 15:51:00.123456 --> Database
```

---

## 📄 Log File Format

The analyzer expects log lines formatted in the standard convention:

```text
YYYY-MM-DD HH:MM:SS [LEVEL] [Message]
```

### Example (`server.log`):
```log
2026-06-29 09:00:01 INFO User login successful
2026-06-29 09:02:10 WARNING Disk space is low
2026-06-29 09:03:20 ERROR Database connection failed
2026-06-29 09:05:45 ERROR Invalid password
2026-06-29 09:07:30 ERROR Database connection failed
```

---

## 🛠️ Built With

- **Python Standard Library**:
  - `collections.Counter` — Fast error frequency computation.
  - `datetime` — Timestamp tracking for search history.
  - `os` — Cross-platform path handling and file verification.

---

## 👤 Author

- **Teja** - [GitHub Profile](https://github.com/Teja-2903401)
