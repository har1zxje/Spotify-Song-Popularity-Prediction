import pandas as pd

from config import DATA_PATH, TARGET, configure_stdout_utf8


configure_stdout_utf8()
df = pd.read_csv(DATA_PATH)

# Hiển thị tất cả cột khi in mẫu dữ liệu, giúp không bị pandas rút gọn cột quan trọng.
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)

print("Kích thước dữ liệu (số dòng, số cột):")
print(df.shape)

print("\nDanh sách cột:")
print(df.columns)

print("\nKiểu dữ liệu và số lượng giá trị không rỗng:")
df.info()

print("\nThống kê nhanh biến mục tiêu:")
print(df[TARGET].describe())

print("\n5 dòng đầu tiên:")
print(df.head())
