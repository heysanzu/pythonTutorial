from dataclasses import dataclass, field

@dataclass(order=True)
class Task:
    priority: int
    name: str = field(compare=False)
    done: bool = field(default=False, compare=False)

tasks = [Task(3, "write"), Task(1, "plan"), Task(2, "code")]
print([t.name for t in sorted(tasks)])
print(tasks[0])
