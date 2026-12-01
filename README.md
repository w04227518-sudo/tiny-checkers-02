# tiny-checkers-02

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/w04227518-sudo/tiny-checkers-02/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/w04227518-sudo/tiny-checkers-02/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,082 bytes of Python 3.13 stdlib: negamax alpha-beta with a transposition table, capture-only quiescence and a fixed 20,000-node budget, so every search is deterministic and replayable. Practice trial Elo 1124, well above the house baseline (~820).

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:18200 MAKEFUN_TRIAL_SEED=<hex> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=r/d5a50dzy&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
