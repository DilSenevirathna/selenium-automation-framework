FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Tests expect a Selenium Grid; REMOTE_URL is provided by docker-compose
ENV HEADLESS=true
ENTRYPOINT ["pytest"]
CMD ["-n", "4", "--reruns", "1"]
