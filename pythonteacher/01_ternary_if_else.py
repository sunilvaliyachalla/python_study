# 01. if-else ഒറ്റ വരിയിൽ (ternary)
# രണ്ടിൽ ഒന്ന് തിരഞ്ഞെടുക്കാൻ നാല് വരി വേണ്ട.
# "ശരിയാണെങ്കിൽ ഇത്, അല്ലെങ്കിൽ അത്" എന്ന് ഒറ്റ വരിയിൽ പറയാം.

age = 20

# സാധാരണ രീതി (നാല് വരി)
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
print(status)   # Adult

# ചുരുക്കിയ രീതി (ഒറ്റ വരി)
status = "Adult" if age >= 18 else "Minor"
print(status)   # Adult

# മറ്റൊരു ഉദാഹരണം: മാർക്ക് നോക്കി Pass / Fail
mark = 35
result = "Pass" if mark >= 40 else "Fail"
print(result)   # Fail
