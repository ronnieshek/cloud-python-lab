overload_count = 0
busy_count = 0
normal_count = 0

databases = ["users-db", "orders-db", "logs-db", "cache-db"]
connections = [45, 92, 78, 10]

for database, connection in zip(databases, connections):
    if connection > 90:
        print(f"OVERLOAD: {database} has {connection} connections")
        overload_count = overload_count + 1
    elif connection > 50:
        print(f"BUSY: {database} has {connection} connections")
        busy_count = busy_count + 1
    else:
        print(f"NORMAL: {database} has {connection} connections")
        normal_count = normal_count + 1

print(
    f"Summary: {overload_count} Overload, {busy_count} Busy, {normal_count} Normal")
