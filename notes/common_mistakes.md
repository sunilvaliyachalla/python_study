# ശ്രദ്ധിക്കേണ്ട തെറ്റുകൾ

| തെറ്റ് | ശരി | കാരണം |
|---|---|---|
| `{'name': anu}` | `{'name': 'Anu'}` | Quotes ഇല്ലെങ്കിൽ variable ആയി കരുതും |
| `print data` | `print(data)` | `print`-ന് bracket നിർബന്ധം |
| `for d in a` | `for d in a:` | വരിയുടെ അവസാനം `:` വേണം |
| `for key, data in d:` | `for key, data in d.items():` | `d` മാത്രം ആയാൽ key മാത്രം കിട്ടും |
| `d.grade` | `d['grade']` | Dictionary-യിൽ `[ ]` ഉപയോഗിക്കണം |
| `el:` | `else:` | മുഴുവൻ എഴുതണം |
| `passed++` | `passed += 1` | Python-ൽ `++` ഇല്ല |
| `return` loop-ന്റെ ഉള്ളിൽ | `return` loop കഴിഞ്ഞ് | ഉള്ളിലായാൽ ആദ്യത്തെ തവണ തന്നെ നിൽക്കും |

## Run ചെയ്യുന്നതിന് മുമ്പ്

1. `for`, `if`, `elif`, `else`, `def` വരികൾ `:` കൊണ്ട് തീർന്നോ?
2. അടുത്ത വരി 4 space അകത്താണോ?
3. `print`-ന് bracket ഉണ്ടോ?
4. `$`, `;`, `=>` ബാക്കിയുണ്ടോ?

## VS Code-ൽ indentation ശരിയാക്കാൻ

- **Ruff**: സേവ് ചെയ്യുമ്പോൾ കോഡ് അടുക്കിവെക്കും (Format On Save ഓൺ ആക്കണം).
- **indent-rainbow**: ഓരോ അകലത്തിനും ഓരോ നിറം കാണിക്കും.
- Tab-ഉം space-ഉം കലർന്നാൽ Command Palette-ൽ "Convert Indentation to Spaces".
