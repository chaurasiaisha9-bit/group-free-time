# Group Free-Time Finder

Find the times when a group of friends are all free, using their class timetables.

**Live demo:** https://freesyncc.netlify.app

## Web app features

- Add people and classes by typing times, importing CSV files, dragging on the weekly grid, or reviewing classes read from a timetable photo
- Switch between a weekly calendar and a readable list of meeting times. Mint shows full attendance; amber shows partial attendance.
- "Allowed absences" slider: show times when up to N people cannot attend the full meeting
- Choose the days (Monday to Sunday), the hours of the day, and a minimum slot length
- Share link: copies a link with the timetables inside it, with no server involved. Anyone with the link can read the names and schedules. Review incoming timetables before adding them to yours or replacing yours
- Copy meeting times as text to paste into a chat
- Saved in your browser, with light and dark mode

## How it works

Each person's timetable is a list of busy slots (day, start, end). For each day, the app checks who can attend an entire candidate meeting slot. A person counts as absent if any of their busy intervals overlap the slot. The app keeps the longest windows that meet the absence limit and minimum duration.

## Timetable format

Start with the header below. Each class should have a valid day and an end time after its start time. The web app reports rows to fix before importing the file.

```
day,start,end
Mon,09:00,10:00
Mon,11:00,12:30
Tue,10:00,11:00
```

## Import a timetable photo

Use **Add a picture of your timetable** in **Your group**. Choose a PNG, JPG, or WebP. Photos with written days and time ranges (such as `Mon 09:00–10:30`) work best. For Campus Web screenshots with a dark grid and DO1–DO5 columns, map the detected day orders to actual weekdays. Check the inferred afternoon times and enter any missing classes in the review. Review all the days and times, name the person, and select **Add timetable** to recalculate meeting times.

The photo is read on your device. Internet access is needed to load the text recognition library and model.

## Python command-line version

`free_time.py` finds the times when everyone is free, from the terminal:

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

## Run the web app locally

Open `index.html` in a browser. There is nothing to install.

## What I learned

- Merging overlapping time intervals (a classic DSA problem), first in Python and then in JavaScript
- Reading CSV files, command-line arguments, and saving data in the browser
- Putting data inside a URL so it can be shared without a server
- Using Git and GitHub, and deploying a site

## Built with

Python 3 (standard library only) for the command-line tool, and plain HTML, CSS and JavaScript for the web app, hosted on Netlify.
