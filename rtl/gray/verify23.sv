module verify(input [3:0] binary);
    wire [3:0] a, b;
    gray current(binary, a);
    gray following(binary + 4'd1, b);
    wire [3:0] delta = a ^ b;
    always @* begin
        assert(delta != 0 && (delta & (delta - 4'd1)) == 0);
        assert({a[3], ^a[3:2], ^a[3:1], ^a} == binary);
    end
endmodule
