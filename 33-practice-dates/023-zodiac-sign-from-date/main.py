SIGNS = [(1, 20, "Capricorn"), (2, 19, "Aquarius"), (3, 21, "Pisces"), (4, 20, "Aries"), (5, 21, "Taurus"), (6, 21, "Gemini"), (7, 23, "Cancer"), (8, 23, "Leo"), (9, 23, "Virgo"), (10, 23, "Libra"), (11, 22, "Scorpio"), (12, 22, "Sagittarius")]

def zodiac(month, day):
    for m, d, sign in SIGNS:
        if (month, day) < (m, d):
            return sign
    return "Capricorn"

for month, day in ((1, 5), (3, 25), (8, 15), (12, 25)):
    print(month, day, zodiac(month, day))
