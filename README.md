# Cloud Python Lab

Small Python scripts I wrote while learning cloud engineering. Each script simulates a task from a real operations job, such as checking server disk usage.

## What I practised

- Variables, text and numbers
- f-strings for readable messages
- Decisions with `if`, `elif` and `else`
- Loops over lists, and pairing two lists with `zip()`
- Counters to build a summary report

## Scripts

| File | What it does |
|---|---|
| `hello.py` | First script: variables and `print()` |
| `disk_check.py` | Calculates free disk space and percentage used |
| `disk_alert.py` | Prints CRITICAL, WARNING or OK for one server |
| `loop_test.py` | Shows how indentation controls what a loop repeats |
| `server_report.py` | Checks several servers in one loop |
| `server_health.py` | Checks five servers and prints a summary count |
| `response_check.py` | Checks a website response-time |
| `service_list.py` | Stores services in a list, prints the first one, counts them before and after .append(), then loops through them |
| `db_health.py` | Checks database connection counts with zip, labels each OVERLOAD, BUSY or NORMAL, and prints a summary using three counters |
| `inventory.py` | Stores servers as a list of dictionaries, reads values by key, classifies CPU usage, and updates one value |
| `functions_lab.py` | Uses two reusable functions to calculate disk percentage and return a status |
| `file_report.py` | Reads server disk data from a file and writes a report |
| `safe_report.py` | Skips bad lines and handles a missing file with try/except |
| `cpu_report.py` | Reads CPU data, counts statuses, and saves a report file |


## Example output

Running `python server_health.py`:

```
OK: web-01 is 40% full
WARNING: web-02 is 75% full
CRITICAL: db-01 is 95% full
OK: db-02 is 70% full
WARNING: app-01 is 88% full
Summary: 1 critical, 2 warning, 2 OK
```

## How to run

1. Install Python 3
2. Open a terminal in this folder
3. Run `python server_health.py`

## Next steps

Reading and writing files, calling a public API, and saving results to a CSV file.
