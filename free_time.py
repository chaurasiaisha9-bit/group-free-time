import argparse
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
        start = max(start, day_start)
        end = min(end, day_end)
        if end <= start:
            continue
        if start > cursor:
            free.append((cursor, start))
        cursor = max(cursor, end)

    if cursor < day_end:
        free.append((cursor, day_end))

    return free

def common_free(files, day, day_start, day_end, min_len):
    # put everyone's busy slots together, then find the gaps
    all_busy = []
    for filename in files:
        all_busy += read_busy(filename, day)
    all_busy.sort()
    free = find_free(all_busy, day_start, day_end)
    # keep only gaps that are long enough
    return [(s, e) for s, e in free if e - s >= min_len]

def main():
    parser = argparse.ArgumentParser(
        description="Find common free time from timetable CSV files"
    )
    parser.add_argument("files", nargs="+", help="timetable CSV files, one per person")
    parser.add_argument("--min", type=int, default=0, dest="min_len",
                        help="minimum free slot length in minutes")
    parser.add_argument("--start", default="09:00", help="start of day, e.g. 09:00")
    parser.add_argument("--end", default="17:00", help="end of day, e.g. 17:00")
    parser.add_argument("--days", nargs="+", default=["Mon", "Tue", "Wed", "Thu", "Fri"],
                        help="days to check, e.g. Mon Tue")
    args = parser.parse_args()

    try:
        for day in args.days:
            print(day)
            free = common_free(args.files, day, to_minutes(args.start),
                               to_minutes(args.end), args.min_len)
            if not free:
                print("  no common free time")
            for start, end in free:
                print(f"  {to_time(start)} - {to_time(end)}")
    except FileNotFoundError as e:
        print(f"Could not find file: {e.filename}")

if __name__ == "__main__":
    main()