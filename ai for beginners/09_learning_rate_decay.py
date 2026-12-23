# പാഠം 9: Learning rate decay - ഓരോ step കഴിയുമ്പോഴും lr പതുക്കെ കുറയ്ക്കുക
#
# പാഠം 8-ൽ lr 0.05 ആയപ്പോൾ ഉത്തരം 12-നെ ചാടിക്കടന്ന് അങ്ങോട്ടും ഇങ്ങോട്ടും കളിച്ചു.
# പരിഹാരം: തുടക്കത്തിൽ വലിയ പടി, ലക്ഷ്യത്തോട് അടുക്കുമ്പോൾ ചെറിയ പടി.
#
# Real world: car park ചെയ്യുമ്പോൾ ദൂരെ നിന്ന് വേഗത്തിൽ വരും,
# parking spot-ന് അടുത്തെത്തുമ്പോൾ brake ചവിട്ടി പതുക്കെ നീക്കും.
#
# പക്ഷേ decay വളരെ കൂടിയാൽ (0.1, ഓരോ step-ലും lr 90% കുറയും) lr പെട്ടെന്ന് പൂജ്യമാകും,
# ലക്ഷ്യം എത്തുന്നതിന് മുമ്പേ learning നിന്നുപോകും (മുമ്പേ brake മുഴുവൻ ചവിട്ടിയ car).
#
# PyTorch-ൽ: torch.optim.lr_scheduler.StepLR, CosineAnnealingLR


def run(lr, decay, steps=30):
    x, target = 2, 12
    w1 = w2 = 1.0
    history = []
    for step in range(steps):
        h = x * w1
        out = h * w2
        history.append(out)
        err = out - target
        blame_w2 = err * h
        blame_w1 = err * w2 * x
        w2 -= lr * blame_w2
        w1 -= lr * blame_w1
        lr = lr * decay        # decay 0.8 = ഓരോ step-ലും lr 20% കുറയ്ക്കുന്നു
    return history


for decay, name in ((1.0, "decay ഇല്ല"), (0.8, "decay 0.8"), (0.1, "decay 0.1")):
    hist = run(0.05, decay)
    first = " -> ".join(f"{v:.2f}" for v in hist[:6])
    print(f"{name:11}: {first} ...  30-ാം step: {hist[-1]:.2f}")
