# ADM-2026-B26CHKH079 — Master PTIT Advanced Data Mining

Kho mã nguồn xuyên suốt 4 Lab thực hành Apache Spark local (không cloud, không GPU).

## Lab 01 — Thiết lập Spark Local & Khảo sát dữ liệu
- **Môi trường thực nghiệm:** Ubuntu 24.04.5 LTS (`Linux-7.0.0-44-generic-x86_64`), CPU Intel Core i5-10400 @ 2.90GHz (6 nhân / 12 luồng), RAM 15 GiB (~16 GB), OpenJDK 17.0.21.1 (`JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64`), Python 3.11.18, PySpark 3.5.10 (`local[2]`).
- **Nguồn dữ liệu:** Synthetic `data/raw/hour.csv` (17.544 dòng, 17 cột, `seed=2026`) — xem chi tiết nguồn, ngày tạo và giấy phép tại `data/PROVENANCE.md`.
- **Các script Lab 01:**
  - `scripts/lab1_smoke.py` — smoke test 5 nhóm × 2.000 dòng (hỗ trợ `--groups` để kiểm chứng 10 nhóm × 1.000 dòng).
  - `scripts/lab1_explore.py` — khảo sát `printSchema()`, `show(10)`, số dòng/cột và `describe()` 4 cột `temp`, `hum`, `windspeed`, `cnt`.
  - `scripts/ext_e1_local_scaling.py` — mở rộng E1 so sánh `local[1]` vs `local[2]`.
  - `scripts/ext_e2_custom_query.py` — mở rộng E2 truy vấn `workingday == 1`, `groupBy("hr")`, `orderBy(desc("avg_cnt"))`.
  - `scripts/verify_e2_independent.py` — kiểm chứng độc lập E2 bằng Python thuần (không dùng Spark), xuất `reports/lab1/e2_verify.json`.

## Lệnh cài đặt & chạy (Ubuntu / Linux)
```bash
uv python install 3.11
uv venv .venv --python 3.11
uv pip install --python .venv/bin/python -r requirements.txt
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
.venv/bin/python scripts/lab1_smoke.py
.venv/bin/python scripts/lab1_explore.py
.venv/bin/python scripts/ext_e1_local_scaling.py
.venv/bin/python scripts/ext_e2_custom_query.py
python3 scripts/verify_e2_independent.py
```

## Kết quả chính (Lab 01)
- **Smoke test (`local[2]`):** 10.000 dòng, 2 partitions, 5 nhóm × 2.000 dòng (đối chiếu thay đổi 10 nhóm × 1.000 dòng rồi khôi phục mặc định).
- **Khảo sát Bike Sharing:** 17.544 dòng, 17 cột; `cnt` trung bình 143,09 lượt/giờ (min = 1, max = 388, stddev = 77,16).
- **Mở rộng E1 (`local[1]` vs `local[2]`):** `local[1]` median `0.1531s` vs `local[2]` median `0.1181s` (speedup ~`1.30×`, `partitions = 1`).
- **Mở rộng E2 (`workingday == 1`):** Đỉnh nhu cầu ở `18:00` (`258.98`), `17:00` (`258.39`), `07:00` (`257.91`), `08:00` (`256.83`), mỗi giờ `n_rows = 519`; khớp tuyệt đối kiểm chứng độc lập (`reports/lab1/e2_verify.json`).

## Hạn chế & Giấy phép
- Dữ liệu `data/raw/hour.csv` là bản synthetic (`seed=2026`) dùng cho thực hành local; không suy rộng thành hành vi người dùng thật. Nguồn tham chiếu UCI Bike Sharing: Fanaee-T (2013), DOI `10.24432/C5W894`, giấy phép CC BY 4.0.
- Spark chạy ở chế độ `local[2]` trên một máy/một JVM duy nhất, chưa phản ánh băng thông mạng hay phân tán lưu trữ của cụm nhiều nút.

## Khai báo mã & Đóng góp (Vũ Tiến Phúc — B26CHKH079)
- **Mã có sẵn:** `scripts/common.py`, `scripts/generate_data.py`, `data/raw/hour.csv`, `requirements.txt`, khung gốc `scripts/lab1_smoke.py`, `SUBMISSION_GUIDE.md`.
- **Tự viết:** Thiết lập môi trường host, chạy thực nghiệm & thay đổi kiểm chứng 5 → 10 nhóm, đối chiếu số liệu, chụp minh chứng `A1`–`E2`, quản lý Git/tag và nộp bài.
- **AI hỗ trợ:** Mở rộng CLI cho `scripts/lab1_smoke.py`, soạn `scripts/lab1_explore.py`, `scripts/ext_e1_local_scaling.py`, `scripts/ext_e2_custom_query.py`, `scripts/verify_e2_independent.py`, `data/PROVENANCE.md`, `README.md`, `.gitignore`, biểu đồ SVG/PNG và dàn trang báo cáo PDF.
