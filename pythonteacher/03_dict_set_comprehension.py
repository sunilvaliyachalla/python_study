# 03. Dict comprehension, Set comprehension

nums = [1, 2, 3, 4]

# Dict comprehension: ഒറ്റ വരിയിൽ ഡിക്ഷണറി (key: value) ഉണ്ടാക്കാൻ.
sq = {n: n * n for n in nums}
print(sq)       # {1: 1, 2: 4, 3: 9, 4: 16}

# Set comprehension: ആവർത്തനം ഇല്ലാത്ത കൂട്ടം ഉണ്ടാക്കാൻ.
# ഒരേ വില പല തവണ വന്നാലും set-ൽ ഒരിക്കൽ മാത്രം.
s = {n % 3 for n in [1, 2, 3, 4, 5, 6]}
print(s)        # {0, 1, 2}
