def cpu_status(cpu):
    if cpu > 90:
        return "CRITICAL"
    elif cpu > 70:
        return "WARNING"
    else:
        return "OK"


critical_count = 0
warning_count = 0
ok_count = 0

report_lines = []

try:
    with open("cpu_data.txt", "r") as file:
        for line in file:
            try:
                name, region, cpu_text = line.strip().split(",")
                pct = int(cpu_text)
                status = cpu_status(pct)
            except ValueError:
                print(f"Skipping bad line: {line.strip()}")
                continue

            server = {"name": name, "region": region, "cpu": pct}

            if status == "CRITICAL":
                critical_count = critical_count + 1
            elif status == "WARNING":
                warning_count = warning_count + 1
            else:
                ok_count = ok_count + 1

            message = f"{status}: {server['name']} ({server['region']}) CPU is {server['cpu']}%"
            print(message)
            report_lines.append(message)

    with open("cpu_report.txt", "w") as outfile:
        for message in report_lines:
            outfile.write(message + "\n")

    print(
        f"Summary: {critical_count} critical, {warning_count} warning, {ok_count} OK")
except FileNotFoundError:

    print("cpu_data.txt not found")
