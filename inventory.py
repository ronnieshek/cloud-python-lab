servers = [
    {"name": "web-01", "region": "eu-west", "cpu_percent": 35},
    {"name": "db-01", "region": "eu-west", "cpu_percent": 88},
    {"name": "app-01", "region": "us-east-1", "cpu_percent": 95}
]

for server in servers:
    cpu = server["cpu_percent"]
    if cpu > 90:
        print(
            f"CRITICAL: {server['name']} ({server['region']}) CPU is {cpu} %")
    elif cpu > 70:
        print(
            f"WARNING: {server['name']} ({server['region']}) CPU is {cpu} %")
    else:
        print(
            f"OK: {server['name']} ({server['region']}) CPU is {cpu} %")

servers[1]["cpu_percent"] = 50
print(servers[1])
