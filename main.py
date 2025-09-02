import os
import shutil

path = "/Users/dan/Downloads"

contents = os.listdir(path)

images = (".jpg", ".jpeg", ".png")
docs = (".pdf", "docx", ".txt")
archives = (".zip", ".rar", ".7z")
disk_images = (".iso", ".dmg", ".vdi")


for file in contents:
    if file.endswith(images):
        if not os.path.exists(f"{path}/Images"):
            os.mkdir(f"{path}/Images")
        shutil.move(f"{path}/{file}", f"{path}/Images/{file}")
    elif file.endswith(docs):
        if not os.path.exists(f"{path}/Docs"):
            os.mkdir(f"{path}/Docs")
        shutil.move(f"{path}/{file}", f"{path}/Docs/{file}")
    elif file.endswith(archives):
        if not os.path.exists(f"{path}/Archives"):
            os.mkdir(f"{path}/Archives")
        shutil.move(f"{path}/{file}", f"{path}/Archives/{file}")
    elif file.endswith(disk_images):
        if not os.path.exists(f"{path}/Disk-Images"):
            os.mkdir(f"{path}/Disk-Images")
        shutil.move(f"{path}/{file}", f"{path}/Disk-Images/{file}")
