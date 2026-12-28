# Four-bit binary to Gray encoder

Each bit XORs adjacent binary digits. The high bit passes through.
Run from this directory with `iverilog -g2012 -s tb -o sim gray.v tb.sv && vvp sim`.

| Check | Result |
| --- | --- |
| All inputs, inverse decode, unique outputs and wraparound | PASS |

[Simulator output](simulation.log)
