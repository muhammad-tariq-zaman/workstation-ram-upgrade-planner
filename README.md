# workstation-ram-upgrade-planner

Plan RAM upgrades for workstations from memory usage data: each row gives installed RAM, average and peak usage and free slots — peak usage of 85% or more means UPGRADE NOW, 70–84% means PLAN UPGRADE, below 70% is OK — and the recommended size is the smallest standard size (8/16/32/64/128 GB) that is both larger than the installed RAM and at least 25% above peak usage, with a note on whether modules must be replaced (no free slots) or can be added.

Sample input is included (sample.csv with five workstations, three needing an upgrade now).

## How to run

```sh
python3 main.py sample.csv
```

## Example output

```
WS-101: UPGRADE NOW - peak 7.6/8 GB (95.0%) - recommend 16 GB (replace modules: no free slots)
WS-104: UPGRADE NOW - peak 29.9/32 GB (93.4%) - recommend 64 GB (replace modules: no free slots)
WS-105: UPGRADE NOW - peak 14.9/16 GB (93.1%) - recommend 32 GB (add a module: 1 free slot(s))
WS-102: PLAN UPGRADE - peak 12.0/16 GB (75.0%) - recommend 32 GB (add a module: 2 free slot(s))
WS-103: OK - peak 4.1/8 GB (51.2%)
3 upgrade now, 1 plan upgrade, 1 ok out of 5 workstation(s).
```

Standard library only. Run the tests with `python3 -m unittest discover`.
