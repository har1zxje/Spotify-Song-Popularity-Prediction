import pandas as pd

from config import DATA_PATH, NUMERIC_COLS, configure_stdout_utf8


configure_stdout_utf8()
df = pd.read_csv(DATA_PATH)

# Giá trị thiếu cho biết cột nào cần xử lý trước khi huấn luyện mô hình.
print("Số lượng giá trị thiếu theo từng cột:")
print(df.isna().sum())

# Dòng trùng hoàn toàn có thể làm mô hình học lặp lại cùng một quan sát.
print("\nSố dòng trùng lặp hoàn toàn:")
print(df.duplicated().sum())

# track_id trùng lặp rất quan trọng vì cùng một bài hát có thể xuất hiện ở nhiều genre.
print("\nSố dòng có track_id bị trùng lặp:")
print(df["track_id"].duplicated().sum())

# Thống kê cột số giúp phát hiện miền giá trị bất thường và outlier sơ bộ.
print("\nThống kê mô tả các cột số:")
print(df[NUMERIC_COLS].describe())
