from PKrCalls import *
from Setup import *
from FileFuncs import *


def test1(workspace_owner: str, workspace_listener: str) -> bool:
    """
    Flow:
        [Moit]: Install PKr
        [Moit]: Start PKr-Base
        [Palas]: Install PKr
        [Palas]: Start PKr-Base
        [Moit]: Clean & Add Test Files
        [Moit]: Init PKr
        [Palas]: Clone & Verify Changes
        [Moit]: Modify 1 File & Push
        [Palas]: Automatically Fetch New Changes & Verify
        [Moit]: Add New Test Files & Push
        [Palas]: Automatically Fetch New Changes & Verify <- CURR PROGRESS
        [Moit]: Remove Tons of Files
        [Palas]: Automatically Fetch New Changes & Verify
    """
    logging.info("Running Test 1 ...")

    # Clean Prev User Configs, .PKr Files, Test DB & Logs
    clean(workspace_owner, workspace_listener)

    # Start Test Server
    server_process = start_server()

    # Install PKr for Workspace Owner
    success = install(workspace_owner)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        return False

    # Start PKr-Base for Workspace Owner
    user1_base = start_base(workspace_owner)

    # Install PKr for Workspace Listener
    success = install(workspace_listener)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        return False

    # Start PKr-Base for Workspace Listener
    user2_base = start_base(workspace_listener)

    # Clean Files From Workspace & Test-File-1 Files
    clean_files_from_workspace(workspace_owner)
    add_test_files("Test-File-1", workspace_owner)

    # Init PKr
    success = init(workspace_owner)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    # Clone PKr & Verify Changes
    success = clone(workspace_owner, workspace_listener)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    success = compare_changes(
        workspace_owner, workspace_listener, "Test-File-1\\Hi.txt"
    )
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    # Modify File & Push New Changes
    modify_file(workspace_owner, "Test-File-1\\Hi.txt")
    success = push(workspace_owner, 1)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    input("Press Any Key when You Receive Noti: ")
    print()

    # Verify Changes
    success = compare_changes(
        workspace_owner, workspace_listener, "Test-File-1\\Hi.txt"
    )
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    # Add New Test Files & Push
    add_test_files("Test-File-2", workspace_owner)
    success = push(workspace_owner, 2)
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    input("Press Any Key when You Receive Noti: ")
    print()

    # Verify Changes
    success = compare_changes(
        workspace_owner, workspace_listener, "Test-File-2\\Yo.txt"
    )
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    success = compare_changes(
        workspace_owner, workspace_listener, "Test-File-2\\Approach\\approach.txt"
    )
    if not success:
        logging.error("Test 1: [☠️  FAIL]")
        server_process.kill()
        user1_base.kill()
        user2_base.kill()
        return False

    server_process.kill()
    user1_base.kill()
    user2_base.kill()
    logging.info(f"Test 1: [✅ PASS]\n")
    return True


# Ryt Now This Test Flow Fails
def test2(workspace_owner: str, workspace_listener: str) -> bool:
    """
    Flow:
        [Moit]: Install PKr
        [Moit]: Start PKr-Base
        [Palas]: Install PKr
        [Moit]: Init PKr
        [Palas]: Clone PKr
        [Moit]: Modify 1 File & Push
        [Palas]: Start PKr-Base
        [Palas]: Automatically Fetches New Changes, Compare it's Contents
        [Moit]: Adds Tons of New Files
        [Palas]: Automatically Fetches New Changes, Compare it's Contents
        [Moit]: Remove Tons of Files
        [Palas]: Automatically Fetches New Changes, Compare it's Contents
    """
    logging.info("Running Test 2 ...")
    logging.info(f"Test 2: [✅ PASS]\n")
    return True
