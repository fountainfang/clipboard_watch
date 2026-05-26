import time
import re
import subprocess
import pyperclip
import os

# 匹配 paymaster24 链接
pattern = re.compile(r"https://psp\.paymaster24\.com/cpay/[a-zA-Z0-9]+")

# 文件路径
FILE_PATH = "paymaster_urls.txt"

# Brave 路径（Mac）
BRAVE_APP = "/Applications/Brave Browser.app"

# 已记录的链接（用于去重）
opened_urls = set()


# 📂 初始化：从文件加载已有链接（实现“跨重启去重”）
def load_existing_urls():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            for line in f:
                opened_urls.add(line.strip())


# 💾 写入文件（追加）
def save_url(url):
    with open(FILE_PATH, "a") as f:
        f.write(url + "\n")


# 🌐 打开 Brave
def open_in_brave(url):
    subprocess.run([
        "open",
        "-a",
        BRAVE_APP,
        url
    ])


# 初始化加载
load_existing_urls()

print("🚀 剪贴板监听已启动（自动打开 + 本地去重记录）")

last_text = ""

while True:
    try:
        text = pyperclip.paste()

        if text != last_text:
            last_text = text

            # 支持一次多个链接
            matches = pattern.findall(text)

            for url in matches:
                if url not in opened_urls:
                    print(f"✅ 新链接: {url}")

                    open_in_brave(url)
                    save_url(url)
                    opened_urls.add(url)

                else:
                    print(f"⚠️ 已存在（跳过）: {url}")

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n🛑 已停止")
        break