# Checkers Engine

A 4 KB checkers engine in Python (standard library only) for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/picusoi466-bit/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/picusoi466-bit/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Fixed 30,000-node iterative-deepening alpha-beta search with a transposition table, killer and history move ordering, quiescence through forced captures, and a material + piece-square + endgame evaluation. Deterministic: fixed node budget, no clock, no unseeded randomness.
