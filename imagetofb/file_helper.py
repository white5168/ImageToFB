import os
import uuid
from werkzeug.utils import secure_filename

from config import UPLOAD_FOLDER, ALLOWED_EXTENSIONS


def allowed_file(filename):
    """
    檢查圖片副檔名是否允許
    """
    if "." not in filename:
        return False

    file_ext = filename.rsplit(".", 1)[1].lower()
    return file_ext in ALLOWED_EXTENSIONS


def save_uploaded_file(file):
    """
    儲存上傳圖片
    使用 uuid 產生新檔名，避免檔名重複
    """
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    original_filename = secure_filename(file.filename)
    file_ext = original_filename.rsplit(".", 1)[1].lower()

    new_filename = f"{uuid.uuid4().hex}.{file_ext}"
    save_path = os.path.join(UPLOAD_FOLDER, new_filename)

    file.save(save_path)

    return save_path