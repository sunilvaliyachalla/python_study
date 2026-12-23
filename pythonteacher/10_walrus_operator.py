# 10. Walrus operator :=
# ഒരു വില കണ്ടുപിടിക്കുന്നതും അത് പരിശോധിക്കുന്നതും ഒരേ വരിയിൽ.

names = ["Anu", "Ravi"]

if (n := len(names)) > 1:
    print(f"{n} students")  # 2 students
