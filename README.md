# Project3

Python + MySQL 示例项目，通过 Docker Compose 编排，CI/CD 流水线使用 GitHub Actions。

## 目录结构

```
project3/
├── Dockerfile          # 应用镜像
├── docker-compose.yml  # 编排应用 + MySQL 容器
├── .env.example        # 环境变量示例
├── .gitignore
├── .github/workflows/ci-cd.yml   # CI/CD 流水线
├── app/
│   ├── __init__.py
│   └── main.py         # 数据库连接与验证逻辑
├── tests/
│   ├── test_db.py      # 集成测试（需要真实 MySQL）
│   └── test_health.py  # 健康检查测试（无需数据库）
└── requirements.txt
```

## 本地运行

```bash
cp .env.example .env          # 按实际情况修改数据库连接信息
docker compose up -d
docker compose ps            # 查看容器集合
docker compose logs -f app
```

容器集合（`project3`）包含两个服务：

| 服务 | 镜像 | 说明 |
|------|------|------|
| `app` | 本地构建（`Dockerfile`） | 应用，端口 8000 |
| `db` | `mysql:8.0` | 数据库，端口 3306，自动执行 `init.sql` |

## 测试

```bash
# 无需数据库的健康检查测试
python -m unittest tests.test_health

# 需要 MySQL 的集成测试（本地 Docker 容器启动后）
export DB_HOST=127.0.0.1 DB_USER=root DB_PASSWORD=<你的密码>
python -m unittest tests.test_db
```

## CI/CD

- **CI**：每次 push / PR 时，跑 lint + 单元测试；集成测试在 `ubuntu-latest` 上启动一个 MySQL 服务容器执行。
- **CD**：仅 `main` 分支触发，从 [GitHub Secrets](https://github.com/mumaliu121/project3/settings/secrets_and_variables/actions) 读取 `PROJECT3`，执行构建与部署步骤。
