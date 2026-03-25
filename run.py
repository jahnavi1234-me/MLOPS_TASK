import argparse
import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import sys
import os

def setup_logging(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def load_config(config_path):
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    for key in ["seed", "window", "version"]:
        if key not in config:
            raise ValueError(f"Missing '{key}' in config")
    return config

def load_data(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"{input_path} not found")
    df = pd.read_csv(input_path)
    if df.empty:
        raise ValueError("Input CSV is empty")
    if 'close' not in df.columns:
        raise ValueError("'close' column missing in CSV")
    return df

def compute_signal(df, window):
    df['rolling_mean'] = df['close'].rolling(window).mean()
    df['signal'] = (df['close'] > df['rolling_mean']).astype(int)
    return df

def main():
    start_time = time.time()
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    parser.add_argument('--config', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--log-file', required=True)
    args = parser.parse_args()

    setup_logging(args.log_file)
    logging.info("Job started")

    try:
        config = load_config(args.config)
        logging.info(f"Config loaded: {config}")

        np.random.seed(config['seed'])

        df = load_data(args.input)
        logging.info(f"Data loaded: {len(df)} rows")

        df = compute_signal(df, config['window'])
        logging.info("Signal computed")

        signal_rate = df['signal'].mean()
        rows_processed = len(df)
        latency_ms = int((time.time() - start_time)*1000)

        metrics = {
            "version": config['version'],
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(float(signal_rate), 4),
            "latency_ms": latency_ms,
            "seed": config['seed'],
            "status": "success"
        }

        with open(args.output, 'w') as f:
            json.dump(metrics, f, indent=4)
        logging.info(f"Metrics written: {metrics}")

    except Exception as e:
        logging.exception("Error during job")
        metrics = {
            "version": config.get('version', "v1"),
            "status": "error",
            "error_message": str(e)
        }
        with open(args.output, 'w') as f:
            json.dump(metrics, f, indent=4)
        sys.exit(1)

    logging.info("Job finished successfully")

if __name__ == "__main__":
    main()