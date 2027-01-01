def profile(**kwargs):
    print("kwargs is", kwargs)
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

profile(name="Sam", age=21)
details = {"city": "Patna", "role": "student"}
profile(**details)

def make_tag(tag, text, **attributes):
    attrs = "".join(f' {k}="{v}"' for k, v in attributes.items())
    return f"<{tag}{attrs}>{text}</{tag}>"

print(make_tag("a", "home", href="/", title="Start"))

def everything(a, *args, key=0, **kwargs):
    return a, args, key, kwargs

print(everything(1, 2, 3, key=4, x=5, y=6))
