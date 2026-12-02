server_name = "web-01"
total_disk = 200
used_disk = 80
percent_used = used_disk / total_disk * 100

if percent_used > 90:
    print(f"CRITICAL: {server_name} is {percent_used}% full")
elif percent_used > 70:
    print(f"WARNING: {server_name} is {percent_used}% full")
else:
    print(f"OK: {server_name} is {percent_used}% full")
