from urllib.parse import quote, unquote, urlencode, urlparse

print(quote("python tutorial & more?"))
print(unquote("hello%20world%21"))
print(urlencode({"q": "learn python", "page": 2}))
u = urlparse("https://example.com:8080/path/page?x=1&y=2#top")
print(u.scheme, u.netloc, u.path, u.query, u.fragment)
