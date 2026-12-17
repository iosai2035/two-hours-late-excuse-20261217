# Two Hours Late, One Perfect Excuse

[![make.fun](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/iosai2035/two-hours-late-excuse-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/iosai2035/two-hours-late-excuse-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

> Coming now, sorry — two hours late because I dreamed I'd showered, commuted, nailed standup, and you'd approved my day off.

One short text to a boss after waking up two hours late: 20 words,
under the 25-word limit, and it still sounds like a text a real
person would fire off half-awake.

## Run

```bash
python3 main.py
```

Prints exactly one line: the chosen excuse.

## Why this line

The setup is a morning everyone has lived: dreaming the whole routine
so completely that waking up feels like being sent back to the start.
The list — showered, commuted, nailed standup — escalates like a real
morning already handled, which makes the final clause the twist:
dream-you approved the day off. It owns the lateness up front, promises
movement in the first two words, puts the surprising phrase last, and
spends no word on traffic, hostage beds, resigned alarms or time zones.

## How it works

`main.py` is a deterministic, standard-library-only excuse composer.
It scores a small pool of original candidates — the false morning, an
alarm absorbed into the dream, emails answered in sleep, an overnight
body update, plus a cliche decoy — on relatability, specificity and
twist placement. It rewards owning the two hours, promising movement,
landing well inside the word budget and ending on the reframing
phrase; it penalises cliche lanes hard enough to bury them. Any
candidate at or over 25 words scores negative infinity.

```bash
python3 main.py              # exactly one line: the excuse
python3 main.py --explain    # the excuse plus its scoring
python3 main.py --candidates # the whole pool, best first
```

No network, no secrets, no dependencies — just Python 3.
