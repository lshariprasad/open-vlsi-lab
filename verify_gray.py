codes = [n ^ (n >> 1) for n in range(16)]
if len(set(codes)) != 16:
    raise ValueError("Duplicate code")
for index, code in enumerate(codes):
    if (code ^ codes[index - 1]).bit_count() != 1:
        raise ValueError(index)
print("PASS: 16 unique codes and 16 cyclic transitions")


# Recover binary by accumulating shifted Gray words.
for expected, gray in enumerate(codes):
    decoded = 0
    for shift in range(4):
        decoded ^= gray >> shift
    if decoded != expected:
        raise ValueError((expected, gray, decoded))
print("PASS: 16 inverse decodings")

if codes[7:9] != [0b0100, 0b1100]:
    raise ValueError("README transition mismatch")
