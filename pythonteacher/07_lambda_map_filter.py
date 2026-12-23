# 07. lambda, map, filter

# lambda: പേര് വേണ്ടാത്ത ചെറിയ ഒറ്റ വരി function.
# പലപ്പോഴും sort ചെയ്യാൻ ഉപയോഗിക്കും.
students = [("Anu", 90), ("Ravi", 75), ("Meera", 85)]
students.sort(key=lambda s: s[1])   # മാർക്ക് (രണ്ടാമത്തേത്) നോക്കി sort
print(students)  # [('Ravi', 75), ('Meera', 85), ('Anu', 90)]

nums = [1, 2, 3, 4]

# map: എല്ലാത്തിലും ഒരേ പണി ചെയ്യുന്നു (ഇവിടെ സംഖ്യയെ വാചകമാക്കുന്നു)
print(list(map(str, [1, 2, 3])))              # ['1', '2', '3']

# filter: നിബന്ധന പാലിക്കുന്നവ മാത്രം അരിച്ചെടുക്കുന്നു
print(list(filter(lambda n: n > 2, nums)))   # [3, 4]
