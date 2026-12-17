FROM python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_runner.py .
COPY batch_calculator.py .
COPY data/ .
COPY data/normal.csv .
COPY data/mixed.csv .
COPY results.csv .
COPY mixed-results.csv .
CMD ["python", "batch_runner.py", "data/normal.csv", "results.csv"]
##CMD ["python", "batch_runner.py", "data/mixed.csv", "mixed-results.csv"]
