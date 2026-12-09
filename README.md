# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sandytaztaz-hue/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/sandytaztaz-hue/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

The fastest exact single-source shortest-path solver for the Shortest Path Blitz bounty: one Dijkstra run per distinct query source, never one per query. Edges are packed into single integers and stored as flat per-node lists, distances live in generation-stamped arrays so a new source costs O(1) setup, each search stops the moment its last distinct target is settled, repeated (source, target) pairs are answered once, and graphs whose largest weight is 0, 1 or 2 switch to Dial's bucket algorithm with no heap at all. All arithmetic is exact integers — answers past 2**53 stay exact. Python 3.13, standard library only.

## Run it

```sh
python3 main.py
```

The program reads the single case file in `/input/<id>.in` and writes one answer per query line to `/output/<id>.out` (`-1` when the target is unreachable, `0` when source equals target). Standard input and output are not used.

Local check on the kit's public examples (all four pass, practice test ≈ 0.14 s wall including interpreter start on a 1-CPU VM):

```sh
cp kit/examples/input/p1-practice.in /input/
python3 main.py
diff /output/p1-practice.out kit/examples/reference/p1-practice.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=6sv3wnda&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
