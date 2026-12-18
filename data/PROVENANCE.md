# Data Provenance — Lab 01 (Bike Sharing)

- **Nguồn đã chọn:** Phương án A — Dữ liệu mô phỏng (Synthetic) có sẵn trong gói `ADM_Local_Spark_Starter.zip`.
- **Trình tạo:** `scripts/generate_data.py` (`seed=2026`, khung giờ năm 2011–2012).
- **Đường dẫn tệp:** `data/raw/hour.csv`
- **Ngày tạo tệp gốc:** 2026-12-06 (kiểm tra và đối chiếu cho Lab 01 ngày 2026-12-18).
- **Số dòng / cột:** 17.544 dòng dữ liệu (17.545 dòng tính cả header), 17 cột, dung lượng 1.260.317 bytes.
- **Thay đổi đã thực hiện:** Không chỉnh sửa tệp gốc `data/raw/hour.csv`; giữ nguyên đầu ra mặc định của `scripts/generate_data.py` và sử dụng nhất quán cho cả 4 Lab.
- **Giấy phép / Lưu ý phạm vi:** Phục vụ mục đích học tập và thực hành local; không phải dữ liệu quan sát thực tế nên không suy rộng kết quả mô phỏng thành kết luận về hành vi người dùng thật.
- **Nguồn tham chiếu UCI (Phương án B):** Fanaee-T, H. (2013). *Bike Sharing [Dataset]*. UCI Machine Learning Repository, DOI: `10.24432/C5W894`, giấy phép CC BY 4.0 (17.379 dòng). Không chạy `scripts/generate_data.py --force` nếu thay bằng dữ liệu thật.
