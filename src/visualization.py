from __future__ import annotations

from html import escape

from .common import chunk_string


def bit_blocks_html(title: str, bit_string: str, chunk: int = 4) -> str:
    blocks = chunk_string(bit_string, chunk)
    cells = "".join(
        f"<span style='display:inline-block;padding:4px 6px;margin:2px;"
        f"border-radius:6px;background:#eef3ff;border:1px solid #cad7ff;"
        f"font-family:monospace'>{escape(block)}</span>"
        for block in blocks
    )
    return f"<div><strong>{escape(title)}</strong><div style='margin-top:6px'>{cells}</div></div>"


def hex_blocks_html(title: str, hex_string: str, chunk: int = 2) -> str:
    blocks = chunk_string(hex_string, chunk)
    cells = "".join(
        f"<span style='display:inline-block;padding:5px 7px;margin:2px;"
        f"border-radius:6px;background:#fff7e8;border:1px solid #ffd18a;"
        f"font-family:monospace'>{escape(block)}</span>"
        for block in blocks
    )
    return f"<div><strong>{escape(title)}</strong><div style='margin-top:6px'>{cells}</div></div>"


def matrix_html(title: str, matrix: list[list[str]]) -> str:
    rows = []
    for row in matrix:
        cols = "".join(
            f"<td style='padding:8px 10px;border:1px solid #d5dce8;"
            f"text-align:center;font-family:monospace'>{escape(value)}</td>"
            for value in row
        )
        rows.append(f"<tr>{cols}</tr>")
    table = "".join(rows)
    return (
        f"<div><strong>{escape(title)}</strong>"
        "<table style='margin-top:6px;border-collapse:collapse;background:#f8fbff'>"
        f"{table}</table></div>"
    )
