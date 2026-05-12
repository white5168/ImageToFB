// 取得畫面上的元素
const imageInput = document.getElementById("imageInput");
const chooseImageBtn = document.getElementById("chooseImageBtn");
const uploadBox = document.getElementById("uploadBox");
const previewSection = document.getElementById("previewSection");
const previewImage = document.getElementById("previewImage");
const resultText = document.getElementById("resultText");
const statusMessage = document.getElementById("statusMessage");

const providerSelect = document.getElementById("providerSelect");

const analyzeBtn = document.getElementById("analyzeBtn");
const reanalyzeBtn = document.getElementById("reanalyzeBtn");
const postFbBtn = document.getElementById("postFbBtn");

// 儲存目前選擇的圖片
let selectedFile = null;

// 防止重複點擊
let isAnalyzing = false;
let isPosting = false;

// 前端允許的圖片格式
const allowedTypes = [
    "image/jpeg",
    "image/png",
    "image/webp"
];

// 最大圖片大小：5MB
const maxFileSize = 5 * 1024 * 1024;


// 頁面載入後，設定 .env 預設 AI_PROVIDER
document.addEventListener("DOMContentLoaded", function () {
    if (window.DEFAULT_AI_PROVIDER) {
        providerSelect.value = window.DEFAULT_AI_PROVIDER;
    }
});


// 顯示狀態訊息
function showMessage(text, type) {
    statusMessage.textContent = text;

    statusMessage.className = "status-message";

    if (type) {
        statusMessage.classList.add(type);
    }
}


// 檢查圖片
function checkImageFile(file) {
    if (!file) {
        showMessage("尚未選擇圖片。", "error");
        return false;
    }

    if (!allowedTypes.includes(file.type)) {
        showMessage("圖片格式不符合，僅支援 JPG、JPEG、PNG、WEBP。", "error");
        return false;
    }

    if (file.size > maxFileSize) {
        showMessage("圖片太大，請選擇 5MB 以下的圖片。", "error");
        return false;
    }

    return true;
}


// 顯示圖片預覽
function showImagePreview(file) {
    const imageUrl = URL.createObjectURL(file);

    previewImage.src = imageUrl;
    previewSection.style.display = "grid";

    resultText.value = "";

    showMessage("圖片上傳成功，可以開始情境分析。", "success");
}


// 處理選擇圖片
function handleImageFile(file) {
    if (!checkImageFile(file)) {
        return;
    }

    selectedFile = file;
    showImagePreview(file);
}


// 點擊「選擇圖片」按鈕
chooseImageBtn.addEventListener("click", function (event) {
    event.stopPropagation();
    imageInput.click();
});


// 點擊上傳區塊也可以選圖片
uploadBox.addEventListener("click", function () {
    imageInput.click();
});


// 使用 input 選擇圖片
imageInput.addEventListener("change", function () {
    const file = imageInput.files[0];
    handleImageFile(file);
});


// 拖曳進入上傳區
uploadBox.addEventListener("dragover", function (event) {
    event.preventDefault();
    uploadBox.classList.add("drag-over");
});


// 拖曳離開上傳區
uploadBox.addEventListener("dragleave", function () {
    uploadBox.classList.remove("drag-over");
});


// 拖曳放開圖片
uploadBox.addEventListener("drop", function (event) {
    event.preventDefault();
    uploadBox.classList.remove("drag-over");

    const file = event.dataTransfer.files[0];
    handleImageFile(file);
});


// 呼叫後端 AI 情境分析 API
async function analyzeImage() {
    if (isAnalyzing) {
        showMessage("AI 正在分析圖片，請稍候，不要重複點擊。", "loading");
        return;
    }

    if (!checkImageFile(selectedFile)) {
        return;
    }

    const provider = providerSelect.value;

    isAnalyzing = true;

    const formData = new FormData();
    formData.append("image", selectedFile);
    formData.append("provider", provider);

    showMessage(`AI 正在使用 ${provider} 分析圖片，請稍候...`, "loading");

    resultText.value =
        `AI 正在使用 ${provider} 分析圖片，請稍候...\n\n` +
        "系統正在將圖片送到 Python 後端，並呼叫指定模型進行情境分析。\n" +
        "如果使用 Ollama，本機模型第一次載入可能會比較久。";

    analyzeBtn.disabled = true;
    reanalyzeBtn.disabled = true;
    postFbBtn.disabled = true;

    analyzeBtn.textContent = "分析中...";
    reanalyzeBtn.textContent = "請稍候";
    postFbBtn.textContent = "分析完成後可發佈";

    try {
        const response = await fetch("/api/analyze", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!data.success) {
            resultText.value =
                "AI 情境分析失敗。\n\n" +
                "錯誤訊息：\n" +
                (data.message || "分析失敗，請稍後再試。");

            showMessage(data.message || "分析失敗。", "error");
            return;
        }

        resultText.value = data.text;
        showMessage(`分析完成，目前使用模型來源：${provider}`, "success");

    } catch (error) {
        resultText.value =
            "呼叫後端分析 API 失敗。\n\n" +
            "可能原因：\n" +
            "1. Flask 後端沒有啟動。\n" +
            "2. /api/analyze 路由發生錯誤。\n" +
            "3. AI 模型 API 呼叫失敗。\n" +
            "4. 網路連線異常。";

        showMessage("呼叫後端分析 API 失敗，請確認 Flask 是否正常啟動。", "error");

    } finally {
        isAnalyzing = false;

        analyzeBtn.disabled = false;
        reanalyzeBtn.disabled = false;
        postFbBtn.disabled = false;

        analyzeBtn.textContent = "情境分析";
        reanalyzeBtn.textContent = "重新分析";
        postFbBtn.textContent = "發送到 FB 粉絲專頁";
    }
}


// 發送到 FB 粉絲專頁
async function postToFacebook() {
    if (isPosting) {
        showMessage("正在發佈到 FB，請稍候，不要重複點擊。", "loading");
        return;
    }

    if (!checkImageFile(selectedFile)) {
        return;
    }

    const message = resultText.value.trim();

    if (!message) {
        showMessage("貼文文字是空的，請先進行情境分析或手動輸入內容。", "error");
        return;
    }

    if (message.includes("AI 正在使用")) {
        showMessage("圖片還在分析中，請等待分析完成後再發佈。", "error");
        return;
    }

    isPosting = true;

    const formData = new FormData();
    formData.append("image", selectedFile);
    formData.append("message", message);

    showMessage("正在發佈到 FB 粉絲專頁，請稍候...", "loading");

    analyzeBtn.disabled = true;
    reanalyzeBtn.disabled = true;
    postFbBtn.disabled = true;

    postFbBtn.textContent = "發佈中...";

    try {
        const response = await fetch("/api/post-to-facebook", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!data.success) {
            showMessage(data.message || "FB 發佈失敗。", "error");
            return;
        }

        showMessage("發佈成功，已送到 FB 粉絲專頁。", "success");

    } catch (error) {
        showMessage("呼叫 FB 發佈 API 失敗，請確認 Flask 是否正常啟動。", "error");

    } finally {
        isPosting = false;

        analyzeBtn.disabled = false;
        reanalyzeBtn.disabled = false;
        postFbBtn.disabled = false;

        analyzeBtn.textContent = "情境分析";
        reanalyzeBtn.textContent = "重新分析";
        postFbBtn.textContent = "發送到 FB 粉絲專頁";
    }
}


// 綁定按鈕事件
analyzeBtn.addEventListener("click", analyzeImage);
reanalyzeBtn.addEventListener("click", analyzeImage);
postFbBtn.addEventListener("click", postToFacebook);