servers = ["web-01", "web-02", "db-01", "db-02"]
usage_list = [40, 75, 95, 70]

for server, percent_used in zip(servers, usage_list):
    if percent_used > 90:
        print(f"CRITICAL: {server} is {percent_used}% full")
    elif percent_used > 70:
        print(f"WARNING: {server} is {percent_used} % full")
    else:
        print(f"OK: {server} {percent_used}% full")
