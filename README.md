# 📘 RandomUser CLI Tool

A simple but production-style Python CLI tool that fetches random user data from an external API, with proper error handling, logging, and file output.

This project is built as a **learning exercise to practice real-world Cloud / Support engineering habits**, not just Python syntax.

---

## 🚀 What This Tool Does

- Fetches random user data from `https://randomuser.me`
- Supports **CLI parameters** (no hard-coded values)
- Handles **network / HTTP errors properly**
- Logs both **successful runs and failures**
- Saves results for **machine consumption**, not just terminal output

---

## 🧱 Why This Project Exists

This project is not about writing complex logic.

It focuses on **how real scripts behave in production**, where:

- Nobody is watching the terminal
- Failures must be explicit
- Logs are the only source of truth
- Outputs are consumed by other systems

---

## 🖥️ How to Run

### 1️⃣ Install dependency

```bash
pip install requests
```

### 2️⃣ Run with default values

```bash
python user_tool.py
```

### 3️⃣ Run with CLI parameters

```bash
python user_tool.py --count 5
```

Example:

```bash
python user_tool.py --count 3
```

---

## ⚙️ CLI Arguments

| Argument  | Description              | Default             |
| --------- | ------------------------ | ------------------- |
| `--count` | Number of users to fetch | `5`                 |
| `--out`   | CSV output path          | `outputs/users.csv` |
| `--raw`   | Raw JSON output path     | `outputs/raw.json`  |

---

## 📂 Output

After running the script, you will get:

```text
outputs/
├── users.csv # simplified user data
├── raw.json # full API response
```

The CSV output is intentionally simplified to make it easier for other scripts or systems to consume.

---

## 🪵 Logging

The script uses Python’s `logging` module instead of `print`.

Logs are written to:

- Terminal (for immediate feedback)
- `app.log` file (for debugging and auditing)

Example log entries:

```text
2026-01-08 14:12:01 [INFO] Successfully fetched 5 users
2026-01-08 14:12:01 [INFO] Saved CSV to outputs/users.csv
```

---

## ❗ Error Handling Philosophy

This tool follows a **fail-fast** approach:

- Network timeouts
- HTTP errors
- Request failures

All errors are:

1. Logged clearly
2. Raised immediately

This prevents silent failures and makes issues easy to trace.

---

## 🧠 What I Learned From This Project

- Why **CLI tools** are preferred in Cloud / DevOps workflows
- Why **logging is more important than print**
- How to design scripts that are:
  - Reusable
  - Observable
  - Automation-friendly
- How real-world scripts should **fail clearly**, not quietly

---

## 📌 Next Steps

Possible future improvements:

- Add nationality (`--nat`) filtering
- Improve log structure for CloudWatch compatibility
- Wrap the tool in CI/CD or automation workflows
- Use the same pattern in AWS Lambda or automation scripts

---

## ✨ Final Note

This project represents a shift from:

> “Code that runs once”

to:

> **“Code that can be trusted to run unattended.”**
