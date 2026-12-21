import json

students = {}
next_id = 1

def handle(method, path, body=None):
    global next_id
    parts = path.strip("/").split("/")

    if parts[0] != "students":
        return 404, {"error": "not found"}

    if method == "POST" and len(parts) == 1:
        if not body or "name" not in body:
            return 400, {"error": "name is required"}
        students[next_id] = {"id": next_id, "name": body["name"]}
        next_id += 1
        return 201, students[next_id - 1]

    if method == "GET" and len(parts) == 1:
        return 200, list(students.values())

    if len(parts) == 2 and parts[1].isdigit():
        student = students.get(int(parts[1]))
        if student is None:
            return 404, {"error": "student not found"}
        if method == "GET":
            return 200, student
        if method == "DELETE":
            del students[student["id"]]
            return 204, None

    return 405, {"error": "method not allowed"}

for request in [
    ("POST", "/students", {"name": "Ana"}),
    ("POST", "/students", {}),
    ("GET", "/students/1", None),
    ("GET", "/students/9", None),
    ("DELETE", "/students/1", None),
    ("GET", "/students", None),
]:
    status, data = handle(*request)
    print(request[0], request[1], "->", status, json.dumps(data))
