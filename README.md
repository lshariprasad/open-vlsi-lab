# open-vlsi-lab
Reproducible RTL simulations and formal verification with open-source VLSI tools

## Four-bit Gray code

Run `python verify_gray.py` to check the reference sequence. Follow the
[RTL simulation](rtl/gray/README.md) and [formal proof](rtl/gray/FORMAL.md)
to verify the hardware implementation. See [lab state](STATE.md) for progress.


### Reading the sequence

The transition from binary 7 to 8 flips all four binary bits. The corresponding
Gray words are 0100 and 1100, so only the high bit changes. To decode, XOR
the Gray word with copies shifted right by one, two and three positions.
The Python check verifies this inverse for every four-bit input.

The example transition is also checked by [the Python test](verify_gray.py).

## Check a voltage transfer curve before extraction

Run `python vtc_check.py sweep.csv` on a UTF-8 comma-separated file with
a header and finite numeric samples. The checker reads without modifying the file.
It ignores case and surrounding whitespace when comparing labels.

[Issue 17](https://github.com/lshariprasad/VLSI_PREPATION/issues/17)
shows why two columns named V(qb) can mix samples from different sweep points.
If the check reports a duplicate, inspect the simulator export and identify
each node before exporting again. The checker cannot infer signal identities
or verify physical measurements.

| Input | Expected result |
| --- | --- |
| Two V(qb) columns | Reject before reading samples |
| VSW, V(qb), V(q) with two complete numeric rows | Accept both rows |
| Missing field or nonfinite number | Reject with line number |

Run `python -B -m unittest -v test_vtc` to reproduce the synthetic tests.
