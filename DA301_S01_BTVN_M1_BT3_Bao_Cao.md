# BÁO CÁO PHÂN TÍCH: GIÁM SÁT TỶ LỆ ĐỨT HÀNG TẠI THẾ GIỚI DI ĐỘNG (MWG)

**Mã bài tập:** `DA301_S01_BTVN_M1_BT3` | **Công cụ:** Google Antigravity & Python Sandbox (`mwg_btvn_m1_bt3.py`)

> **Ghi chú minh bạch dữ liệu:** Thư mục Google Drive hiện có chưa chứa tệp `mwg_manual_reporting_workflow.csv` đầy đủ 40 dòng; do đó, toàn bộ số liệu dưới đây được kiểm chứng qua Python Sandbox từ **Bảng Control Totals (40 cửa hàng)** và **Bảng mẫu 8 chi nhánh (`ST_001`–`ST_008`)** trong đề bài, tuyệt đối không suy diễn 32 dòng còn thiếu.

---

## 1. Phương pháp Phân tích (Kiến trúc 5 Tầng) & Số liệu Kiểm chứng Sandbox

### Sơ đồ phân rã 5 tầng Data Analytics Agent
```text
[1. Data Ingestion]        Nạp `mwg_manual_reporting_workflow.csv`, đối chiếu 8 trường chuẩn `DATA_DICTIONARY.md`
        │
        ▼
[2. Analytical Planner]    Lọc `stockout_rate_pct > 5.0`, tính `Gap_mil = actual_revenue_mil - target_revenue_mil`
        │
        ▼
[3. Specialized Skills]    Kỹ năng phân tích tồn kho bán lẻ (Stockout Alert) & kiểm soát chênh lệch kế hoạch
        │
        ▼
[4. Deterministic Sandbox] Chạy Python (`pandas`) cô lập trong `mwg_btvn_m1_bt3.py`, cấm LLM tự nhẩm số
        │
        ▼
[5. Verification Guardrails] Đối soát Control Total 5 vùng (34.300,0 - 33.252,0 = -1.048,0 triệu VNĐ)
```

### Bảng đối soát theo Vùng (40 cửa hàng) & Mẫu chi nhánh `stockout_rate_pct > 5.0%`
| Vùng miền (8 CH/vùng) | Target (triệu VNĐ) | Actual (triệu VNĐ) | Gap_mil (triệu VNĐ) | Hoàn thành (%) |
| :--- | ---: | ---: | ---: | :---: |
| Miền Bắc | 7.100,0 | 6.969,0 | -131,0 | 98,15% |
| Tây Nguyên | 6.540,0 | 6.404,0 | -136,0 | 97,92% |
| Miền Tây | 6.820,0 | 6.671,0 | -149,0 | 97,82% |
| Miền Nam | 7.060,0 | 6.777,0 | -283,0 | 95,99% |
| Miền Trung | 6.780,0 | 6.431,0 | -349,0 | 94,85% |
| **Toàn chuỗi (40 CH)** | **34.300,0** | **33.252,0** | **-1.048,0** | **96,94%** |

Trong 8 chi nhánh mẫu, **6/8 chi nhánh** vượt ngưỡng `5,0%` gồm `ST_003` (`6,1%`, Gap `-19,0`), `ST_004` (`7,3%`, Gap `+6,0`), `ST_005` (`8,5%`, Gap `+33,0`), `ST_006` (`9,7%`, Gap `-50,0`), `ST_007` (`10,9%`, Gap `-31,0`), `ST_008` (`12,1%`, Gap `-10,0`) — tổng thiếu hụt mẫu là **`-71,0` triệu VNĐ**.

---

## 2. Nhận định Chuyên sâu (Định lượng)

1. **Miền Trung và Miền Nam chiếm tỷ trọng hụt kế hoạch lớn nhất:** Toàn chuỗi hụt `-1.048,0` triệu VNĐ (`3,06%`), riêng **Miền Trung (`-349,0` triệu, đạt `94,85%`)** và **Miền Nam (`-283,0` triệu, đạt `95,99%`)** đóng góp `-632,0` triệu VNĐ (tương đương **60,31%** tổng mức thiếu hụt toàn chuỗi).
2. **Đứt hàng cao kéo giảm doanh thu nhưng không đồng nhất tuyệt đối:** Các chi nhánh đứt hàng cao như `ST_006` (`9,7%`, Laptop) hụt `-50,0` triệu và `ST_007` (`10,9%`, Phụ kiện) hụt `-31,0` triệu; tuy nhiên `ST_005` (`8,5%`, Điện thoại) vẫn vượt chỉ tiêu `+33,0` triệu. Điều này cho thấy đứt hàng gây tổn thất nặng nhất ở nhóm **Laptop và Phụ kiện** tại Miền Trung – Miền Nam.

---

## 3. Khuyến nghị Hành động cho Ban Quản lý MWG

1. **Tự động hóa cảnh báo đứt hàng theo thời gian thực (Real-time Agentic Alert):** Thay thế quy trình báo cáo chậm 1 ngày bằng pipeline Python Sandbox chạy định kỳ mỗi 4 giờ; tự động gửi cảnh báo đỏ tới Quản lý vùng khi `stockout_rate_pct > 5,0%` kèm `Gap_mil` lũy kế.
2. **Ưu tiên tái phân bổ tồn kho (Stock Rebalancing) cho Miền Trung & Miền Nam:** Điều chuyển tồn kho Laptop (`ST_006`) và Phụ kiện (`ST_007`) từ các kho Miền Bắc (đang đạt `98,15%` kế hoạch) vào cụm Miền Trung – Miền Nam trước giờ cao điểm bán hàng.

