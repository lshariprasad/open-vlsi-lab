module gray(input wire [3:0] binary, output wire [3:0] encoded);
    assign encoded = binary ^ (binary >> 1);
endmodule
