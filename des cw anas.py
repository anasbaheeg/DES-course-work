def _int_to_bitlist(x, bits):
    return [(x >> (bits - 1 - i)) & 1 for i in range(bits)]


def _bitlist_to_int(bits):
    val = 0
    for b in bits:
        val = (val << 1) | (b&1)
        return val
    

    