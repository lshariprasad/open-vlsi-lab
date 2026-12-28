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
