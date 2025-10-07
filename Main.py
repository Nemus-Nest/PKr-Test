import argparse

from os import system
from TestFlows import *

system("cls")


if __name__ == "__main__":
    print("Starting PKr Tests ...")
    workspace_owner, workspace_listener = "Moit", "Palas"

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=2,
        help="Increase verbosity level (-v, -vv)",
    )
    args = parser.parse_args()
    setup_logging(args.verbose)

    # Build PKr-Cli, PKr-Base & PKr-Server
    build()

    success = test1(workspace_owner, workspace_listener)
    if not success:
        exit(1)

    print("PKr Tests: [✅ PASS]")
