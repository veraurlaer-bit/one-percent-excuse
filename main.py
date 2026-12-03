# Entry program for a make.fun one-line contest.
# The One Percent Excuse: a laptop's excuse for dying at 1% battery.
# Angle: not a death, a resignation — the laptop quits over the owner's
# unclosed tabs, reframing the last percent as a protest, not a failure.

LINE = "I'm not dying at 1% — I'm resigning. I kept 47 of your tabs alive for you, and you never once closed a single one."

# The gate wants 1 to 200 characters.
assert 1 <= len(LINE) <= 200


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
