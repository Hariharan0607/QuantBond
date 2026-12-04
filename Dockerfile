FROM python:3.11.11-slim
WORKDIR /app
COPY . .
RUN python -m pip install --no-cache-dir -r requirements.txt
RUN mkdir -p /app/output
CMD ["python", "-m", "src.main", "--input", "data/bonds.csv", "--output", "output/results.json"]
