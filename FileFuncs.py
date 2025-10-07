import os
import shutil
import logging


def modify_file(user: str, file_path: str):
    file_path = f"{user}\\{file_path}"

    with open(file_path, "r") as f:
        content = f.read()

    if content and content[-1] == "\n":
        content = content[:-1]
    else:
        content += "\n"

    with open(file_path, "w") as f:
        f.write(content)


def compare_changes(user1: str, user2: str, file_name: str) -> bool:
    user1_path = f"{user1}\\{file_name}"
    user2_path = f"{user2}\\{file_name}"

    logging.debug(f"Comparing File {user1_path} & {user2_path} ...")

    with open(user1_path, "r") as f:
        content1 = f.read()

    with open(user2_path, "r") as f:
        content2 = f.read()

    if content1 != content2:
        logging.error(
            f"Contents of File {user1_path} & {user2_path} aren't Identical [☠️  FAIL]"
        )
        return False

    logging.debug(f"Files {user1_path} & {user2_path} are Identical [✅ PASS]\n")
    return True


def add_test_files(test_file_name: str, user: str):
    logging.debug(f"Adding {test_file_name} into {user} ...")
    source_path = f"Test-Files\\{test_file_name}"
    dest_path = f"{user}\\{test_file_name}"

    shutil.copytree(source_path, dest_path)
    logging.debug(f"Added {test_file_name} into {user} [✅ PASS]\n")


def clean_files_from_workspace(workspace_path: str):
    logging.debug(f"Cleaning Files from {workspace_path} ...")
    files = os.listdir(workspace_path)

    for f in files:
        if f not in [
            ".PKr",
            "PKr-Base.exe",
            "PKr-Cli.exe",
            "PKr-Base",
            "PKr-Cli",
        ]:
            file_path = os.path.join(workspace_path, f)

            if os.path.isdir(file_path):
                shutil.rmtree(file_path)
            else:
                os.remove(file_path)
    logging.debug(f"Cleaned Files from {workspace_path} [✅ PASS]\n")
