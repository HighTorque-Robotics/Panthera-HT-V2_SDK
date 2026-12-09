"""离线验证 GUI 配置读取；不导入 Qt，也不连接硬件。"""
import ast
from functools import lru_cache
import math
from pathlib import Path
import tempfile
import unittest

import yaml


SOURCE = Path(__file__).resolve().parents[1] / '5_trajectory_gui.py'
TREE = ast.parse(SOURCE.read_text())
FUNCTION = next(node for node in TREE.body
                if isinstance(node, ast.FunctionDef) and node.name == 'load_transition_limits')
SCALE = next(node.value.value for node in TREE.body
             if isinstance(node, ast.Assign)
             and any(isinstance(target, ast.Name) and target.id == 'TRANSITION_LIMIT_SCALE'
                     for target in node.targets))
NAMESPACE = dict(lru_cache=lru_cache, math=math, Path=Path, TRANSITION_LIMIT_SCALE=SCALE)
exec(compile(ast.Module(body=[FUNCTION], type_ignores=[]), str(SOURCE), 'exec'), NAMESPACE)
load_limits = NAMESPACE['load_transition_limits']


class TransitionConfigTests(unittest.TestCase):
    def load(self, fields):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'robot.yaml'
            path.write_text(yaml.safe_dump({'robot': {'velocity_limits': [3.0]*6, **fields}}))
            return load_limits(str(path), path.stat().st_mtime_ns)

    def test_current_acceleration_field(self):
        self.assertEqual(self.load({'acceleration': [10.0]*6})[1], (10.0*SCALE,)*6)

    def test_legacy_limits_take_precedence(self):
        for fields in ({'acceleration_limits': [2.0]*6},
                       {'acceleration_limits': [2.0]*6, 'acceleration': [10.0]*6}):
            self.assertEqual(self.load(fields)[1], (2.0*SCALE,)*6)

    def test_invalid_acceleration_is_rejected(self):
        for values in ([1.0]*5, [0.0]*6, [-1.0]*6, [float('nan')]*6):
            with self.subTest(values=values), self.assertRaises(ValueError):
                self.load({'acceleration': values})

    def test_repository_configs(self):
        for name in ('Follower.yaml', 'Leader.yaml'):
            path = SOURCE.parents[1] / 'robot_param' / name
            values = load_limits(str(path), path.stat().st_mtime_ns)
            self.assertEqual(len(values[0]), 6)
            self.assertEqual(len(values[1]), 6)


if __name__ == '__main__':
    unittest.main()
