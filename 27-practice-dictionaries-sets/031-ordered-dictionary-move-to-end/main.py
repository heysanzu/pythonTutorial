from collections import OrderedDict

recent = OrderedDict.fromkeys(["home", "docs", "news", "ide"])
recent.move_to_end("home")
print(list(recent))
recent.move_to_end("ide", last=False)
print(list(recent))
