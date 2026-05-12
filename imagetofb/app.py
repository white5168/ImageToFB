from flask import Flask, render_template, request, jsonify
from werkzeug.exceptions import RequestEntityTooLarge

from config import UPLOAD_FOLDER, MAX_IMAGE_SIZE, AI_PROVIDER
from file_helper import allowed_file, save_uploaded_file
from llm_service import analyze_image
from facebook_service import post_photo_to_facebook


app = Flask(__name__)

# 設定圖片上傳資料夾
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# 限制上傳檔案大小
app.config["MAX_CONTENT_LENGTH"] = MAX_IMAGE_SIZE


@app.route("/")
def index():
    """
    首頁
    """
    return render_template("index.html", ai_provider=AI_PROVIDER)


@app.route("/api/analyze", methods=["POST"])
def analyze_image_api():
    """
    圖片情境分析 API
    可依照 provider 使用 gemini / openai / ollama
    """
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "沒有收到圖片，請先選擇圖片。"
        }), 400

    image_file = request.files["image"]
    provider = request.form.get("provider", "").strip().lower()

    if image_file.filename == "":
        return jsonify({
            "success": False,
            "message": "尚未選擇圖片。"
        }), 400

    if not allowed_file(image_file.filename):
        return jsonify({
            "success": False,
            "message": "圖片格式不符合，僅支援 JPG、JPEG、PNG、WEBP。"
        }), 400

    try:
        print("收到圖片分析請求")
        print("前端指定 provider：", provider)

        image_path = save_uploaded_file(image_file)
        result_text = analyze_image(image_path, provider)

        return jsonify({
            "success": True,
            "message": "分析完成。",
            "provider": provider,
            "text": result_text
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


@app.route("/api/post-to-facebook", methods=["POST"])
def post_to_facebook():
    """
    FB 粉絲專頁發佈 API
    """
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "沒有收到圖片，無法發佈到 FB。"
        }), 400

    image_file = request.files["image"]
    message = request.form.get("message", "").strip()

    if image_file.filename == "":
        return jsonify({
            "success": False,
            "message": "尚未選擇圖片。"
        }), 400

    if not message:
        return jsonify({
            "success": False,
            "message": "貼文文字是空的，請先完成 AI 情境分析或手動輸入文字。"
        }), 400

    if not allowed_file(image_file.filename):
        return jsonify({
            "success": False,
            "message": "圖片格式不符合，僅支援 JPG、JPEG、PNG、WEBP。"
        }), 400

    try:
        image_path = save_uploaded_file(image_file)
        fb_result = post_photo_to_facebook(image_path, message)

        return jsonify({
            "success": True,
            "message": "已成功發佈到 FB 粉絲專頁。",
            "data": fb_result
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


@app.errorhandler(RequestEntityTooLarge)
def handle_file_too_large(error):
    """
    檔案太大時回傳清楚錯誤訊息
    """
    return jsonify({
        "success": False,
        "message": "圖片太大，請上傳 5MB 以下的圖片。"
    }), 413


if __name__ == "__main__":
    app.run(debug=True)