import unittest,tempfile
from pathlib import Path
from tools.lut import transform,write_lut
from tools.subtitles import shift_srt
from tools.proxy import command
class TestTools(unittest.TestCase):
    def test_identity(self):
        for a,b in zip(transform((.2,.4,.8),1,1),(.2,.4,.8)): self.assertAlmostEqual(a,b)
    def test_lut(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'a.cube'; write_lut(f,2); lines=f.read_text().splitlines(); self.assertEqual(len(lines),12); self.assertEqual(lines[-1],'1.000000 1.000000 1.000000')
    def test_subtitle(self):
        self.assertEqual(shift_srt('1\n00:00:00,100 --> 00:00:01,000\nHello\n',-200),'1\n00:00:00,000 --> 00:00:00,800\nHello\n')
    def test_proxy(self):
        self.assertIn('-n',command('a.mov','b.mp4'))
        with self.assertRaises(ValueError): command('a.mov','a.mov')
