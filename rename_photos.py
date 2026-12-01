import os

# 把这一行改成你刚才复制的 photos 文件夹真实路径
folder = r"D:\code\python\rename-photos\photo"

for i, filename in enumerate(sorted(os.listdir(folder)), 1):
    if not filename.lower().endswith(".jpg"):
        continue

    old_path = os.path.join(folder, filename)
    new_name = f"旅行_{i:03d}.jpg"
    new_path = os.path.join(folder, new_name)

    os.rename(old_path, new_path)
    print(f"{filename} → {new_name}")

print("重命名完成")
input("按回车退出...")
