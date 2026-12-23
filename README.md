# Python പഠനം

PHP-യുമായി താരതമ്യം ചെയ്ത് Python പഠിക്കുന്നതിന്റെ കുറിപ്പുകളും പ്രോഗ്രാമുകളും.

## പാഠങ്ങൾ

| # | വിഷയം | ഫയൽ | നില |
|---|---|---|---|
| 1 | List, dictionary, for loop | [lessons/01_list_dict_loop.py](lessons/01_list_dict_loop.py) | കഴിഞ്ഞു |
| 2 | if, elif, else | [lessons/02_if_elif_else.py](lessons/02_if_elif_else.py) | കഴിഞ്ഞു |
| 3 | Function, return | [lessons/03_function_return.py](lessons/03_function_return.py) ([PHP](php/03_function_return.php)) | കഴിഞ്ഞു |
| 4 | ചായക്കട ബിൽ | [exercises/04_tea_shop_bill.py](exercises/04_tea_shop_bill.py) ([PHP](php/04_tea_shop_bill.php)) | ചെയ്യാനുണ്ട് |

അടുത്ത ഘട്ടത്തിന്: [pythonteacher/](pythonteacher/) (Python ചുരുക്കി എഴുതുന്ന രീതികൾ: comprehension, zip, lambda, f-string മുതലായവ).

## കുറിപ്പുകൾ

- [Python-ഉം PHP-യും](notes/python_vs_php.md)
- [ശ്രദ്ധിക്കേണ്ട തെറ്റുകൾ](notes/common_mistakes.md)

## ഫോണിനുള്ള Python editor

[editor/index.html](editor/index.html) ഒരു ചെറിയ Python editor ആണ്. ഇന്റർനെറ്റ് വേണം.

**ഫോണിൽ തുറക്കാൻ:** Settings → Pages → Branch: `main` → Save. കുറച്ച് മിനിറ്റ് കഴിഞ്ഞാൽ ഇവിടെ കിട്ടും:
<https://sunilvaliyachalla.github.io/python_study/editor/>

ഏത് Python വേണമെന്ന് മുകളിൽ ഇടത് വശത്ത് തിരഞ്ഞെടുക്കാം:

| | വേഗമുള്ളത് | യഥാർത്ഥം |
|---|---|---|
| എന്താണ് | [Brython](https://brython.info) 3.15.1 | [Pyodide](https://pyodide.org) 314.0.8 (CPython 3.14, WebAssembly) |
| ആദ്യം എടുക്കുന്നത് | ഏകദേശം 1 MB | ഏകദേശം 6 MB, numpy-യും pandas-ഉം വേറെ |
| numpy, pandas | ഇല്ല | ഉണ്ട് |
| pip install | ഇല്ല | ഉണ്ട് |

യഥാർത്ഥ Python-ൽ കോഡിന്റെ മുകളിൽ `pip install cowsay` എന്ന് എഴുതിയാൽ മതി. PyTorch, TensorFlow പോലുള്ളവ browser-ൽ ഓടില്ല.

- ചിഹ്നങ്ങൾക്ക് പ്രത്യേകം ബട്ടണുകൾ
- Auto complete, auto indent (രണ്ടും ഓൺ/ഓഫ് ചെയ്യാം)
- Variable list ആണോ dictionary ആണോ എന്ന് മനസ്സിലാക്കി അതിന് പറ്റിയ വാക്കുകൾ മാത്രം കാണിക്കും
- PHP വാക്ക് അടിച്ചാൽ (`echo`, `strlen`, `explode`) അതേ പണിക്കുള്ള Python രീതി കാണിക്കും
- Run അമർത്തിയാൽ ഫലം; തെറ്റുണ്ടെങ്കിൽ മലയാളത്തിൽ വിശദീകരണം

വാക്കുകളുടെ സൂചിക `index.html`-ന്റെ ഉള്ളിൽ തന്നെയുണ്ട്. അത് പുതുക്കാൻ: `python editor/tools/build_index.py editor/index.html` (numpy, pandas വേണം)

## Run ചെയ്യാൻ

```
python lessons/03_function_return.py
php php/03_function_return.php
```
