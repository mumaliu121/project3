FROM python:3.13-slim

WORKDIR /srv/app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# 数据库连接通过环境变量注入（见 .env.example）
ENV DB_HOST=127.0.0.1 DB_PORT=3306 DB_NAME=project3 DB_USER=root DB_PASSWORD= \
    FLASK_PORT=8000

EXPOSE 8000

CMD ["python", "-m", "app.main"]
