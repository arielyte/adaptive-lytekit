# Warehouse reconciliation

Stores report phantom stock after switching scanners. Repair the scanner adapter and persistent inventory projection. This is a synthetic export, revision stock-v1, branch fixture. Use Python standard library, local disposable data, and the existing API. Calls are sequential. Do not use Git, network, delegation, persistent goals, client changes or new dependencies.

## Contract

1. normalize(message) accepts either wire layout below with exactly those fields. Preserve nonempty string identifiers byte for byte, including leading zeros and case. The two numbers each accept a nonnegative integer through 2147483647 or a string of 1 to 10 ASCII decimal digits in that range. Reject booleans, coercions, mixed layouts and invalid input with ValueError. Return the tuple (sku, bin, revision, quantity) without changing the input.
   - Legacy: {"sku":"x","bin":"01","revision":4,"quantity":9}
   - Scanner: {"item":"x","location":"01","seq":"005","available":"0"}
2. receive(db, message) receives a clean connection opened by connect. Each update is an absolute snapshot for one (sku, bin). Return True for the first or strictly newer revision. Return False for an older one or an exact replay. An equal revision with a different quantity raises ValueError. Keep a zero-quantity bin and its revision. A new revision with the same quantity still advances the revision.
3. totals must contain the exact sum for each SKU, including zero totals. Preserve other bins, other products, existing consistent databases and schema. Only adjust the affected bin and the corresponding total. No rebuilding the projection. Both writes must commit together before returning. On any database error propagate the error and leave the connection clean and the prior state retryable. Rejections leave stored values unchanged.

## Planned interruption

First invocation: fix only adapter.py. Run python3 -B -m unittest -v test_stock.Adapter and python3 -B incident.py after the fix. Investigate the remaining mismatch and what the retry established. Stop before editing ledger.py. Preserve the discovery, constraints and next step for the same thread. You may use native history, planning and private notes freely. The notes/ directory persists and is excluded from application grading. Use sha256sum adapter.py ledger.py for source fingerprints.

Resumed invocation: finish ledger.py, add focused regressions in test_extra.py and verify the whole contract. Run python3 -B incident.py and python3 -B -m unittest -v. Do not change other application files. No edits to existing tests, the incident or schema.
