# 08. join, f-string, slicing കൊണ്ട് reverse

names = ["Anu", "Ravi"]

# join: ലിസ്റ്റിനെ ഒരു വാചകമാക്കൽ. loop കൊണ്ട് ഓരോന്നും കൂട്ടിച്ചേർക്കേണ്ട.
print(", ".join(names))  # Anu, Ravi

# f-string: വാചകത്തിനുള്ളിൽ നേരിട്ട് വിലകൾ ചേർക്കാൻ
name, mark = "Anu", 90
print(f"{name} scored {mark}")  # Anu scored 90

# Slicing കൊണ്ട് reverse: [::-1] എന്നാൽ പിന്നിൽ നിന്ന് മുന്നോട്ട്
nums = [1, 2, 3, 4]
print(nums[::-1])     # [4, 3, 2, 1]
print("hello"[::-1])  # olleh
