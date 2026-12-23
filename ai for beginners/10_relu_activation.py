# പാഠം 10: Activation function - ReLU
#
# Weights ഗുണിച്ച് കൂട്ടിയാൽ കിട്ടുന്നത് ഒരു നേർരേഖ മാത്രം. എത്ര layer വെച്ചാലും നേർരേഖ തന്നെ.
# വളവുള്ള കാര്യങ്ങൾ (XOR, മുഖം തിരിച്ചറിയൽ) പഠിക്കാൻ ഓരോ neuron-നും ശേഷം
# ഒരു "വളയ്ക്കുന്ന" പടി വേണം. അതാണ് activation.
#
# ReLU: negative ആണെങ്കിൽ 0, അല്ലെങ്കിൽ അതുപോലെ.
#
# Real world: ഓഫീസിലെ bonus. Target-ന് മുകളിൽ വിറ്റാൽ അധികം വിറ്റതിന് അനുസരിച്ച് bonus.
# താഴെ ആയാൽ bonus 0, പക്ഷേ ശമ്പളത്തിൽ നിന്ന് പിടിക്കില്ല.
#
# Sigmoid (പാഠം 7) 0-1 ഇടയിൽ ഞെരുക്കും. ReLU ലളിതമാണ്, വേഗത്തിൽ train ആകും.
# ഇന്നത്തെ മിക്ക networks-ഉം ReLU ആണ് ഉപയോഗിക്കുന്നത്.

import math


def relu(z):
    return max(0, z)


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


print("  z  | ReLU | sigmoid")
print("-----+------+--------")
for z in (-3, -1, 0, 2, 5):
    print(f" {z:3} | {relu(z):4} | {sigmoid(z):.2f}")

# ലളിതമായ ചിത്രം: ReLU-ന്റെ ആകൃതി (negative ഭാഗം പരന്നത്, positive ഭാഗം കയറ്റം)
print("\nReLU ചിത്രം:")
for z in range(-4, 6):
    print(f" {z:3} | " + "#" * relu(z))

# Bonus ഉദാഹരണം: target 100 sales
target = 100
for sold in (80, 100, 130):
    bonus = relu(sold - target) * 50      # അധികം വിറ്റ ഓരോ എണ്ണത്തിനും ₹50
    print(f"വിറ്റത് {sold}: bonus ₹{bonus}")
