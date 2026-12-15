def disk_status(percent):
    if percent > 90:
        return "CRITICAL"
    elif percent > 70:
        return "WARNING"
    else:
        return "OK"


try:
    with open("servers.txt", "r") as file:
        for line in file:
            try:
                server, disk_pct = line.strip().split(",")
                pct = int(disk_pct)
                status = disk_status(pct)
            except ValueError:
                print(f"Skipping bad line: {line.strip()}")
                continue
            print(f"{status}: {server} is {pct}% full")
except FileNotFoundError:
    print("servers.txt not found")
