# പാഠം 3: ഒരു Perceptron-ന് പഠിക്കാൻ പറ്റാത്ത data (XOR)
#
# Real world: കോണിപ്പടിയിലെ two-way switch. മുകളിലും താഴെയും ഓരോ switch.
#   രണ്ടും off   -> ലൈറ്റ് off
#   ഒന്ന് മാത്രം on -> ലൈറ്റ് on
#   രണ്ടും on    -> ലൈറ്റ് off
# ഇതിനെ XOR എന്ന് പറയും.
#
# Perceptron മാർക്ക് കൂട്ടി ഒരു അതിര് മാത്രം നോക്കുന്നു.
# "കൂടുതൽ മാർക്ക് ആയാൽ വീണ്ടും ഇല്ല" എന്ന് പറയാൻ ഒറ്റ അതിരിന് പറ്റില്ല.
# അതുകൊണ്ട് എത്ര epoch ഓടിച്ചാലും തെറ്റ് 0 ആകില്ല.
# (1969-ൽ ഇത് കണ്ടെത്തിയപ്പോൾ AI ഗവേഷണം വർഷങ്ങളോളം നിലച്ചു.)

weights = {"a": 0, "b": 0}
threshold = 0


def decide(c):
    score = sum(weights[k] * c[k] for k in weights)
    return 1 if score >= threshold else 0


def learn(c, correct):
    global threshold
    error = correct - decide(c)
    for k in weights:
        weights[k] += error * c[k]
    threshold -= error
    return 1 if error != 0 else 0


data = [
    ({"a": 0, "b": 0}, 0),
    ({"a": 1, "b": 0}, 1),
    ({"a": 0, "b": 1}, 1),
    ({"a": 1, "b": 1}, 0),
]

for epoch in range(1, 11):
    mistakes = sum(learn(c, y) for c, y in data)
    print(f"Epoch {epoch}: തെറ്റുകൾ {mistakes}  " + "#" * mistakes)

print("\nതെറ്റ് ഒരിക്കലും 0 ആയില്ല. പരിഹാരം: പല Perceptron-കൾ layers ആയി അടുക്കുക (അടുത്ത പാഠം).")
