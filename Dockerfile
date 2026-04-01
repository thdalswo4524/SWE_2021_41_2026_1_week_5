FROM ubuntu:latest

RUN apt-get update && apt-get install -y python3 && apt-get clean

COPY . /app

CMD ["python3", "/app/bind_mount/ishappy.py"]
