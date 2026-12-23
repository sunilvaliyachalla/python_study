# പാഠം 7: XOR network സ്വയം പഠിക്കുന്നു (numpy, backpropagation)
#
# പാഠം 4-ൽ OR, NAND, AND weights നമ്മൾ കൈകൊണ്ട് ഇട്ടു.
# ഇവിടെ weights random-ആയി തുടങ്ങുന്നു, network അവ സ്വയം കണ്ടെത്തുന്നു.
#
# പാഠം 6-ലെ അതേ ആശയം. വ്യത്യാസം രണ്ട് മാത്രം:
#   1. numpy: ഒരുപാട് weights ഒരുമിച്ച് (matrix)
#   2. sigmoid: ഉത്തരം 0-1 ഇടയിലാക്കുന്ന ഒരു പടി കൂടി, out*(1-out) അതിന്റെ കുറ്റം
#
# Run ചെയ്യാൻ numpy വേണം:  pip install numpy

import numpy as np

np.random.seed(1)      # എല്ലാ തവണയും ഒരേ ഫലം കിട്ടാൻ

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

W1 = np.random.randn(2, 4)     # input -> hidden (4 neurons)
W2 = np.random.randn(4, 1)     # hidden -> output
b1 = np.zeros(4)
b2 = np.zeros(1)


def sig(z):
    return 1 / (1 + np.exp(-z))    # ഏത് number-നെയും 0-1 ഇടയിലാക്കുന്നു


for step in range(5001):
    # 1. മുന്നോട്ട്: ഉത്തരം കണക്കാക്കുക
    h = sig(X @ W1 + b1)       # hidden layer
    out = sig(h @ W2 + b2)     # output

    # 2. തെറ്റ്
    err = out - y

    # 3. പിന്നോട്ട്: കുറ്റം കൈമാറുക
    d2 = err * out * (1 - out)          # output-ന്റെ കുറ്റം
    d1 = (d2 @ W2.T) * h * (1 - h)      # hidden-ന് കിട്ടുന്ന പങ്ക് (വലിയ weight-ന് കൂടുതൽ കുറ്റം)

    # 4. ചെറുതായി തിരുത്തുക
    W2 -= h.T @ d2
    b2 -= d2.sum(0)
    W1 -= X.T @ d1
    b1 -= d1.sum(0)

    if step % 1000 == 0:
        loss = float((err ** 2).mean())
        print(f"step {step:4}: തെറ്റ് {loss:.4f}")

print("\nഉത്തരം:", out.round(2).ravel(), " (ശരി: 0 1 1 0)")
