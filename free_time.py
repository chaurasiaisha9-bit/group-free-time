import csv

def to_minutes(t):
    # "09:30" -> 570
    h, m = t.split(":")
    return int(h) * 60 + int(m)

def to_time(mins):
    # 570 -> "09:30"
    return f"{mins // 60:02d}:{mins % 60:02d}"

def read_busy(filename, day):
    busy = []
    with open(filename) as f:
        for row in csv.DictReader(f):
            if row["day"] == day:
                busy.append((to_minutes(row["start"]), to_minutes(row["end"])))
    return sorted(busy)

def find_free(busy, day_start, day_end):
    free = []
    cursor = day_start

    for start, end in busy:
        if start > cursor:
            free.append((cursor, start))
        cursor = max(cursor, end)

    if cursor < day_end:
        free.append((cursor, day_end))

    return free

def common_free(files, day, day_start, day_end):
    # put everyone's busy slots together, then find the gaps
    all_busy = []
    for filename in files:
        all_busy += read_busy(filename, day)
    all_busy.sort()
    return find_free(all_busy, day_start, day_end)

files = ["isha.csv", "friend1.csv", "friend2.csv"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]

for day in days:
    print(day)
    free = common_free(files, day, to_minutes("09:00"), to_minutes("17:00"))
    if not free:
        print("  no common free time")
    for start, end in free:
        print(f"  {to_time(start)} - {to_time(end)}")