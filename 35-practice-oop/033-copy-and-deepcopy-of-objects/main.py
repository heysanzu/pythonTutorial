import copy

class Team:
    def __init__(self, members):
        self.members = members

a = Team(["ana", "raj"])
shallow = copy.copy(a)
deep = copy.deepcopy(a)
a.members.append("lee")
print(shallow.members, deep.members)
