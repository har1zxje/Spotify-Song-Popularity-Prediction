import pandas as pd

from config import DATA_PATH, configure_stdout_utf8


configure_stdout_utf8()
df = pd.read_csv(DATA_PATH)

# Mở rộng hiển thị để xem trọn vẹn các bản ghi trùng track_id.
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)

# Đếm tần suất track_id để biết bài hát nào lặp lại nhiều nhất.
duplicate_counts = df["track_id"].value_counts()
top_duplicate_id = duplicate_counts[duplicate_counts > 1].index[0]

print("Top track_id bị trùng lặp nhiều nhất:")
print(duplicate_counts.head(10))

# In một ví dụ cụ thể để kiểm tra trùng do cùng bài hát nằm ở nhiều genre hay do lỗi dữ liệu.
print("\nVí dụ một track_id bị trùng lặp:")
print(top_duplicate_id)
print(df[df["track_id"] == top_duplicate_id].to_string(index=False))

# Nếu cùng track_id có nhiều popularity, việc chia train/test theo dòng có thể gây rò rỉ dữ liệu.
print("\nSố lượng giá trị popularity khác nhau trên mỗi track_id:")
print(df.groupby("track_id")["popularity"].nunique().value_counts().sort_index())

# Kiểm tra một bài hát xuất hiện trong bao nhiêu genre khác nhau.
print("\nSố lượng genre khác nhau trên mỗi track_id:")
print(df.groupby("track_id")["track_genre"].nunique().value_counts().sort_index())
