import requests

from config import FB_GRAPH_API_VERSION, FB_PAGE_ID, FB_PAGE_ACCESS_TOKEN


def post_photo_to_facebook(image_path, message):
    """
    使用 Facebook Graph API 發佈圖片到 FB 粉絲專頁
    """
    if not FB_PAGE_ID:
        raise Exception("FB Page ID 尚未設定，請在 .env 中設定 FB_PAGE_ID。")

    if not FB_PAGE_ACCESS_TOKEN:
        raise Exception("FB Page Access Token 尚未設定，請在 .env 中設定 FB_PAGE_ACCESS_TOKEN。")

    if not message:
        raise Exception("貼文文字不可為空。")

    url = f"https://graph.facebook.com/{FB_GRAPH_API_VERSION}/{FB_PAGE_ID}/photos"

    data = {
        "caption": message,
        "access_token": FB_PAGE_ACCESS_TOKEN
    }

    try:
        with open(image_path, "rb") as image_file:
            files = {
                "source": image_file
            }

            response = requests.post(
                url,
                data=data,
                files=files,
                timeout=60
            )

    except requests.exceptions.RequestException as e:
        raise Exception(f"Facebook Graph API 呼叫失敗：{str(e)}")

    try:
        response_json = response.json()
    except Exception:
        raise Exception(f"Facebook 回傳內容不是 JSON：{response.text}")

    if response.status_code not in [200, 201]:
        error_message = response_json.get("error", {}).get("message", response.text)
        raise Exception(f"FB 發佈失敗：{error_message}")

    return response_json