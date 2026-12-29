"""R34 单 DAT 构建器的页差分测试，使用合成数据。"""
from pathlib import Path
import struct
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from build_r34 import PAGE, apply_delta


class DeltaTests(unittest.TestCase):
    """检查页移动、异或及写入边界。"""

    def test_original_source(self):
        """交换两页时始终从未修改的输入读取，第三页保持原样。"""
        a, b, c = (bytes([n]) * PAGE for n in (1, 2, 3))
        rows = struct.pack('<II', 0, PAGE) + a + struct.pack('<II', PAGE, 0) + bytes(PAGE)
        self.assertEqual(apply_delta(a + b + c, rows), c + a + c)

    def test_page_layout(self):
        """拒绝未对齐、重复、倒序及越界页。"""
        source = bytes(2 * PAGE)
        for offsets in [[(1, 0)], [(0, 0), (0, 0)], [(PAGE, 0), (0, 0)],
                        [(2 * PAGE, 0)], [(0, PAGE + 1)]]:
            with self.subTest(offsets=offsets), self.assertRaises(ValueError):
                rows = b''.join(struct.pack('<II', *pair) + bytes(PAGE) for pair in offsets)
                apply_delta(source, rows)
