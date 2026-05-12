import base64
import requests

from config import OLLAMA_API_URL, OLLAMA_MODEL_NAME


OLLAMA_IMAGE_ANALYSIS_PROMPT = """
請根據圖片內容進行情境分析，並創作一篇簡短而鼓舞人心的社群貼文。

請融合以下元素：
1. 人工智慧
2. 靈性成長
3. 創造力
4. 創新
5. 科技
6. 數位藝術
7. 積極生活
8. 人機協作
9. 自我發現與幸福感

文章風格：
- 溫暖
- 鼓舞人心
- 激勵人心
- 保持專業
- 簡潔易懂
- 適合分享到 FB 粉絲專頁
- 僅使用繁體中文

文字長度：
- 5 到 6 句話

輸出格式：
1. 圖片情境分析
2. 主要勵志貼文
3. 帶有表情符號的行動號召
4. 相關標籤

標籤規則：
- 請根據圖片內容產生相關關鍵字
- 每個關鍵字前面都要加上 #
- 必須包含以下標籤：
#AI #AI藝術 #數位藝術 #生成式AI #AI創意 #靈感 #動力 #科技創新

請不要輸出簡體中文。
請不要輸出英文說明。
請不要輸出 JSON。
請直接輸出可用於社群平台的貼文內容。
"""


def image_to_base64(image_path):
    """
    將圖片轉成 base64 字串
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def get_ollama_text(response_json):
    """
    從 Ollama /api/chat 回傳資料中取出文字
    """
    message = response_json.get("message", {})
    content = message.get("content", "")

    if not content:
        raise Exception("Ollama 沒有回傳文字內容，請確認模型是否支援圖片理解。")

    return content.strip()


def handle_ollama_error(response):
    """
    將 Ollama API 錯誤轉成中文訊息
    """
    try:
        error_json = response.json()
        error_message = error_json.get("error", response.text)
    except Exception:
        error_message = response.text

    raise Exception(
        "Ollama API 呼叫失敗。\n\n"
        "請確認：\n"
        "1. Ollama 是否已啟動。\n"
        "2. OLLAMA_API_URL 是否正確。\n"
        "3. OLLAMA_MODEL_NAME 是否存在。\n"
        "4. 模型是否支援圖片輸入。\n\n"
        f"Ollama 原始錯誤：{error_message}"
    )


def analyze_image_with_ollama(image_path):
    """
    使用 Ollama API 分析圖片
    不使用 Ollama SDK，只使用 requests
    """
    base64_image = image_to_base64(image_path)

    headers = {
        "Content-Type": "application/json"
    }

    payload = {
        "model": OLLAMA_MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": OLLAMA_IMAGE_ANALYSIS_PROMPT,
                "images": [
                    base64_image
                ]
            }
        ],
        "stream": False
    }

    try:
        print(f"正在呼叫 Ollama API，模型：{OLLAMA_MODEL_NAME}")
        response = requests.post(
            OLLAMA_API_URL,
            headers=headers,
            json=payload,
            timeout=180
        )

    except requests.exceptions.ConnectionError:
        raise Exception(
            "無法連線到 Ollama。\n\n"
            "請確認：\n"
            "1. 已安裝 Ollama。\n"
            "2. 已執行 ollama serve。\n"
            "3. OLLAMA_API_URL 是否為 http://localhost:11434/api/chat。"
        )

    except requests.exceptions.RequestException as e:
        raise Exception(f"Ollama API 呼叫失敗：{str(e)}")

    if response.status_code != 200:
        handle_ollama_error(response)

    return get_ollama_text(response.json())