import os
import shutil

path = input("Enter the path to the directory you want to organise: ")

contents = os.listdir(path)

images = (".jpg", ".jpeg", ".png")
docs = (".pdf", "docx", ".txt")
archives = (".zip", ".rar", ".7z")
disk_images = (".iso", ".dmg", ".vdi")


def move_file(file, folder):
    if not os.path.exists(f"{path}/{folder}"):
        os.mkdir(f"{path}/{folder}")
    shutil.move(f"{path}/{file}", f"{path}/{folder}/{file}")


for file in contents:
    if file.endswith(images):
        move_file(file, "Images")
    elif file.endswith(docs):
        move_file(file, "Documents")
    elif file.endswith(archives):
        move_file(file, "Archives")
    elif file.endswith(disk_images):
        move_file(file, "Disk Images")
