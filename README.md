# Group Free-Time Finder

Live demo: https://chaurasiaisha9-bit.github.io/group-free-time/

A small command-line tool that finds common free time slots from several people's class timetables. Useful for planning study sessions or group projects.

## How it works

Each person's timetable is a CSV file with the day and the start and end time of each class. The program combines everyone's busy slots, merges the overlapping ones, and prints the gaps when everyone is free.

## Timetable format

```
day,start,end
Mon,09:00,10:00
Mon,11:00,12:30
Tue,10:00,11:00
```

## Usage

```
python3 free_time.py isha.csv friend1.csv friend2.csv
```

Options:

- `--min 60` only shows slots of at least 60 minutes
- `--start 10:00 --end 18:00` sets the hours to check (default 09:00 to 17:00)
- `--days Mon Tue` checks only the days you list

Example:

```
python3 free_time.py isha.csv friend1.csv friend2.csv --min 60 --days Mon Tue
```

Output:

```
Mon
  16:00 - 17:00
Tue
  12:00 - 13:00
  15:00 - 17:00
```

## What I learned

- Merging overlapping time intervals (a classic DSA problem)
- Reading CSV files and parsing command-line arguments in Python
- Using Git and GitHub

## Built with

Python 3 (standard library only)
