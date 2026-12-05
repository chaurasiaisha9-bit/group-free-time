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

busy = read_busy("isha.csv", "Mon")
free = find_free(busy, to_minutes("09:00"), to_minutes("17:00"))
for start, end in free:
    print(to_time(start), "-", to_time(end))