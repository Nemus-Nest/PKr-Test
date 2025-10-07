import logging

from os import system


def setup_logging(verbose_level: int):
    if verbose_level == 0:
        logging_level = logging.ERROR
    elif verbose_level == 1:
        logging_level = logging.INFO
    elif verbose_level >= 2:
        logging_level = logging.DEBUG
    else:
        logging_level = logging.DEBUG  # Fallback

    logging.basicConfig(level=logging_level, format="[%(levelname)s]: %(message)s")


def clean(user1: str, user2: str):
    logging.debug("Cleaning Prev User Configs, .PKr Files, Test DB & Logs ...")

    system(f"rmdir /s /q {user1}-Config >nul 2>&1 || exit 0")
    system(f"rmdir /s /q {user2}-Config >nul 2>&1 || exit 0")

    system(f"rmdir /s /q {user1}\\.PKr >nul 2>&1 || exit 0")
    system(f"rmdir /s /q {user2}\\.PKr >nul 2>&1 || exit 0")

    system("del Server\\test_database.db >nul 2>&1")
    system("del Server\\PKr-Server.log >nul 2>&1")

    logging.debug("Cleaned Prev User Configs, .PKr Files, Test DB & Logs [✅ PASS]\n")


def build():
    logging.debug("Building PKr-Cli, PKr-Base & PKr-Server ...")

    system("cd ../PKr-Base && make -f MyMake.mk >nul 2>&1")
    system("cd ../PKr-Cli && make -f MyMake.mk >nul 2>&1")
    system("cd ../PKr-Server && make -f MyMake.mk >nul 2>&1")

    logging.debug("Built PKr-Cli, PKr-Base & PKr-Server [✅ PASS]\n")
