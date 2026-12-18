"""LAB 1 Mở rộng E2: Kiểm chứng độc lập kết quả truy vấn bằng Python thuần (không dùng Spark)."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data/raw/hour.csv"
SPARK_E2_PATH = ROOT / "reports/lab1/e2_custom_query.json"
OUT_PATH = ROOT / "reports/lab1/e2_verify.json"


def main() -> None:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    spark_rows = {
        int(r["hr"]): r
        for r in json.loads(SPARK_E2_PATH.read_text(encoding="utf-8"))
    }

    target_hours = (18, 17, 7, 8)
    verified = {}
    for hr in target_hours:
        sub = [r for r in rows if int(r["workingday"]) == 1 and int(r["hr"]) == hr]
        n_rows = len(sub)
        avg_cnt = round(sum(int(r["cnt"]) for r in sub) / n_rows, 2)
        avg_registered = round(sum(int(r["registered"]) for r in sub) / n_rows, 2)
        sp = spark_rows[hr]
        exact_match = (
            n_rows == sp["n_rows"]
            and avg_cnt == sp["avg_cnt"]
            and avg_registered == sp["avg_registered"]
        )
        assert exact_match, f"Mismatch at hr={hr}: py={(n_rows, avg_cnt, avg_registered)} vs spark={sp}"
        verified[str(hr)] = {
            "n_rows": n_rows,
            "avg_cnt": avg_cnt,
            "avg_registered": avg_registered,
            "matches_spark": exact_match,
        }

    OUT_PATH.write_text(json.dumps(verified, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(verified, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
