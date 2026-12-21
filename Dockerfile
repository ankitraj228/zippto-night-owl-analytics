FROM python:3.13-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends curl
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py analysis.py ./
COPY sql sql
COPY src src
COPY reports/*.csv reports/
COPY .streamlit/config.toml .streamlit/config.toml
EXPOSE 8501
CMD ["streamlit","run","app.py","--server.address=0.0.0.0"]
