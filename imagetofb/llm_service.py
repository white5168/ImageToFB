from config import AI_PROVIDER
from gemini_service import analyze_image_with_gemini
from openai_service import analyze_image_with_openai
from ollama_service import analyze_image_with_ollama


def analyze_image(image_path, provider=None):
    """
    統一的圖片分析入口
    provider 可以由前端傳入
    如果前端沒有傳，就使用 .env 的 AI_PROVIDER
    """
    selected_provider = provider or AI_PROVIDER
    selected_provider = selected_provider.lower().strip()

    if selected_provider == "gemini":
        return analyze_image_with_gemini(image_path)

    if selected_provider == "openai":
        return analyze_image_with_openai(image_path)

    if selected_provider == "ollama":
        return analyze_image_with_ollama(image_path)

    raise Exception(
        "AI_PROVIDER 設定錯誤，請使用 gemini、openai 或 ollama。"
    )