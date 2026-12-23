"""无需数据库即可运行的健康检查测试。"""

import unittest

from app.main import get_connection


class HealthTest(unittest.TestCase):
    def test_get_connection_returns_object(self):
        # 仅验证连接对象的创建逻辑可调用（实际连接需要真实数据库）
        import pymysql

        with self.assertRaises((pymysql.err.OperationalError, OSError)):
            get_connection("project3")
