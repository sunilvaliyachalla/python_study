# പാഠം 2: WillHire - interview-ന് വിളിക്കണോ? (Perceptron തെറ്റിൽ നിന്ന് പഠിക്കുന്നു)
#
# Real world: ഒരു HR manager മൂന്ന് സൂചന നോക്കി candidate-നെ interview-ന് വിളിക്കുന്നു.
#   relevant   = ആവശ്യമുള്ള skill-ൽ പരിചയം (ഏറ്റവും പ്രധാനം, weight 3)
#   skill      = ആവശ്യമുള്ള skills ഉണ്ടോ (weight 2)
#   experience = ആകെ പരിചയം (weight 1)
# ആകെ മാർക്ക് 4 കടന്നാൽ വിളിക്കും.
#
# തെറ്റിയാൽ (നല്ല ആളെ വിട്ടുപോയാൽ, അല്ലെങ്കിൽ പറ്റാത്ത ആളെ വിളിച്ചാൽ)
# ആ candidate-ന് ഉണ്ടായിരുന്ന സൂചനകളുടെ weight-ഉം അതിരും ഒരു പടി മാറും.

weights = {"relevant": 3, "skill": 2, "experience": 1}
threshold = 4


def decide(c):
    score = sum(weights[k] * c[k] for k in weights)
    return 1 if score >= threshold else 0      # 1 = interview


def learn(c, correct):
    """തെറ്റിയാൽ മാത്രം തിരുത്തുന്നു. തെറ്റിയോ എന്ന് (1/0) തിരികെ തരും."""
    global threshold
    error = correct - decide(c)        # ശരിയായാൽ 0, തെറ്റിയാൽ +1 അല്ലെങ്കിൽ -1
    for k in weights:
        weights[k] += error * c[k]     # ഉണ്ടായിരുന്ന സൂചനകൾ മാത്രം മാറും
    threshold -= error
    return 1 if error != 0 else 0


anu = {"relevant": 1, "skill": 1, "experience": 0}     # 3 + 2 = 5
ravi = {"relevant": 0, "skill": 0, "experience": 1}    # 1
print("Anu:", decide(anu), " Ravi:", decide(ravi))     # 1 0

# Meera: relevant experience മാത്രം. വിളിച്ചില്ല, പക്ഷേ മികച്ച ജോലിക്കാരി ആയിരുന്നു.
meera = {"relevant": 1, "skill": 0, "experience": 0}
print("\nMeera മുമ്പ്:", decide(meera))
learn(meera, 1)
print("learn(meera, 1) കഴിഞ്ഞ്:", weights, "അതിര്", threshold)
print("Meera ശേഷം:", decide(meera))

# Raju: ആകെ experience മാത്രം. വിളിക്കേണ്ടതായിരുന്നു.
raju = {"relevant": 0, "skill": 0, "experience": 1}
print("\nRaju മുമ്പ്:", decide(raju))
learn(raju, 1)
print("learn(raju, 1) കഴിഞ്ഞ്:", weights, "അതിര്", threshold)

# Sona: skill മാത്രം. വിളിച്ചു, പക്ഷേ ജോലിക്ക് പറ്റിയില്ല. (തിരുത്തൽ താഴോട്ട്)
sona = {"relevant": 0, "skill": 1, "experience": 0}
print("\nSona മുമ്പ്:", decide(sona))
learn(sona, 0)
print("learn(sona, 0) കഴിഞ്ഞ്:", weights, "അതിര്", threshold)
print("Sona:", decide(sona), " Raju:", decide(raju), " <- Raju വീണ്ടും തെറ്റി!")

# ഒരു തെറ്റ് തിരുത്തുമ്പോൾ പഴയത് വീണ്ടും തെറ്റാം.
# അതുകൊണ്ട് എല്ലാവരെയും പലതവണ (epochs) കാണിക്കുന്നു, എല്ലാം ശരിയാകുംവരെ.
print("\nEpoch loop:")
data = [(meera, 1, "Meera"), (raju, 1, "Raju"), (sona, 0, "Sona")]
for epoch in range(1, 11):
    mistakes = sum(learn(c, correct) for c, correct, name in data)
    print(f"  Epoch {epoch}: തെറ്റുകൾ {mistakes}", weights, "അതിര്", threshold)
    if mistakes == 0:              # ഒരു തെറ്റുമില്ലെങ്കിൽ നിർത്തുക
        break

for c, correct, name in data:
    print(f"  {name}: {decide(c)} (ശരി {correct})")
