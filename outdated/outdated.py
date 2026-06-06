# outdated.py
import re
import sys

MONTHS = {
    "january": 1, "february": 2, "march": 3, "april": 4,
    "may": 5, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12
}

def parse_mdY(s):
    """Parse numeric month/day/year like 9/8/1636"""
    m = re.fullmatch(r"\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*", s)
    if not m:
        return None
    month, day, year = map(int, m.groups())
    return (year, month, day) if 1 <= month <= 12 and 1 <= day <= 31 else None

def parse_MdY(s):
    """Parse textual month like 'September 8, 1636'"""
    m = re.fullmatch(r"\s*([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})\s*", s)
    if not m:
        return None
    mon_name, day, year = m.group(1).lower(), int(m.group(2)), int(m.group(3))
    month = MONTHS.get(mon_name)   
    if month is None or not (1 <= day <= 31):
        return None
    return (year, month, day)

def main():
    try:
        while True:
            s = input("Date: ")
            parsed = parse_mdY(s) or parse_MdY(s)
            if parsed:
                year, month, day = parsed
                print(f"{year:04d}-{month:02d}-{day:02d}")
                return
            # invalid input -> prompt again
    except EOFError:
        # If user sends EOF, exit quietly
        sys.exit(0)

if __name__ == "__main__":
    main()
