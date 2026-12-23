# പാഠം 8: Learning rate (lr) - ഓരോ തിരുത്തലിലും എടുക്കുന്ന പടിയുടെ വലിപ്പം
#
# പാഠം 6-ലെ അതേ code (2 കൊടുത്താൽ 12 കിട്ടണം), lr മാത്രം മാറ്റി 30 steps ഓടിക്കുന്നു.
#
# Real world: ഇരുട്ടത്ത് താഴ്വരയിലേക്ക് ഇറങ്ങുന്നു.
#   ചെറിയ കാൽവെപ്പ് -> രാത്രി മുഴുവൻ എടുക്കും (lr വളരെ ചെറുത്)
#   വലിയ ചാട്ടം    -> താഴ്വര കടന്ന് എതിർ മലയിൽ കയറും (lr വലുത്)
#
# "തെറ്റ് കുറയുന്ന ദിശയിൽ ചെറിയ പടി വെച്ച് ഇറങ്ങുക" = Gradient Descent.
# Backpropagation ദിശ കണ്ടുപിടിക്കുന്നു, lr പടിയുടെ വലിപ്പം തീരുമാനിക്കുന്നു.
# PyTorch-ൽ: optim.SGD(model.parameters(), lr=0.01)


def run(lr, steps=30):
    x, target = 2, 12
    w1 = w2 = 1.0
    history = []
    for step in range(steps):
        h = x * w1
        out = h * w2
        history.append(out)
        err = out - target
        if abs(out) > 1e9:          # പൊട്ടിത്തെറിച്ചു (diverge), നിർത്തുക
            break
        blame_w2 = err * h          # രണ്ട് കുറ്റവും ആദ്യം കണക്കാക്കുക (പഴയ w2 വെച്ച്)
        blame_w1 = err * w2 * x
        w2 -= lr * blame_w2
        w1 -= lr * blame_w1
    return history


notes = {
    0.001: "വളരെ പതുക്കെ",
    0.01: "ശരി",
    0.05: "അങ്ങോട്ടും ഇങ്ങോട്ടും ചാടുന്നു",
    1: "പൊട്ടിത്തെറിച്ചു (diverge)",
}

for lr in (0.001, 0.01, 0.05, 1):
    hist = run(lr)
    first = " -> ".join(f"{v:.2f}" for v in hist[:5])
    print(f"lr {lr:<5}: {first} ...  അവസാനം {hist[-1]:.2f}   ({notes[lr]})")

# ലളിതമായ ചിത്രം: lr 0.01-ൽ ഉത്തരം 12-ലേക്ക് എത്തുന്നത്
print("\nlr 0.01 (ഓരോ # = 1, | = ലക്ഷ്യം 12):")
for i, v in enumerate(run(0.01)[:12], 1):
    print(f" step {i:2}: " + "#" * int(round(v)) + " " * max(0, 12 - int(round(v))) + "|")
