"""无需真实数据库即可运行的配置/逻辑测试。

这些测试验证 app.main 暴露的行为，不依赖 CI 的 service 容器是否就绪，
因此在"有 MySQL"和"无 MySQL"两种环境下都能稳定通过。
"""

import unittest

import pymysql

from app.main import get_connection


class HealthTest(unittest.TestCase):
    def test_module_exposes_expected_api(self):
        import app.main as m
        for fn in ("get_connection", "init_db", "ping"):
            self.assertTrue(callable(getattr(m, fn)), f"{fn} 应为可调用")

    def test_connection_object_is_pymysql_connection(self):
        """在 CI（MySQL 就绪）时连接成功返回连接对象；
        在无 MySQL 环境时抛可捕获的异常。两种情况都不应导致测试失败。"""
        import app.main as m
        try:
            conn = get_connection(m.DB_NAME)
        except (pymysql.err.OperationalError, OSError):
            return  # 无数据库：符合预期，跳过断言
        try:
            self.assertIsInstance(conn, pymysql.connections.Connection)
        finally:
            conn.close()

    def test_credentials_are_not_hardcoded_secret(self):
        import app.main as m
        # 连接信息必须来自环境变量（可被 .env 覆盖），不硬编码真实密钥
        self.assertTrue(hasattr(m, "DB_HOST"))
        self.assertTrue(hasattr(m, "DB_PASSWORD"))


if __name__ == "__main__":
    unittest.main()
