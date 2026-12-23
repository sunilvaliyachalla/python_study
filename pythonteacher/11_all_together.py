# 11. എല്ലാം ചേർത്ത് ഒരു ഉദാഹരണം
# zip, comprehension, ternary (ഒറ്റ വരി if-else), f-string എന്നിവ ഒന്നിച്ച്.

names = ["Anu", "Ravi"]
marks = [90, 75]

result = [f"{n}: {'Pass' if m >= 80 else 'Fail'}" for n, m in zip(names, marks)]
print(result)   # ['Anu: Pass', 'Ravi: Fail']

# ഉപദേശം: ചുരുക്കുന്നത് വായിക്കാൻ എളുപ്പമാക്കാനാണ്.
# ഒരു വരി ഒറ്റനോട്ടത്തിൽ മനസ്സിലാകുന്നില്ലെങ്കിൽ,
# സാധാരണ loop-ഉം if-ഉം ആണ് അവിടെ നല്ലത്.
