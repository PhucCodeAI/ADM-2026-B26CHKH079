"""LAB 1 Mở rộng E1: So sánh song song Spark local[1] vs local[2]."""
import json
import platform
import statistics
import time
from pyspark.sql import SparkSession
from common import ROOT


def run_bench(master: str, runs: int = 4) -> dict:
    spark = (
        SparkSession.builder.master(master)
        .appName(f"Lab1-E1-{master}")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.driver.memory", "2g")
        .getOrCreate()
    )
    durations_after_warmup = []
    partitions = None
    try:
        df = spark.read.csv(
            str(ROOT / "data/raw/hour.csv"),
            header=True,
            inferSchema=True,
        )
        partitions = df.rdd.getNumPartitions()
        for i in range(runs):
            t0 = time.perf_counter()
            _ = df.groupBy("workingday", "hr").avg("cnt").collect()
            dt = time.perf_counter() - t0
            if i > 0:
                durations_after_warmup.append(round(dt, 4))
    finally:
        spark.stop()
    return {
        "master": master,
        "partitions": partitions,
        "runs_sec": durations_after_warmup,
        "median_sec": round(statistics.median(durations_after_warmup), 4),
    }


def main():
    results = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "benchmarks": [run_bench("local[1]"), run_bench("local[2]")],
    }
    out = ROOT / "reports/lab1/e1_local_scaling.json"
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
