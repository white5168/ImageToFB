import os
from dotenv import load_dotenv


# 載入 .env
load_dotenv()

# 專案根目錄
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 圖片上傳資料夾
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# 允許圖片格式
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

# 最大圖片大小：5MB
MAX_IMAGE_SIZE = 5 * 1024 * 1024


# =========================================================
# AI 模型供應商設定
# 可選：
# gemini
# openai
# ollama
# =========================================================
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()


# =========================================================
# Gemini 設定
# =========================================================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-2.5-flash-lite")

GEMINI_API_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{GEMINI_MODEL_NAME}:generateContent"
)


# =========================================================
# OpenAI 設定
# 不使用 SDK，使用 requests 呼叫 Chat Completions API
# =========================================================
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL_NAME = os.getenv("OPENAI_MODEL_NAME", "gpt-4.1-mini")
OPENAI_API_URL = os.getenv(
    "OPENAI_API_URL",
    "https://api.openai.com/v1/chat/completions"
)


# =========================================================
# Ollama 設定
# 本機預設位置：http://localhost:11434
# 注意：Ollama 要使用支援圖片的 vision model
# 例如：
# llava
# llama3.2-vision
# qwen2.5vl
# =========================================================
OLLAMA_API_URL = os.getenv(
    "OLLAMA_API_URL",
    "http://localhost:11434/api/chat"
)
OLLAMA_MODEL_NAME = os.getenv("OLLAMA_MODEL_NAME", "llava")


# =========================================================
# Facebook 設定
# =========================================================
FB_GRAPH_API_VERSION = os.getenv("FB_GRAPH_API_VERSION", "v25.0")
FB_PAGE_ID = os.getenv("FB_PAGE_ID", "")
FB_PAGE_ACCESS_TOKEN = os.getenv("FB_PAGE_ACCESS_TOKEN", "")