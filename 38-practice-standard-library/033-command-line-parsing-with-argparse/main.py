import argparse

parser = argparse.ArgumentParser(description="Greeter")
parser.add_argument("name")
parser.add_argument("--times", type=int, default=1)
parser.add_argument("--shout", action="store_true")
args = parser.parse_args(["Sam", "--times", "2", "--shout"])
for _ in range(args.times):
    print(args.name.upper() if args.shout else args.name)
