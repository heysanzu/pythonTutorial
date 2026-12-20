import argparse
import os
import sys

def build_parser():
    parser = argparse.ArgumentParser(description="Greets someone from the command line.")
    parser.add_argument("--name", default="World", help="who to greet")
    parser.add_argument("--times", type=int, default=1, help="how many times")
    parser.add_argument("--shout", action="store_true", help="use capital letters")
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    message = f"Hello, {args.name}!"
    if args.shout:
        message = message.upper()
    for _ in range(args.times):
        print(message)

if __name__ == "__main__":
    main(sys.argv[1:])
    print("python", sys.version.split()[0], "on", sys.platform)
    print("current folder:", os.path.basename(os.getcwd()))
    print("HOME set:", "HOME" in os.environ)
