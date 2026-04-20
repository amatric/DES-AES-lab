from __future__ import annotations

import unittest

from src.aes import run_aes
from src.des import run_des


class DESTestCase(unittest.TestCase):
    def test_des_encrypt_vector(self) -> None:
        result = run_des("encrypt", "0123456789ABCDEF", "133457799BBCDFF1")
        self.assertEqual(result["output"], "85E813540F0AB405")
        self.assertEqual(len(result["trace"]["rounds"]), 16)

    def test_des_decrypt_vector(self) -> None:
        result = run_des("decrypt", "85E813540F0AB405", "133457799BBCDFF1")
        self.assertEqual(result["output"], "0123456789ABCDEF")

    def test_des_invalid_length(self) -> None:
        with self.assertRaisesRegex(ValueError, "长度必须是 16"):
            run_des("encrypt", "1234", "133457799BBCDFF1")


class AESTestCase(unittest.TestCase):
    def test_aes_encrypt_vector(self) -> None:
        result = run_aes("encrypt", "00112233445566778899AABBCCDDEEFF", "000102030405060708090A0B0C0D0E0F")
        self.assertEqual(result["output"], "69C4E0D86A7B0430D8CDB78070B4C55A")
        self.assertEqual(len(result["trace"]["rounds"]), 11)

    def test_aes_decrypt_vector(self) -> None:
        result = run_aes("decrypt", "69C4E0D86A7B0430D8CDB78070B4C55A", "000102030405060708090A0B0C0D0E0F")
        self.assertEqual(result["output"], "00112233445566778899AABBCCDDEEFF")

    def test_aes_invalid_chars(self) -> None:
        with self.assertRaisesRegex(ValueError, "十六进制字符"):
            run_aes("encrypt", "GG112233445566778899AABBCCDDEEFF", "000102030405060708090A0B0C0D0E0F")


if __name__ == "__main__":
    unittest.main()
