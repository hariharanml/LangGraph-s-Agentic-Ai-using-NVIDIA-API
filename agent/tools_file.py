
from langchain.tools import tool
import os
import shutil

@tool
def organize_downloads(input_text: str) -> str:
    """
    Organizes the user's Downloads folder by file extension.
    """
    downloads_path = os.path.expanduser("~/Downloads")

    if not os.path.exists(downloads_path):
        return "Downloads folder not found."

    for file in os.listdir(downloads_path):
        file_path = os.path.join(downloads_path, file)

        if os.path.isfile(file_path):
            ext = file.split(".")[-1] if "." in file else "others"
            folder = os.path.join(downloads_path, ext)

            os.makedirs(folder, exist_ok=True)
            shutil.move(file_path, os.path.join(folder, file))

    return "Downloads folder organized successfully."