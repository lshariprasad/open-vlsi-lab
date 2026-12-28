module tb;
    reg [3:0] binary;
    wire [3:0] encoded;
    reg [3:0] previous;
    reg [15:0] seen;
    integer i;
    gray dut(binary, encoded);
    initial begin
        seen = 0;
        previous = 8;
        for (i = 0; i < 16; i = i + 1) begin
            binary = i;
            #1;
            if ((^encoded === 1'bx) || seen[encoded])
                $fatal(1, "Unknown or duplicate at %d", i);
            if ({encoded[3], ^encoded[3:2], ^encoded[3:1], ^encoded} !== binary)
                $fatal(1, "Decode failed at %d", i);
            case (encoded ^ previous)
                1, 2, 4, 8: seen[encoded] = 1;
                default: $fatal(1, "Transition failed at %d", i);
            endcase
            previous = encoded;
        end
        $display("PASS: 16 codes, inverse decoding and cyclic adjacency");
        $finish;
    end
endmodule
