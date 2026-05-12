# 圖片轉文字發送 FaceBook（Image to FaceBook App）

這是一個可以上傳圖片，使用AI / LLM 模型進行圖片情境轉文字，最後將文字發送至 FaceBook 粉絲專頁，附帶網頁操作界面。

- 支援本地端與 Google Colab 部署
- 支援 Gemini / OpenAI / Ollama 模型 

---

## 功能總覽

- 輸入圖片檔案（JPG、PNG、PDF）
- 呼叫 AI 模型進行文字辨識
- 辨識圖片情境並轉成文字
- 將文字發送至 FaceBook 粉絲專頁


---
## 本地端與 Google Colab 部署流程

### 一、本地端部署指定雲端模型 （推薦）

1. **下載專案**
    ```bash
    git clone https://github.com/white5168/imagetofb.git
    cd imagetofb
    ```

2. **建立虛擬環境（建議 Python 3.10+）**
    ```bash
    python -m venv venv
    ```
    - Windows 環境
        ```bash
        venv\Scripts\activate.bat
        ```
    - MacOS / Linux 環境
        ```bash
        source venv/bin/activate  
        ```

3. **安裝依賴**
    ```bash
    pip install -r requirements.txt
    ```

4. **設定環境變數**
    - 請在 `.env` 並填入模型 API key（例如 Gemini / OpenAI 模型 API key）：
        - GEMINI API KEY
            ```env
            GEMINI_API_KEY=請填入你的 GEMINI API KEY
            ```
        - OpenAI API KEY
            ```env
            OPENAI_API_KEY=請填入你的 OpenAI API Key
            ```
    - 建立 FaceBook 粉絲專頁在 [社群技術](https://developers.facebook.com/?locale=zh_TW)，建立我的應用程式，取得發文所需的 ID 與 ACCESS_TOKEN
    - 請在 `.env` 並填入FaceBook粉絲專頁的FB_PAGE_ID、FB_PAGE_ACCESS_TOKEN：
        ```env
        FB_PAGE_ID=請填入你的 FaceBook ID
        FB_PAGE_ACCESS_TOKEN=請填入你的 FaceBook ACCESS TOKEN
        ```

5. **執行程式**
    ```bash
    python app.py
    ```

6. **啟動前端**
    - 本地端啟動後會印出網址，如：
      ```
      http://127.0.0.1:5000
      ```
---

### 二、Google Colab 部署

1. 在 Google 雲端空間建立新資料夾
2. 下載專案，並將 imagetofb 資料夾壓縮成 imagetofb.zip
    ```bash
    git clone https://github.com/white5168/imagetofb.git
    ```
3. 上傳 imagetofb.ipynb 到第一步在 Google 雲端空間建立資料夾中
4. 依據 imagetofb.ipynb 程式碼執行上傳 imagetofb.zip
5. 依據 imagetofb.ipynb 程式逐一執行解壓縮 imagetofb.zip 與相關設定
6. 請在 imagetofb.ipynb 輸入你的 ngrok auth token
    - 到 [ngrok](https://ngrok.com/) 申請帳號，取得 ngrok auth token
7. 設定 AI 模型 API Key 與 FaceBook粉絲專頁 ID 與 Token
    - **設定環境變數**
        - 請在 `.env` 並填入模型 API key（例如 Gemini / OpenAI 模型 API key）：
            - GEMINI API KEY
                ```env
                GEMINI_API_KEY=請填入你的 GEMINI API KEY
                ```
            - OpenAI API KEY
                ```env
                OPENAI_API_KEY=請填入你的 OpenAI API Key
                ```
        - 請在 `.env` 並填入FB粉絲專案的FB_PAGE_ID、FB_PAGE_ACCESS_TOKEN：
            ```env
            FB_PAGE_ID=請填入你的 FaceBook ID
            FB_PAGE_ACCESS_TOKEN=請填入你的 FaceBook ACCESS TOKEN
            ```

---
### 三、本地端 Ollama 模型部署
1. 請到 **[Ollama](https://ollama.com/)** 下載安裝 **[下載 Ollama](https://ollama.com/download)**
2. 選擇模型下載 **[Models](https://ollama.com/search)**
    ```
    ollama run [模型名稱]
    ```
3. 本機端電腦啟動 **[Ollama](https://ollama.com/)**
4. **下載專案**
    ```bash
    git clone https://github.com/white5168/imagetofb.git
    cd imagetofb
    ```

5. **建立虛擬環境（建議 Python 3.10+）**
    ```bash
    python -m venv venv
    ```
    - Windows 環境
        ```bash
        venv\Scripts\activate.bat
        ```
    - MacOS / Linux 環境
        ```bash
        source venv/bin/activate  
        ```

6. **安裝依賴**
    ```bash
    pip install -r requirements.txt
    ```
7. **執行程式**
    ```bash
    python app.py
    ```

8. **啟動前端**
    - 本地端啟動後會印出網址，如：
      ```
      http://127.0.0.1:5000
      ```
---
## 版權與授權

本專案使用 MIT 授權，可自由修改與再分享  
（如有第三方資源請依該專案授權規範處理）
