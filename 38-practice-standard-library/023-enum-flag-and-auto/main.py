from enum import Flag, auto

class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXEC = auto()

mode = Permission.READ | Permission.WRITE
print(mode, Permission.READ in mode, Permission.EXEC in mode)
