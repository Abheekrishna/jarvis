import os
import shutil


def organize_folder(folder_path):

    if not os.path.exists(folder_path):
        return "Folder not found."

    for item in os.listdir(folder_path):

        full_path = os.path.join(folder_path, item)

        if not os.path.isfile(full_path):
            continue

        extension = os.path.splitext(item)[1].lower()

        if extension in [".jpg", ".jpeg", ".png", ".gif"]:
            category = "Images"

        elif extension in [".pdf", ".docx", ".txt"]:
            category = "Documents"

        elif extension in [".mp4", ".avi", ".mov"]:
            category = "Videos"

        elif extension in [".zip", ".rar", ".7z"]:
            category = "Archives"

        else:
            category = "Others"

        target_folder = os.path.join(folder_path, category)

        os.makedirs(target_folder, exist_ok=True)

        shutil.move(
            full_path,
            os.path.join(target_folder, item)
        )

    return "Folder organized successfully."