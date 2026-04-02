FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install flask flask-cors && apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

CMD ["python", "app.py"]
