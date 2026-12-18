# Fold Gap Planner

Plan chronological train/test splits for forecasting and time-series experiments. The CLI emits deterministic JSON with the group ranges to train on, leave unused, and evaluate on. It does not read data, require packages, or send anything over the network.

## Example

Requires Python 3.8 or later.

```sh
python3 fold_gap.py --groups 13 --train 4 --test 3 --gap 1
```

The first fold trains on groups `[0, 4)`, leaves `[4, 5)` unused, and tests on `[5, 8)`. The second extends training to `[0, 7)` and tests on `[8, 11)`. Intervals are zero-based and half-open. A fold that cannot fit a full test block is omitted.

- Sort the distinct timestamps or other ordered evaluation units first; assign each its group index and keep all observations with the same timestamp in the same group.
- Use `--window sliding` to retain a fixed-length training window. The default is expanding.
- The default stride equals the test size. Set `--step` explicitly if overlapping test blocks or additional separation are useful.
- Choose a gap based on feature availability and label horizon, and fit preprocessing inside each training fold. The planner enforces index separation, not all leakage controls. A group count is not a duration when timestamps are irregular.

## Tests

```sh
python3 -m unittest -v
```

This is a small standalone AI-assisted portfolio prototype. Tests use synthetic index ranges; no personal data, external code, or third-party assets are bundled. No reuse license is specified.
