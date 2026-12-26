def balanced_quotes(text):
    return text.count('"') % 2 == 0 and text.count("'") % 2 == 0

for text in ('say "hi"', 'say "hi', "'single' quotes", "'unclosed"):
    print(text, balanced_quotes(text))
