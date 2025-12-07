import os
import shutil

#path to downloads folder
main_folder = os.path.join(os.path.expanduser("~"), "Downloads")

#creation of the new main folders, if they don't exist, where files will be sorted
docs_files_folder = main_folder + "/docs_files"
install_files_folder = main_folder + "/install_files"
media_files_folder = main_folder + "/media_files"

if not os.path.exists(docs_files_folder):
    os.makedirs(docs_files_folder)
    print("folder for documents created")
if not os.path.exists(install_files_folder):
    os.makedirs(install_files_folder)
    print("folder for installation files created")
if not os.path.exists(media_files_folder):
    os.makedirs(media_files_folder)
    print("folder for media created")

#file extensions used to sort in corresponding folders
doc_ext = {".txt", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".csv", ".odt"}
install_ext = {".exe", ".msi", ".bat", ".cmd", ".iso", ".log", ".zip", ".p12"}
media_ext = {".jpg", ".jpeg", ".png", ".gif", ".mp4", ".mov", ".avi", ".mkv", ".svg", ".webp"}

#iterates through all files in downloads and moves them to correct category folder based on extension
for files in os.listdir(main_folder):

    ext = os.path.splitext(files)[1]
    if ext in doc_ext:
        shutil.move(main_folder + f"/{files}",docs_files_folder)
    elif ext in install_ext:
        shutil.move(main_folder + f"/{files}",install_files_folder)
    elif ext in media_ext:
        shutil.move(main_folder + f"/{files}",media_files_folder)
    else:
        print(files, "unknown format")

