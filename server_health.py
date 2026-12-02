critical_count = 0
warning_count = 0
ok_count = 0

servers = ["web-01", "web-02", "db-01", "db-02", "app-01"]
usage_list = [40, 75, 95, 70, 88]

for server, percent_used in zip(servers, usage_list):
    if percent_used > 90:
        print(f"CRITICAL: {server} is {percent_used}% full")
        critical_count = critical_count + 1
    elif percent_used > 70:
        print(f"WARNING: {server} is {percent_used} % full")
        warning_count = warning_count + 1
    else:
        print(f"OK: {server} is {percent_used}% full")
        ok_count = ok_count + 1

print(
    f"Summary: {critical_count} critical, {warning_count} warning, {ok_count} OK")
