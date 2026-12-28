codes = [n ^ (n >> 1) for n in range(16)]
if len(set(codes)) != 16:
    raise ValueError("Duplicate code")
for index, code in enumerate(codes):
    if (code ^ codes[index - 1]).bit_count() != 1:
        raise ValueError(index)
print("PASS: 16 unique codes and 16 cyclic transitions")
