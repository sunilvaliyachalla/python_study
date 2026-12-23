# പാഠം 5: Training കഴിഞ്ഞ് കിട്ടുന്ന "model" എന്താണ്?
#
# Training കഴിഞ്ഞ് save ചെയ്യുന്ന file-ൽ ഉള്ളത് പഠിച്ചെടുത്ത numbers (weights) മാത്രം.
# Model പൂർണ്ണമാകാൻ ആ numbers എങ്ങനെ ഉപയോഗിക്കണം എന്ന code (architecture) കൂടി വേണം.
#
# Real world: അമ്മയുടെ സാമ്പാർ recipe.
#   "പരിപ്പ് 1 കപ്പ്, പുളി 2 സ്പൂൺ" എന്ന അളവുകൾ = weights (file)
#   "വേവിക്കുക, ചേർക്കുക, തിളപ്പിക്കുക" എന്ന രീതി = architecture (code)
#
# PyTorch .pt, .safetensors എല്ലാം ലക്ഷക്കണക്കിന് floating numbers ആണ്.
# ONNX = Open Neural Network Exchange. Weights-ഉം architecture-ഉം ഒരേ file-ൽ വെക്കും,
# അതുകൊണ്ട് Android, Windows, browser എവിടെയും model class code ഇല്ലാതെ run ചെയ്യാം.

import json

# പാഠം 2-ൽ WillHire Perceptron train ചെയ്ത് കിട്ടിയ weights
weights = {"relevant": 4, "skill": 1, "experience": 3}
threshold = 2

# 1. Save: "trained model" file. വെറും 4 numbers.
with open("model.json", "w") as f:
    json.dump({"weights": weights, "threshold": threshold}, f)

with open("model.json") as f:
    print("model.json-ൽ ഉള്ളത്:", f.read())

# 2. Load: വേറെ ഒരു program-ൽ ഉപയോഗിക്കുന്നത് പോലെ
with open("model.json") as f:
    m = json.load(f)


def decide(c):          # ഇതാണ് architecture (ഗുണിക്കുക, കൂട്ടുക, അതിരുമായി നോക്കുക)
    score = sum(m["weights"][k] * c[k] for k in c)
    return 1 if score >= m["threshold"] else 0


print("Meera:", decide({"relevant": 1, "skill": 0, "experience": 0}))   # 1
print("Sona :", decide({"relevant": 0, "skill": 1, "experience": 0}))   # 0
