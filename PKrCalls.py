import logging

from subprocess import Popen, PIPE, STDOUT


def start_server() -> Popen:
    logging.debug("Starting PKr-Server ...")

    cmd = ["Server\\PKr-Server.exe", "test"]
    process = Popen(
        cmd,
        cwd="Server",
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
    )
    logging.debug(f"Started PKr-Server [✅ PASS]\n")
    return process


def install(user: str) -> bool:
    logging.debug(f"Installing PKr for {user} ...")

    cmd = [
        "PKr-Cli.exe",
        "debug",
        "--fp",
        f"..\\{user}-Config",
        "install",
    ]
    process = Popen(
        cmd,
        cwd=user,
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
        shell=True,
    )

    process.stdin.write(f"{user}\n")  # Username
    process.stdin.write(f"{user}\n")  # Password
    process.stdin.write("localhost:8081\n")  # Server IP
    process.stdin.flush()
    process.stdin.close()

    # Skip Debug Lines
    for _ in range(3):
        process.stdout.readline()

    lines = process.stdout.readlines()
    if "PKr Installed Successfully" not in lines[-1]:
        logging.error(f"Failed to Install PKr for {user} [☠️  FAIL]")
        logging.error("Logs: ")
        for line in lines:
            logging.error(line[:-1])
        print()
        return False

    process.stdout.close()
    process.terminate()
    process.wait()

    logging.debug(f"PKr Installed Successfully for {user} [✅ PASS]\n")
    return True


def start_base(user: str) -> Popen:
    logging.debug(f"Starting PKr-Base for {user} ...")

    cmd = [
        f"{user}\\PKr-Base.exe",
        "debug",
        "--fp",
        f"..\\{user}-Config",
    ]
    process = Popen(
        cmd,
        cwd=user,
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
    )
    logging.debug(f"Started PKr-Base for {user} [✅ PASS]\n")
    return process


def init(user: str) -> bool:
    logging.debug(f"Initializing PKr for {user} ...")

    cmd = [
        "PKr-Cli.exe",
        "debug",
        "--fp",
        f"..\\{user}-Config",
        "init",
    ]
    process = Popen(
        cmd,
        cwd=user,
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
        shell=True,
    )

    process.stdin.write(f"{user}\n")  # Workspace Password
    process.stdin.write("Workspace Init\n")  # Workspace Push Description
    process.stdin.flush()
    process.stdin.close()

    # Skip Debug Lines
    for _ in range(3):
        process.stdout.readline()

    lines = process.stdout.readlines()
    if "Workspace Initialized Successfully" not in lines[-1]:
        logging.error(f"Failed to Initialize PKr for {user} [☠️  FAIL]")
        logging.error("Logs: ")
        for line in lines:
            logging.error(line[:-1])
        print()
        return False

    process.stdout.close()
    process.terminate()
    process.wait()

    logging.debug(f"PKr Initialized Successfully for {user} [✅ PASS]\n")
    return True


def clone(workspace_owner: str, workspace_listener: str) -> bool:
    logging.debug(f"Cloning from {workspace_owner} to {workspace_listener} ...")

    cmd = [
        "PKr-Cli.exe",
        "debug",
        "--fp",
        f"..\\{workspace_listener}-Config",
        "clone",
    ]
    process = Popen(
        cmd,
        cwd=workspace_listener,
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
        shell=True,
    )

    process.stdin.write(f"{workspace_owner}\n")  # Workspace Owner Username
    process.stdin.write(f"{workspace_owner}\n")  # Workspace Name
    process.stdin.write(f"{workspace_owner}\n")  # Workspace Password
    process.stdin.flush()
    process.stdin.close()

    # Skip Debug Lines
    for _ in range(3):
        process.stdout.readline()

    lines = process.stdout.readlines()
    if "Workspace Cloned Successfully" not in lines[-1]:
        logging.error(
            f"Failed to Clone PKr from {workspace_owner} to {workspace_listener} [☠️  FAIL]"
        )
        logging.error("Logs: ")
        for line in lines:
            logging.error(line[:-1])
        print()
        return False

    process.stdout.close()
    process.terminate()
    process.wait()

    logging.debug(
        f"Cloned Successfully from {workspace_owner} to {workspace_listener} [✅ PASS]\n"
    )
    return True


def push(workspace_owner: str, push_num: int) -> bool:
    logging.debug(f"Pushing Workspace for {workspace_owner} ...")

    cmd = [
        "PKr-Cli.exe",
        "debug",
        "--fp",
        f"..\\{workspace_owner}-Config",
        "push",
    ]
    process = Popen(
        cmd,
        cwd=workspace_owner,
        stdin=PIPE,
        stdout=PIPE,
        stderr=STDOUT,
        text=True,
        shell=True,
    )

    process.stdin.write(f"{workspace_owner}\n")  # Workspace Name
    process.stdin.write(f"Push Num: {push_num}\n")  # Workspace Push Description
    process.stdin.flush()
    process.stdin.close()

    # Skip Debug Lines
    for _ in range(3):
        process.stdout.readline()

    lines = process.stdout.readlines()
    if "Registered New Push Successfully" not in lines[-1]:
        logging.error(f"Failed to Push PKr for {workspace_owner} [☠️  FAIL]")
        logging.error("Logs: ")
        for line in lines:
            logging.error(line[:-1])
        print()
        return False

    process.stdout.close()
    process.terminate()
    process.wait()

    logging.debug(f"Pushed Workspace Successfully for {workspace_owner} [✅ PASS]\n")
    return True
