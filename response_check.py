slow_count = 0
degraded_count = 0
fast_count = 0

sites = ["home", "login", "search", "checkout"]
times_ms = [120, 650, 310, 200]

for site, time_ms in zip(sites, times_ms):
    if time_ms > 500:
        print(f"SLOW: {site} took {time_ms} ms")
        slow_count = slow_count + 1
    elif time_ms > 200:
        print(f"DEGRADED: {site} took {time_ms} ms")
        degraded_count = degraded_count + 1
    else:
        print(f"FAST: {site} took {time_ms} ms")
        fast_count = fast_count + 1

print(
    f"Summary: {slow_count} slow, {degraded_count} degraded, {fast_count} fast")
