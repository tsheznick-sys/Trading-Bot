"""GG33 Universal Day numerology — Python mirror of the Pine Script logic.

This module is a reference calculator for the GG33 timing filter used by
TradeVisorAI. The Pine Script in ``TradeVisorAI_GG33.pine`` mirrors the same
reduction, with representative dates pinned in ``test_gg33.py``.

Definitions (documented here so Pine and Python cannot drift):

* Date Digit Sum = sum every digit in the zero-padded YYYYMMDD calendar date.
* Universal Day  = reduce_master(Date Digit Sum).

``reduce_master`` preserves Master Numbers 11 / 22 / 33 whenever the running
sum reaches one; otherwise it reduces to a single digit 1-9 by digit sum.

Day colours (per the GG33 spec):

* Green  — Universal Day 3 or 8, OR calendar day 28, OR Master 11/22/33.
           Full signal strength and priority.
* Red    — Universal Day 7. Caution mode: muted labels, higher threshold.
* Neutral — everything else. Standard strength.

Precedence (documented because the spec overlaps on the 28th):
    Master Green  >  Red (7)  >  Green (3 / 8 / calendar 28)  >  Neutral
So a calendar-28 that is also Universal 7 is treated as Red (caution wins).
Master days are never overridden by Red (7 is not a Master, so no clash).

Life Path 3 resonance:
    Birthdate 04/09/2006 -> Life Path 3 (0+4+0+9+2+0+0+6 = 21 -> 3).
    Universal Day 3 gets slight extra emphasis (LP3 badge in the indicator).

Educational tooling only — not financial advice.
"""

from __future__ import annotations

import argparse
import datetime as _dt

MASTER_NUMBERS = (11, 22, 33)


def reduce_master(n: int) -> int:
    """Reduce ``n`` preserving Master Numbers 11/22/33.

    Mirrors the Pine ``f_reduceMaster`` exactly. The digit sum of a valid
    YYYYMMDD calendar date is small enough for two reduction steps.
    """
    r = int(n)
    if r > 33:
        r = (r // 10) + (r % 10)
    if r > 9 and r not in MASTER_NUMBERS:
        r = (r // 10) + (r % 10)
    return r


def date_digit_sum(year: int, month: int, day: int) -> int:
    """Sum every digit in a zero-padded YYYYMMDD date."""
    stamp = f"{int(year):04d}{int(month):02d}{int(day):02d}"
    return sum(int(digit) for digit in stamp)


def universal_day(year: int, month: int, day: int) -> int:
    """Universal Day number (1-9 or Master 11/22/33) for a calendar date."""
    return reduce_master(date_digit_sum(year, month, day))


def life_path(year: int, month: int, day: int) -> int:
    """Life Path number for a birthdate (Master Numbers preserved)."""
    return reduce_master(date_digit_sum(year, month, day))


def day_color(year: int, month: int, day: int) -> str:
    """Return 'Green', 'Red' or 'Neutral' for a calendar date."""
    u_day = universal_day(year, month, day)
    is_master = u_day in MASTER_NUMBERS
    is_red = u_day == 7
    is_green = is_master or (
        (u_day in (3, 8) or int(day) == 28) and not is_red
    )
    if is_green:
        return "Green"
    if is_red:
        return "Red"
    return "Neutral"


def is_lp3_resonance(year: int, month: int, day: int) -> bool:
    """True on Universal Day 3 (Life Path 3 resonance)."""
    return universal_day(year, month, day) == 3


def describe(year: int, month: int, day: int) -> dict:
    """Full GG33 description for a date (used by CLI + tests)."""
    u_day = universal_day(year, month, day)
    color = day_color(year, month, day)
    return {
        "date": f"{year:04d}-{month:02d}-{day:02d}",
        "date_digit_sum": date_digit_sum(year, month, day),
        "universal_day": u_day,
        "calendar_day": int(day),
        "color": color,
        "is_master": u_day in MASTER_NUMBERS,
        "is_lp3_resonance": u_day == 3,
        "strength": {
            "Green": "Full signal strength and priority",
            "Red": "Caution mode — muted labels, higher threshold",
            "Neutral": "Standard signal strength",
        }[color],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="GG33 Universal Day calculator")
    parser.add_argument("--date", help="Date as YYYY-MM-DD (default: today)")
    args = parser.parse_args()
    if args.date:
        y, m, d = (int(p) for p in args.date.split("-"))
    else:
        today = _dt.date.today()
        y, m, d = today.year, today.month, today.day
    info = describe(y, m, d)
    print(f"Date: {info['date']}")
    print(f"Date digit sum: {info['date_digit_sum']}")
    print(f"Universal Day: {info['universal_day']} — {info['color']}")
    print(f"Strength: {info['strength']}")
    print(f"LP3 resonance (Universal 3): {info['is_lp3_resonance']}")
    print("Life Path 3 process note: keep the read clean and the deal flow clear.")


if __name__ == "__main__":
    main()
