import io
import unittest

from check import validate

HEADER = "program,version,mac,macOS,minus196,graphics,result,observation\n"
ROW = 'Example,1.0,Mac mini M2,15.2,0.2.3,DXMT,Partial,"Opens, then stops."\n'


class TableTests(unittest.TestCase):
    def test_compare_graphics(self):
        self.assertEqual(validate(io.StringIO(HEADER + ROW + ROW.replace("DXMT", "DXVK"))), 2)

    def test_bad_rows(self):
        for body in ("", ROW + ROW.lower().replace("dxmt", "DXMT").replace("partial", "Partial"),
                     ROW.replace("Example", "=1+2"), ROW.replace("DXMT", "Other"),
                     ROW.replace("15.2", ""), ROW.replace('"', ""), ROW.replace("Partial", "Maybe"),
                     ROW.replace("then", "\nthen"), ROW.replace("0.2.3", "current")):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate(io.StringIO(HEADER + body))

    def test_bad_header(self):
        with self.assertRaises(ValueError):
            validate(io.StringIO(ROW))
