# Kế hoạch dự án: Dự đoán độ phổ biến bài hát Spotify

| Bước | File | Mục đích | Trạng thái |
|---|---|---|---|
| 1 | `01_dataset_understanding.py` | Hiểu cấu trúc cột, kiểu dữ liệu, biến mục tiêu và một vài dòng mẫu | Đã xong |
| 2 | `02_data_quality.py` | Kiểm tra giá trị thiếu, dòng trùng lặp và miền giá trị của các cột số | Đã xong |
| 3 | `03_duplicate_track_check.py` | Đánh giá rủi ro trùng `track_id` trước khi chia train/test | Đã xong |
| 4 | `04_target_analysis.py` | Phân tích phân phối của biến `popularity` | Đã xong |
| 5 | `05_outlier_analysis.py` | Kiểm tra outlier bằng histogram, boxplot và IQR trước khi quyết định biến đổi, cap, scale hoặc giữ nguyên | Tiếp theo |
| 6 | `06_eda_numeric_features.py` | Khám phá các đặc trưng số, tương quan và ảnh hưởng của outlier lên mối quan hệ đơn giản | Chưa bắt đầu |
| 7 | `07_baseline_features.py` | Chọn tập đặc trưng sạch ban đầu và ghi lại quyết định xử lý outlier | Chưa bắt đầu |
| 8 | `08_train_test_split.py` | Chia dữ liệu tránh rò rỉ thông tin giữa train và test | Chưa bắt đầu |
| 9 | `09_baseline_model.py` | Huấn luyện mô hình baseline đơn giản | Chưa bắt đầu |
| 10 | `10_model_evaluation.py` | Đánh giá bằng MAE, RMSE, R2 và residual plot để xem giá trị cực đoan làm đau model ở đâu | Chưa bắt đầu |
| 11 | `11_model_comparison.py` | So sánh các mô hình mạnh hơn, bao gồm lựa chọn ít nhạy với outlier | Chưa bắt đầu |
| 12 | `12_feature_importance.py` | Giải thích những đặc trưng hữu ích cho dự đoán | Chưa bắt đầu |
| 13 | `13_conclusion.py` | Tổng kết kết quả và hạn chế của dự án | Chưa bắt đầu |

Chỉ chuyển sang file tiếp theo sau khi đã xem và hiểu output của file hiện tại.

Ghi chú về outlier lấy cảm hứng từ notebook Kaggle:

- Xem outlier như điểm cần điều tra trước, không tự động xóa dòng.
- Chú ý các cột có phân phối lệch hoặc giá trị cực đoan như `duration_ms`, `loudness`, `speechiness`, `liveness`, `instrumentalness` và `tempo`.
- Với các audio feature bị chặn trong khoảng 0 đến 1, kiểm tra nhiều giá trị 0 là giá trị Spotify hợp lệ hay dấu hiệu placeholder đáng nghi.
- Khi phù hợp, so sánh mô hình trước và sau khi xử lý outlier: giữ giá trị gốc, log-transform cột đuôi dài, cap giá trị cực đoan, hoặc dùng robust scaling/tree-based models.
- Ghi lại lựa chọn cuối cùng trong bước chọn đặc trưng baseline để quá trình chia train/test và đánh giá mô hình có thể tái lập.
