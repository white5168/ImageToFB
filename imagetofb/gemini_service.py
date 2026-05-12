import base64
import mimetypes
import requests

from config import GEMINI_API_KEY, GEMINI_API_URL, GEMINI_MODEL_NAME


IMAGE_ANALYSIS_PROMPT = """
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


def get_gemini_text(response_json):
    """
    從 Gemini 回傳資料中取出文字
    """
    candidates = response_json.get("candidates", [])

    if not candidates:
        raise Exception("Gemini 沒有回傳內容，可能是圖片、提示詞或模型被限制。")

    parts = candidates[0].get("content", {}).get("parts", [])

    text_list = []

    for part in parts:
        if "text" in part:
            text_list.append(part["text"])

    result_text = "\n".join(text_list).strip()

    if not result_text:
        raise Exception("Gemini 沒有回傳文字內容。")

    return result_text


def handle_gemini_error(response):
    """
    將 Gemini API 錯誤轉成中文訊息
    """
    try:
        error_json = response.json()
        error_info = error_json.get("error", {})

        error_code = error_info.get("code")
        error_status = error_info.get("status")
        error_message = error_info.get("message", response.text)

        print("Gemini API 原始錯誤：")
        print(error_json)

        if error_code == 429 or error_status == "RESOURCE_EXHAUSTED":
            raise Exception(
                "Gemini API 配額已用完或目前沒有可用額度。\n\n"
                "請到 Google AI Studio 檢查 API Key、模型配額與 Billing 設定。"
            )

        if error_code == 400:
            raise Exception(
                "Gemini API 請求格式可能有問題。\n\n"
                "請確認：\n"
                "1. 是否使用 inlineData 與 mimeType。\n"
                "2. 模型是否支援圖片輸入。\n"
                "3. 圖片格式是否為 JPG、PNG、WEBP。\n\n"
                f"Gemini 原始錯誤：{error_message}"
            )

        if error_code == 403:
            raise Exception(
                "Gemini API 權限不足，請檢查 API Key 是否正確。"
            )

        raise Exception(f"Gemini API 回傳錯誤：{error_message}")

    except ValueError:
        raise Exception(f"Gemini API 回傳錯誤：{response.text}")


def analyze_image_with_gemini(image_path):
    """
    使用 Gemini API 分析圖片
    不使用 Gemini SDK，只使用 requests
    """
    if not GEMINI_API_KEY:
        raise Exception("Gemini API Key 尚未設定，請在 .env 設定 GEMINI_API_KEY。")

    base64_image = image_to_base64(image_path)
    mime_type = get_mime_type(image_path)

    url = f"{GEMINI_API_URL}?key={GEMINI_API_KEY}"

    headers = {
        "Content-Type": "application/json"
    }

    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": IMAGE_ANALYSIS_PROMPT
                    },
                    {
                        "inlineData": {
                            "mimeType": mime_type,
                            "data": base64_image
                        }
                    }
                ]
            }
        ]
    }

    try:
        print(f"正在呼叫 Gemini API，模型：{GEMINI_MODEL_NAME}")
        response = requests.post(url, headers=headers, json=payload, timeout=90)

    except requests.exceptions.RequestException as e:
        raise Exception(f"Gemini API 呼叫失敗：{str(e)}")

    if response.status_code != 200:
        handle_gemini_error(response)

    return get_gemini_text(response.json())