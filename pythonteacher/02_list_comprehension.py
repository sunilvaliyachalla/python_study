# 02. List comprehension: loop ഒറ്റ വരിയിൽ
# ഒരു ലിസ്റ്റിലെ ഓരോന്നിനും എന്തെങ്കിലും ചെയ്ത് പുതിയ ലിസ്റ്റ് ഉണ്ടാക്കാൻ.

nums = [1, 2, 3, 4]

# സാധാരണ loop
squares = []
for n in nums:
    squares.append(n * n)
print(squares)  # [1, 4, 9, 16]

# ചുരുക്കിയ രീതി
squares = [n * n for n in nums]
print(squares)  # [1, 4, 9, 16]

# --- Comprehension + if (അരിച്ചെടുക്കൽ) ---
# അരിപ്പ പോലെ, നിബന്ധന പാലിക്കുന്നവ മാത്രം എടുക്കുന്നു.
# if വരുന്നത് for-ന് ശേഷം.
evens = [n for n in nums if n % 2 == 0]
print(evens)    # [2, 4]

# --- Comprehension + if-else (മാറ്റം വരുത്തൽ) ---
# ഓരോന്നിനും രണ്ടിൽ ഒരു ഫലം കൊടുക്കുന്നു.
# ശ്രദ്ധിക്കുക: ഇവിടെ if-else for-ന് മുമ്പാണ് വരുന്നത്.
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
print(labels)   # ['odd', 'even', 'odd', 'even']
