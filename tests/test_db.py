"""集成测试：需要可访问的 MySQL 实例（CI 中由 service 容器提供）。

运行前设置环境变量 DB_HOST / DB_PORT / DB_NAME / DB_USER / DB_PASSWORD。
"""

import os
import unittest

import app.main as m


class DbIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        m.init_db()

    def test_ping_inserts_row(self):
        row_id = m.ping()
        self.assertIsInstance(row_id, int)
        self.assertGreater(row_id, 0)

    def test_table_exists(self):
        conn = m.get_connection(m.DB_NAME)
        try:
            with conn.cursor() as cur:
                cur.execute("SHOW TABLES LIKE 'ping'")
                self.assertTrue(cur.fetchone())
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
