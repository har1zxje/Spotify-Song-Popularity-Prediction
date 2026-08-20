import pandas as pd

from config import DATA_PATH, TARGET, configure_stdout_utf8


configure_stdout_utf8()
df = pd.read_csv(DATA_PATH)
target = df[TARGET]

# Hiển thị đầy đủ các dòng tổng hợp vì kết quả của bước này có nhiều mốc phân vị.
pd.set_option("display.max_rows", None)
pd.set_option("display.width", None)

print("Thống kê mô tả biến mục tiêu:")
print(target.describe())

# Skewness gần 0 là phân phối khá cân bằng; lệch lớn cần cân nhắc biến đổi biến mục tiêu.
print("\nĐộ lệch phân phối của biến mục tiêu (skewness):")
print(target.skew())

# Các phân vị cho biết phần lớn bài hát tập trung ở vùng popularity nào.
print("\nCác mốc phân vị của popularity:")
print(target.quantile([0.01, 0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95, 0.99]))

# Đếm biên dưới/cao để xem có cụm giá trị 0 hoặc 100 bất thường hay không.
print("\nSố lượng giá trị ở các mốc biên quan trọng:")
print(pd.Series({
    "popularity = 0": (target == 0).sum(),
    "popularity = 100": (target == 100).sum(),
    "popularity <= 10": (target <= 10).sum(),
    "popularity >= 90": (target >= 90).sum(),
}))

# Chia popularity thành các khoảng 10 điểm để nhìn phân phối dạng bảng tần suất.
print("\nSố lượng bài hát theo từng khoảng popularity:")
bucket_edges = [-1, 9, 19, 29, 39, 49, 59, 69, 79, 89, 100]
bucket_labels = [
    "00-09",
    "10-19",
    "20-29",
    "30-39",
    "40-49",
    "50-59",
    "60-69",
    "70-79",
    "80-89",
    "90-100",
]
print(pd.cut(target, bins=bucket_edges, labels=bucket_labels).value_counts().sort_index())

# Các giá trị lặp lại nhiều nhất có thể tiết lộ cụm đặc biệt, ví dụ popularity bằng 0.
print("\nNhững giá trị popularity xuất hiện nhiều nhất:")
print(target.value_counts().head(15))

# So sánh explicit/non-explicit để có cảm nhận ban đầu về một đặc trưng phân loại quan trọng.
print("\nPopularity trung bình theo cột explicit:")
print(df.groupby("explicit")[TARGET].agg(["count", "mean", "median", "std"]).sort_index())

# Loại track_id trùng lặp tạm thời để xem dữ liệu trùng có làm lệch phân phối biến mục tiêu không.
print("\nThống kê biến mục tiêu sau khi giữ một dòng duy nhất cho mỗi track_id:")
unique_tracks = df.drop_duplicates("track_id", keep="first")
print(unique_tracks[TARGET].describe())

print("\nSố lượng giá trị biên sau khi giữ một dòng duy nhất cho mỗi track_id:")
unique_target = unique_tracks[TARGET]
print(pd.Series({
    "popularity = 0": (unique_target == 0).sum(),
    "popularity = 100": (unique_target == 100).sum(),
    "popularity <= 10": (unique_target <= 10).sum(),
    "popularity >= 90": (unique_target >= 90).sum(),
}))

try:
    import matplotlib.pyplot as plt

    # Histogram giúp kiểm tra trực quan phân phối biến mục tiêu và cụm giá trị popularity bằng 0.
    plt.figure(figsize=(10, 5))
    plt.hist(target, bins=range(0, 102, 2), edgecolor="black")
    plt.title("Phân phối độ phổ biến bài hát Spotify")
    plt.xlabel("Popularity")
    plt.ylabel("Số dòng")
    plt.tight_layout()
    plt.savefig("PRJ/Spotify Song Popularity Prediction/04_target_distribution.png", dpi=150)
    print("\nĐã lưu biểu đồ histogram:")
    print("PRJ/Spotify Song Popularity Prediction/04_target_distribution.png")
except ImportError:
    print("\nChưa cài matplotlib nên không lưu được ảnh histogram.")
