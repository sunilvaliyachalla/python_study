# 04. zip, enumerate

names = ["Anu", "Ravi"]
marks = [90, 75]

# --- zip (ജോഡി ആക്കൽ) ---
# രണ്ട് ലിസ്റ്റുകളിൽ നിന്ന് ഒരേ സ്ഥാനത്തുള്ളവ ഒരുമിച്ച് എടുക്കുന്നു.
# ഒരു ക്ലാസ്സിലെ പേരും മാർക്കും ചേർത്തുവെക്കുന്നത് പോലെ.
for n, m in zip(names, marks):
    print(n, m)
# Anu 90
# Ravi 75

# രണ്ട് ലിസ്റ്റിൽ നിന്ന് നേരിട്ട് ഡിക്ഷണറിയും ഉണ്ടാക്കാം
d = dict(zip(names, marks))
print(d)        # {'Anu': 90, 'Ravi': 75}

# --- enumerate (എണ്ണം കൂടെ) ---
# loop-ൽ സാധനവും അതിന്റെ നമ്പറും ഒരുമിച്ച് കിട്ടാൻ. range(len(...)) വേണ്ട.
for i, name in enumerate(names, start=1):
    print(i, name)
# 1 Anu
# 2 Ravi
