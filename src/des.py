from __future__ import annotations

from .common import bits_to_hex, hex_to_bits, normalize_hex


IP = [
    58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7,
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28, 35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26, 33, 1, 41, 9, 49, 17, 57, 25,
]

PC1 = [
    57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18, 10, 2,
    59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36, 63, 55, 47, 39,
    31, 23, 15, 7, 62, 54, 46, 38, 30, 22, 14, 6, 61, 53, 45, 37,
    29, 21, 13, 5, 28, 20, 12, 4,
]

PC2 = [
    14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10, 23, 19, 12, 4,
    26, 8, 16, 7, 27, 20, 13, 2, 41, 52, 31, 37, 47, 55, 30, 40,
    51, 45, 33, 48, 44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32,
]

E = [
    32, 1, 2, 3, 4, 5, 4, 5, 6, 7, 8, 9, 8, 9, 10, 11,
    12, 13, 12, 13, 14, 15, 16, 17, 16, 17, 18, 19, 20, 21, 20, 21,
    22, 23, 24, 25, 24, 25, 26, 27, 28, 29, 28, 29, 30, 31, 32, 1,
]

P = [
    16, 7, 20, 21, 29, 12, 28, 17, 1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9, 19, 13, 30, 6, 22, 11, 4, 25,
]

SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

S_BOXES = [
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
    ],
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
    ],
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
    ],
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
    ],
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
    ],
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
    ],
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
    ],
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
    ],
]


def _permute(bits: list[int], table: list[int]) -> list[int]:
    return [bits[index - 1] for index in table]


def _left_rotate(bits: list[int], count: int) -> list[int]:
    return bits[count:] + bits[:count]


def _xor(left: list[int], right: list[int]) -> list[int]:
    return [a ^ b for a, b in zip(left, right)]


def _s_box_substitution(bits48: list[int]) -> tuple[list[int], list[dict[str, object]]]:
    output: list[int] = []
    chunks: list[dict[str, object]] = []
    for box_index in range(8):
        chunk = bits48[box_index * 6 : (box_index + 1) * 6]
        row = int(f"{chunk[0]}{chunk[-1]}", 2)
        column = int("".join(str(bit) for bit in chunk[1:5]), 2)
        value = S_BOXES[box_index][row][column]
        block = [int(bit) for bit in f"{value:04b}"]
        output.extend(block)
        chunks.append(
            {
                "box": box_index + 1,
                "input_bits": "".join(str(bit) for bit in chunk),
                "row": row,
                "column": column,
                "output_bits": "".join(str(bit) for bit in block),
                "output_hex": f"{value:X}",
            }
        )
    return output, chunks


def _generate_round_keys(key_hex: str) -> tuple[list[list[int]], list[dict[str, str]]]:
    key_bits = hex_to_bits(key_hex, 64)
    key56 = _permute(key_bits, PC1)
    left = key56[:28]
    right = key56[28:]
    round_keys: list[list[int]] = []
    key_trace: list[dict[str, str]] = []
    for round_index, shift in enumerate(SHIFTS, start=1):
        left = _left_rotate(left, shift)
        right = _left_rotate(right, shift)
        combined = left + right
        round_key = _permute(combined, PC2)
        round_keys.append(round_key)
        key_trace.append(
            {
                "round": str(round_index),
                "shift": str(shift),
                "c": bits_to_hex(left),
                "d": bits_to_hex(right),
                "round_key": bits_to_hex(round_key),
            }
        )
    return round_keys, key_trace


def _feistel(right: list[int], round_key: list[int]) -> dict[str, object]:
    expanded = _permute(right, E)
    mixed = _xor(expanded, round_key)
    substituted, sbox_trace = _s_box_substitution(mixed)
    permuted = _permute(substituted, P)
    return {
        "expanded": expanded,
        "mixed": mixed,
        "substituted": substituted,
        "permuted": permuted,
        "sbox_trace": sbox_trace,
    }


def run_des(mode: str, block_hex: str, key_hex: str) -> dict[str, object]:
    normalized_block = normalize_hex(block_hex, 16, "DES 数据块")
    normalized_key = normalize_hex(key_hex, 16, "DES 密钥")
    if mode not in {"encrypt", "decrypt"}:
        raise ValueError("DES 模式必须是 encrypt 或 decrypt")

    round_keys, key_schedule = _generate_round_keys(normalized_key)
    if mode == "decrypt":
        round_keys = list(reversed(round_keys))

    block_bits = hex_to_bits(normalized_block, 64)
    initial = _permute(block_bits, IP)
    left = initial[:32]
    right = initial[32:]
    rounds: list[dict[str, object]] = []

    for round_index, round_key in enumerate(round_keys, start=1):
        left_before = left[:]
        right_before = right[:]
        feistel = _feistel(right_before, round_key)
        left = right_before
        right = _xor(left_before, feistel["permuted"])
        rounds.append(
            {
                "round": round_index,
                "left_in": bits_to_hex(left_before),
                "right_in": bits_to_hex(right_before),
                "expanded_right": bits_to_hex(feistel["expanded"]),
                "round_key": bits_to_hex(round_key),
                "xor_with_key": bits_to_hex(feistel["mixed"]),
                "sbox_output": bits_to_hex(feistel["substituted"]),
                "p_output": bits_to_hex(feistel["permuted"]),
                "left_out": bits_to_hex(left),
                "right_out": bits_to_hex(right),
                "sboxes": feistel["sbox_trace"],
            }
        )

    pre_output = right + left
    final_bits = _permute(pre_output, FP)
    result_hex = bits_to_hex(final_bits)
    return {
        "algorithm": "DES",
        "mode": mode,
        "input": normalized_block,
        "key": normalized_key,
        "output": result_hex,
        "trace": {
            "initial_permutation": bits_to_hex(initial),
            "initial_left": bits_to_hex(initial[:32]),
            "initial_right": bits_to_hex(initial[32:]),
            "key_schedule": key_schedule,
            "rounds": rounds,
            "pre_output_swap": bits_to_hex(pre_output),
            "final_permutation": result_hex,
        },
    }
