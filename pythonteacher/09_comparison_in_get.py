# 09. Chained comparison, in, dict.get

# Chained comparison: രണ്ട് നിബന്ധന and ഇല്ലാതെ ഒറ്റയടിക്ക്
x = 15
print(10 < x < 20)   # True   (10 < x and x < 20 എന്നതിന് തുല്യം)

# in: പല or എഴുതുന്നതിന് പകരം "ഇതിൽ ഉണ്ടോ" എന്ന് നോക്കാൻ
color = "red"
print(color in ("red", "green", "blue"))  # True

# dict.get: key ഇല്ലെങ്കിൽ error വരാതെ ഒരു default വില തരുന്നു
d = {"Anu": 90, "Ravi": 75}
print(d.get("Anu", 0))    # 90
print(d.get("Meera", 0))  # 0   (Meera ഇല്ല, അതുകൊണ്ട് default 0)
