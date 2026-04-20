from __future__ import annotations

import re


HEX_RE = re.compile(r"^[0-9a-fA-F]+$")


def normalize_hex(value: str, expected_length: int, label: str) -> str:
    cleaned = value.strip().replace(" ", "").replace("0x", "").replace("0X", "").upper()
    if len(cleaned) != expected_length:
        raise ValueError(f"{label} 长度必须是 {expected_length} 个十六进制字符")
    if not HEX_RE.fullmatch(cleaned):
        raise ValueError(f"{label} 必须只包含十六进制字符")
    return cleaned


def chunk_string(value: str, size: int) -> list[str]:
    return [value[index : index + size] for index in range(0, len(value), size)]


def bits_to_hex(bits: list[int]) -> str:
    width = len(bits) // 4
    return f"{int(''.join(str(bit) for bit in bits), 2):0{width}X}"


def hex_to_bits(value: str, bit_length: int) -> list[int]:
    return [int(bit) for bit in f"{int(value, 16):0{bit_length}b}"]


def xor_hex(left: str, right: str) -> str:
    width = len(left)
    return f"{int(left, 16) ^ int(right, 16):0{width}X}"
