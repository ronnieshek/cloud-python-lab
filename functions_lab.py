def percent_used(used, total):
    return used / total * 100


def disk_status(percent):
    if percent > 90:
        return "CRITICAL"
    elif percent > 70:
        return "WARNING"
    else:
        return "OK"


servers = ["web-01", "db-01", "app-01"]
used_list = [50, 180, 150]
totals = [200, 200, 200]

for server, used_gb, total_gb in zip(servers, used_list, totals):
    pct = percent_used(used_gb, total_gb)
    status = disk_status(pct)
    print(f"{status}: {server} is {pct}% full")
