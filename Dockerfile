FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app/src ./src
EXPOSE 8080

RUN useradd app
USER app

CMD ["python", "./src/app.py"]