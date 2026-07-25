import time
import re
import subprocess
import pyperclip
import os

# 🔥 关键修复：使用 (?:...) 非捕获分组，确保 re.findall 返回完整 URL，而不是只有域名片段
# 🔥 关键修复：放宽了 Xsolla 的限制，只要匹配到 secure.xsolla.com/.../status/... 即可通过
pattern = re.compile(
    r"https://(?:psp\.paymaster24\.com/cpay/[a-zA-Z0-9]+)"
)


# 文件路径（按日期）
FILE_PATH = f"paymaster_url_25_DOLLAR_1({time.strftime('%Y-%m-%d')}).txt"

# Yandex 路径（Mac）
YANDEX_APP = "/Applications/Yandex.app"

# 🔄 关键修改：改用字典存储 { 链接: 行号 }，实现去重 + 行号追踪
url_to_line = {}


# 📂 初始化：从文件加载已有链接并记录行号（实现“跨重启去重并获取行号”）
def load_existing_urls():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r") as f:
            for idx, line in enumerate(f, start=1):  # start=1 表示从第 1 行开始计数
                url_to_line[line.strip()] = idx


# 💾 写入文件并返回最新行号
def save_url(url):
    with open(FILE_PATH, "a") as f:
        f.write(url + "\n")
    
    # 新链接的行号就是当前字典长度 + 1
    new_line_num = len(url_to_line) + 1
    url_to_line[url] = new_line_num
    return new_line_num


# 🌐 打开 yandex
def open_in_yandex(url):
    subprocess.run([
        "open",
        "-a",
        YANDEX_APP,
        url
    ])


# 初始化加载
load_existing_urls()

print("🚀 剪贴板监听已启动（自动打开 + 本地去重记录 + 行号显示）")

last_text = ""

while True:
    try:
        text = pyperclip.paste()

        # 防止 None / 非字符串
        if not isinstance(text, str) or not text.strip():
            time.sleep(0.5)
            continue

        # 只处理变化的内容
        if text == last_text:
            time.sleep(0.5)
            continue

        last_text = text

        # 现在 matches 拿到的是 ['https://checkout.p-way.tech/pay/xxx', ...] 完整的 URL 了
        matches = pattern.findall(text)

        if not matches:
            time.sleep(0.5)
            continue

        for url in matches:
            if url not in url_to_line:
                # 写入并获取新行号
                line_num = save_url(url)
                print(f"✅ [第 {line_num} 行] 新链接: {url}")

                open_in_yandex(url)

            else:
                # 从字典中直接读取历史行号
                line_num = url_to_line[url]
                print(f"⚠️ [第 {line_num} 行] 已存在（跳过）: {url}")

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n🛑 已停止")
        break

    except Exception as e:
        print(f"❌ 错误: {e}")
        time.sleep(1)