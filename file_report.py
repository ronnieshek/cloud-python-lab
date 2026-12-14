def disk_status(percent):
    if percent > 90:
        return "CRITICAL"
    elif percent > 70:
        return "WARNING"
    else:
        return "OK"


with open("servers.txt", "r") as infile:
    with open("report.txt", "w") as outfile:
        for line in infile:
            server, disk_pct = line.strip().split(",")
            pct = int(disk_pct)
            status = disk_status(pct)
            message = f"{status}: {server} is {pct}% full"
            print(message)
            outfile.write(message + "\n")

print("Report saved to report.txt")
