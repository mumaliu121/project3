# 基础镜像可用 PYTHON_IMAGE 环境变量覆盖（本机已缓存 python:3.11-slim，
# 离线/被墙环境跑起来更快；CI 上走官方 registry 也兼容）
ARG PYTHON_IMAGE=python:3.11-slim
FROM ${PYTHON_IMAGE}

WORKDIR /srv/app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# 数据库连接通过环境变量注入（见 .env.example）
ENV DB_HOST=127.0.0.1 DB_PORT=3306 DB_NAME=project3 DB_USER=root DB_PASSWORD= \
    FLASK_PORT=8000

EXPOSE 8000

CMD ["python", "-m", "app.main"]
