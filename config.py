import sys


def configure_stdout_utf8():
    # Windows terminal đôi khi dùng cp1252, gây lỗi khi in tiếng Việt có dấu.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")


# Đường dẫn đến file dữ liệu gốc. Các script dùng chung biến này để tránh viết lặp lại.
DATA_PATH = "PRJ/Spotify Song Popularity Prediction/Spotify_Music.csv"

# Biến mục tiêu cần dự đoán trong bài toán.
TARGET = "popularity"

# Các cột số dùng cho bước kiểm tra chất lượng dữ liệu và EDA.
NUMERIC_COLS = [
    "popularity",
    "duration_ms",
    "danceability",
    "energy",
    "key",
    "loudness",
    "mode",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
    "time_signature",
]

# Tập đặc trưng ban đầu cho mô hình baseline. Cột TARGET không được đưa vào đây để tránh rò rỉ đáp án.
BASELINE_FEATURES = [
    "duration_ms",
    "explicit",
    "danceability",
    "energy",
    "key",
    "loudness",
    "mode",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
    "time_signature",
]
