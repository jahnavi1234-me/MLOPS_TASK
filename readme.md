MLOps Task – Signal Rate Computation
Project Overview

This project computes a signal metric from time-series cryptocurrency data (CSV with open, high, low, close, volume) and outputs performance metrics in JSON. The project is fully Dockerized, ensuring reproducibility across environments.

Features
Reads a CSV file with OHLCV data.
Validates required columns (open, high, low, close, volume).
Computes signal rate metric.
Logs progress and errors to run.log.
Produces metrics output in metrics.json.
Dockerized for easy deployment.
Requirements
Python dependencies
pandas
numpy
scikit-learn

Or install via:

pip install -r requirements.txt
Tools
Python 3.9+
Docker 29+ (for containerized runs)
Windows / Linux / MacOS compatible
Setup Instructions
Clone the repo:
git clone <your-repo-url>
cd mlops_task
Prepare the CSV input:
Ensure your CSV has the following columns:
timestamp, open, high, low, close, volume_btc, volume_usd
Example:
timestamp,open,high,low,close,volume_btc,volume_usd
2024-01-01 00:00:00,44910.83,45085.78,44910.83,45024.68,3.64,163927.55
...
Running Locally (Python)
Test your CSV columns:
python test.py

You should see:

Index(['timestamp', 'open', 'high', 'low', 'close', 'volume_btc', 'volume_usd'], dtype='object')
Run the pipeline:
python run.py --input data_fixed.csv --config config.yaml --output metrics.json --log-file run.log
Check results:
type metrics.json
type run.log
Running with Docker
Build the Docker image:
docker build -t mlops-task .
Run the container:
docker run --rm -v ${PWD}:/app mlops-task
The -v ${PWD}:/app flag ensures output files (metrics.json) are accessible on your host.
Check metrics:
type metrics.json
Notes
If you get 'close' column missing error → check your CSV formatting.
The Docker container automatically reads data_fixed.csv in /app.
Output

metrics.json contains:

{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4989,
    "latency_ms": 50,
    "seed": 42,
    "status": "success"
}

run.log contains job logs and errors.