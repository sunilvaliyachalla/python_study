# പാഠം 4: Logic gates (OR, AND, NAND) Perceptron-കളായി, XOR ഒരു multi-layer network ആയി
#
# എല്ലാ gate-നും ഒരേ Perceptron function. മാറുന്നത് weights-ഉം അതിരും മാത്രം.
#   OR   : weights 1, 1   അതിര് 1   (ഒന്നെങ്കിലും on മതി)
#   AND  : weights 1, 1   അതിര് 2   (രണ്ടും വേണം - ബാങ്ക് locker-ന് രണ്ട് താക്കോൽ)
#   NAND : weights -1, -1 അതിര് -1  (രണ്ടും ഒരുമിച്ച് on ആകരുത്)
#
# Negative weight = "ഈ സൂചന ഉണ്ടെങ്കിൽ ഉത്തരം 'ഇല്ല' എന്നതിലേക്ക് തള്ളുക".
# Real world (NAND): ടീച്ചർ "രണ്ടുപേർ ഒരുമിച്ച് സംസാരിച്ചാൽ മാത്രം ശിക്ഷ" എന്ന് പറയുന്നു.
#
# XOR = AND( OR(a, b), NAND(a, b) )
#   Hidden layer: OR, NAND  (പുറത്ത് കാണാത്ത ചെറിയ ചോദ്യങ്ങൾ)
#   Output layer: AND       (അവസാന തീരുമാനം)


def p(inputs, weights, threshold):
    """ഒരു Perceptron: ഗുണിക്കുക, കൂട്ടുക, അതിരുമായി നോക്കുക."""
    score = sum(x * w for x, w in zip(inputs, weights))
    return 1 if score >= threshold else 0


def OR(a, b):
    return p([a, b], [1, 1], 1)


def AND(a, b):
    return p([a, b], [1, 1], 2)


def NAND(a, b):
    return p([a, b], [-1, -1], -1)


def XOR(a, b):
    return AND(OR(a, b), NAND(a, b))      # രണ്ട് layer


print(" a b | OR AND NAND | XOR")
print("-----+-------------+----")
for a in (0, 1):
    for b in (0, 1):
        print(f" {a} {b} |  {OR(a, b)}   {AND(a, b)}    {NAND(a, b)}  |  {XOR(a, b)}")

# ചിത്രം:
#
#   a ──┬──> [ OR   ] ──┐
#       │               ├──> [ AND ] ──> XOR
#   b ──┴──> [ NAND ] ──┘
#
#   Input      Hidden          Output
