# Gray encoder proof

Run from rtl/gray with Yosys 0.33.

```sh
yosys -p 'read_verilog -formal -sv gray.v verify23.sv; prep -top verify -flatten; sat -verify -prove-asserts'
```

| Property | SAT result |
|---|---|
| Decode recovers every input | PASS |
| One bit changes including wraparound | PASS |

[Proof log excerpt](proof23.log)
