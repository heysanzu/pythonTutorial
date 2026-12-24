import textwrap

paragraph = "Python is easy to learn and powerful enough to build real applications."
for line in textwrap.wrap(paragraph, width=24):
    print(line)
