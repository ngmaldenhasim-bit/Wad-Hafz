# test_calculator.py

import unittest
from unittest.mock import patch
import io

from calculator import run_calculator


class TestInteractiveCalculator(unittest.TestCase):
    def run_with_inputs(self, inputs):
        fake_out = io.StringIO()
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new=fake_out):
            run_calculator()
        return fake_out.getvalue()

    def test_add(self):
        out = self.run_with_inputs(["+", "2", "3", "q"])
        print("\n[ADD TEST OUTPUT]\n" + out)
        self.assertIn("النتيجة: 5.0", out)

    def test_sub(self):
        out = self.run_with_inputs(["-", "10", "4", "q"])
        print("\n[SUB TEST OUTPUT]\n" + out)
        self.assertIn("النتيجة: 6.0", out)

    def test_mul(self):
        out = self.run_with_inputs(["*", "6", "7", "q"])
        print("\n[MUL TEST OUTPUT]\n" + out)
        self.assertIn("النتيجة: 42.0", out)

    def test_div(self):
        out = self.run_with_inputs(["/", "8", "2", "q"])
        print("\n[DIV TEST OUTPUT]\n" + out)
        self.assertIn("النتيجة: 4.0", out)

    def test_div_by_zero(self):
        out = self.run_with_inputs(["/", "10", "0", "q"])
        print("\n[DIV BY ZERO TEST OUTPUT]\n" + out)
        self.assertIn("لا يمكن القسمة على صفر", out)

    def test_invalid_operation(self):
        out = self.run_with_inputs(["%", "q"])
        print("\n[INVALID OP TEST OUTPUT]\n" + out)
        self.assertIn("عملية غير صحيحة", out)

    def test_invalid_number(self):
        out = self.run_with_inputs(["+", "abc", "5", "q"])
        print("\n[INVALID NUMBER TEST OUTPUT]\n" + out)
        self.assertIn("إدخال غير صالح", out)


if __name__ == "__main__":
    unittest.main(verbosity=2)
