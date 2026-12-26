import platform
import sys

print(sys.version_info[:2] >= (3, 8), platform.python_implementation())
print(sys.maxsize > 2 ** 31, sys.getrecursionlimit())
print(type(sys.argv), type(sys.path))
