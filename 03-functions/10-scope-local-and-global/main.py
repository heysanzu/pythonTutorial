x = "global"

def show():
    x = "local"
    print("inside:", x)

show()
print("outside:", x)

counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print("counter:", counter)

def read_only():
    return counter + 100

print(read_only())

def broken():
    try:
        print(total)
        total = 1
    except UnboundLocalError as error:
        print("UnboundLocalError:", error)

broken()
