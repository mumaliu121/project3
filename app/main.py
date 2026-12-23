"""数据库连接与验证逻辑。

通过环境变量（或 .env 文件）配置连接信息，提供
`get_connection()` / `ping()` / `init_db()` 供应用与测试调用。
"""

import os

import pymysql
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "project3")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")


def get_connection(database: str | None = None) -> pymysql.connections.Connection:
    """创建一个新的 MySQL 连接。

    database 为 None 时连接默认库（用于初始化库本身）。
    """
    return pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=database,
        charset="utf8mb4",
        autocommit=True,
    )


def init_db() -> None:
    """确保目标数据库存在并建表（幂等）。"""
    conn = get_connection(database=None)
    try:
        with conn.cursor() as cur:
            cur.execute(
                f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` "
                "DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
            cur.execute(f"USE `{DB_NAME}`")
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS ping (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    note VARCHAR(128) NOT NULL,
                    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
    finally:
        conn.close()


def ping() -> int:
    """写入一条记录并返回其 id，验证连接全链路可用。"""
    conn = get_connection(DB_NAME)
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO ping (note) VALUES (%s)", ("hello",))
            return int(cur.lastrowid)
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    row_id = ping()
    print(f"[OK] MySQL 连接成功，写入 ping#{row_id}")
