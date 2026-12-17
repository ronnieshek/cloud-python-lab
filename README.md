# Cloud Python Lab

Small Python scripts I wrote while learning cloud engineering. Each script
simulates a task from a real operations job, such as checking server disk usage,
reading a data file, or calling a live weather API.

**Main project from this course:**
[uk-weather-logger](https://github.com/ronnieshek/uk-weather-logger), a script
that logs live weather for several UK cities to a CSV file.

## What I practised

- Variables, text and numbers, and f-strings for readable messages
- Decisions with `if`, `elif` and `else`
- Loops over lists, pairing lists with `zip()`, and counters for summaries
- Lists and dictionaries, including lists of dictionaries
- Functions with parameters and `return`
- Reading and writing text files and CSV files
- Error handling with `try`, `except`, `else` and `continue`
- JSON and calling a web API with the `requests` library
- Git: `add`, `commit`, `push`, `pull`, `clone` and resolving a rejected push

## Scripts

| File | What it does |
|---|---|
| `hello.py` | First script: variables and `print()` |
| `disk_check.py` | Calculates free disk space and percentage used |
| `disk_alert.py` | Prints CRITICAL, WARNING or OK for one server |
| `loop_test.py` | Shows how indentation controls what a loop repeats |
| `server_report.py` | Checks several servers in one loop |
| `server_health.py` | Checks five servers and prints a summary count |
| `response_check.py` | Classifies website response times as SLOW, DEGRADED or FAST |
| `service_list.py` | Manages a list of services: index, `len()`, `.append()` and a loop |
| `db_health.py` | Classifies database connections as OVERLOAD, BUSY or NORMAL |
| `inventory.py` | Stores servers as dictionaries, classifies CPU usage, updates a value |
| `functions_lab.py` | Reusable functions that calculate disk percentage and return a status |
| `file_report.py` | Reads server disk data from a file and writes a report file |
| `safe_report.py` | Skips bad lines and handles a missing file with `try/except` |
| `cpu_report.py` | Reads CPU data, skips bad lines, counts statuses and saves a report |
| `json_practice.py` | Parses a JSON string and reads nested values |
| `weather_check.py` | Calls the Open-Meteo API for London and handles failures |
| `weather_to_csv.py` | Logs London weather to `weather_log.csv`, with the header written once |

## Example output

`python cpu_report.py` (from a data file with two deliberately bad lines):

```
OK: web-01 (eu-west-2) CPU is 35%
WARNING: db-01 (eu-west-2) CPU is 88%
CRITICAL: app-01 (us-east-1) CPU is 95%
Skipping bad line: cache-01,eu-west-2,n/a
Skipping bad line: broken-line
Summary: 1 critical, 1 warning, 1 OK
```

`python functions_lab.py`:

```
OK: web-01 is 25.0% full
WARNING: db-01 is 90.0% full
WARNING: app-01 is 75.0% full
```

## How to run

1. Install Python 3
2. For the weather scripts, install the dependency: `pip install requests`
3. Open a terminal in this folder and run any script, for example
   `python cpu_report.py`
