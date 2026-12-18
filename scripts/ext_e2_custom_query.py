"""LAB 1 Mở rộng E2: Truy vấn tự thiết kế với filter, groupBy/agg và orderBy."""
import json
from pyspark.sql import functions as F
from common import ROOT, spark_session

spark = spark_session("Lab1-E2-CustomQuery")
try:
    df = spark.read.csv(
        str(ROOT / "data/raw/hour.csv"),
        header=True,
        inferSchema=True,
    )
    agg_df = (
        df.filter(F.col("workingday") == 1)
        .groupBy("hr")
        .agg(
            F.count("*").alias("n_rows"),
            F.round(F.avg("cnt"), 2).alias("avg_cnt"),
            F.round(F.avg("registered"), 2).alias("avg_registered"),
        )
        .orderBy(F.desc("avg_cnt"))
    )
    agg_df.show(24, truncate=False)
    rows = [r.asDict() for r in agg_df.collect()]
    out = ROOT / "reports/lab1/e2_custom_query.json"
    out.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
finally:
    spark.stop()
