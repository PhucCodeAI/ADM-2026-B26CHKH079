"""LAB 1: kiểm tra Spark local, DataFrame và tác vụ groupBy."""
import argparse
import json
import platform
from common import ROOT, spark_session, ensure_dirs
from pyspark.sql import functions as F


def main() -> None:
    parser = argparse.ArgumentParser(description="Lab 1 Spark smoke test")
    parser.add_argument("--groups", type=int, default=5, help="Số nhóm group_id (mặc định 5)")
    parser.add_argument("--rows", type=int, default=10000, help="Tổng số bản ghi (mặc định 10000)")
    parser.add_argument("--output", type=str, default="", help="Đường dẫn file JSON xuất ra (mặc định reports/lab1_environment.json)")
    parser.add_argument("--no-assert", action="store_true", help="Bỏ qua assert mặc định 5x2000")
    args = parser.parse_args()

    ensure_dirs()
    spark = spark_session("ADM-Lab1-Smoke")
    try:
        df = spark.range(0, args.rows).withColumn("group_id", (F.col("id") % args.groups))
        summary = [
            (int(r["group_id"]), int(r["count"]))
            for r in df.groupBy("group_id").count().orderBy("group_id").collect()
        ]
        result = {
            "spark_version": spark.version,
            "python": platform.python_version(),
            "master": spark.sparkContext.master,
            "rows": df.count(),
            "partitions": df.rdd.getNumPartitions(),
            "groups": summary,
        }
        outfile = (
            ROOT / args.output
            if args.output
            else ROOT / "reports" / "lab1_environment.json"
        )
        outfile.parent.mkdir(parents=True, exist_ok=True)
        outfile.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        if not args.no_assert and args.groups == 5 and args.rows == 10000:
            assert result["rows"] == 10000 and len(result["groups"]) == 5
            assert all(c == 2000 for _, c in result["groups"])
    finally:
        spark.stop()


if __name__ == "__main__":
    main()
