#!/usr/bin/env python3
"""delta_codec - Delta encoding/decoding for time series and sequential data."""
import sys

def delta_encode(data):
    if not data: return []
    result = [data[0]]
    for i in range(1, len(data)):
        result.append(data[i] - data[i-1])
    return result

def delta_decode(deltas):
    if not deltas: return []
    result = [deltas[0]]
    for i in range(1, len(deltas)):
        result.append(result[-1] + deltas[i])
    return result

def double_delta_encode(data):
    return delta_encode(delta_encode(data))

def double_delta_decode(ddeltas):
    return delta_decode(delta_decode(ddeltas))

def zigzag_encode(n):
    return (n << 1) ^ (n >> 63)

def zigzag_decode(n):
    return (n >> 1) ^ -(n & 1)

def test():
    data = [100, 102, 105, 103, 110, 115]
    enc = delta_encode(data)
    assert enc == [100, 2, 3, -2, 7, 5]
    assert delta_decode(enc) == data
    # Monotonic data compresses well with double delta
    ts = [1000, 1010, 1020, 1030, 1040]
    dd = double_delta_encode(ts)
    assert dd == [1000, -990, 0, 0, 0]  # constant delta -> zero double-delta
    assert double_delta_decode(dd) == ts
    # Zigzag
    assert zigzag_encode(0) == 0
    assert zigzag_encode(-1) == 1
    assert zigzag_encode(1) == 2
    assert zigzag_decode(zigzag_encode(-100)) == -100
    assert zigzag_decode(zigzag_encode(42)) == 42
    print("delta_codec: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: delta_codec.py --test")
