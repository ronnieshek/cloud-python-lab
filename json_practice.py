import json

text = '{"city": "London", "days": [{"date": "2026-12-16", "max_c": 9, "min_c": 4}, {"date": "2026-12-17", "max_c": 7, "min_c": 2}, {"date": "2026-12-18", "max_c": 5, "min_c": -1}]}'
data = json.loads(text)

print(data["city"])
print(data["days"][1]["date"])

cold_nights = 0

for day in data["days"]:
    print(f"{day['date']}: max {day['max_c']}. min {day['min_c']}")
    if day["min_c"] < 3:
        cold_nights = cold_nights + 1

print(f"Cold nights: {cold_nights}")
