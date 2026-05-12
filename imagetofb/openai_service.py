import base64
import mimetypes
import requests

from config import OPENAI_API_KEY, OPENAI_API_URL, OPENAI_MODEL_NAME


OPENAI_IMAGE_ANALYSIS_PROMPT = """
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


def get_mime_type(image_path):
    """
    取得圖片 MIME Type
    """
    mime_type, _ = mimetypes.guess_type(image_path)

    if mime_type is None:
        mime_type = "image/jpeg"

    return mime_type


def get_openai_text(response_json):
    """
    從 OpenAI Chat Completions 回傳資料中取出文字
    """
    try:
        choices = response_json.get("choices", [])

        if not choices:
            raise Exception("OpenAI 沒有回傳 choices。")

        message = choices[0].get("message", {})
        content = message.get("content", "")

        if not content:
            raise Exception("OpenAI 沒有回傳文字內容。")

        return content.strip()

    except Exception:
        raise Exception("無法解析 OpenAI 回傳內容，請檢查 API 回應格式。")


def handle_openai_error(response):
    """
    將 OpenAI API 錯誤轉成中文訊息
    """
    try:
        error_json = response.json()
        error_info = error_json.get("error", {})
        error_message = error_info.get("message", response.text)

        print("OpenAI API 原始錯誤：")
        print(error_json)

        if response.status_code == 401:
            raise Exception("OpenAI API Key 錯誤或未授權，請檢查 OPENAI_API_KEY。")

        if response.status_code == 429:
            raise Exception("OpenAI API 額度不足或呼叫太頻繁，請檢查帳號額度與 Rate Limit。")

        if response.status_code == 400:
            raise Exception(
                "OpenAI API 請求格式可能有問題。\n\n"
                "請確認：\n"
                "1. 模型是否支援圖片輸入。\n"
                "2. 圖片是否轉成 data:image/...;base64 格式。\n"
                "3. OPENAI_MODEL_NAME 是否正確。\n\n"
                f"OpenAI 原始錯誤：{error_message}"
            )

        raise Exception(f"OpenAI API 回傳錯誤：{error_message}")

    except ValueError:
        raise Exception(f"OpenAI API 回傳錯誤：{response.text}")


def analyze_image_with_openai(image_path):
    """
    使用 OpenAI API 分析圖片
    不使用 OpenAI SDK，只使用 requests
    """
    if not OPENAI_API_KEY:
        raise Exception("OpenAI API Key 尚未設定，請在 .env 設定 OPENAI_API_KEY。")

    base64_image = image_to_base64(image_path)
    mime_type = get_mime_type(image_path)

    image_data_url = f"data:{mime_type};base64,{base64_image}"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {OPENAI_API_KEY}"
    }

    payload = {
        "model": OPENAI_MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": OPENAI_IMAGE_ANALYSIS_PROMPT
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_data_url
                        }
                    }
                ]
            }
        ],
        "max_tokens": 800
    }

    try:
        print(f"正在呼叫 OpenAI API，模型：{OPENAI_MODEL_NAME}")
        response = requests.post(
            OPENAI_API_URL,
            headers=headers,
            json=payload,
            timeout=90
        )

    except requests.exceptions.RequestException as e:
        raise Exception(f"OpenAI API 呼叫失敗：{str(e)}")

    if response.status_code != 200:
        handle_openai_error(response)

    return get_openai_text(response.json())