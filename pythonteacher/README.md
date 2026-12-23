# pythonteacher

Python കോഡ് ചെറുതാക്കാനുള്ള (shortening) പ്രധാന വഴികൾ, ലളിതമായ മലയാളം വിശദീകരണത്തോടെ.
ഓരോ ഫയലിലും ഉദാഹരണവും, കിട്ടേണ്ട output-ഉം comment ആയി കൊടുത്തിട്ടുണ്ട്.

| ഫയൽ | വിഷയം |
|---|---|
| `01_ternary_if_else.py` | if-else ഒറ്റ വരിയിൽ |
| `02_list_comprehension.py` | List comprehension, if കൊണ്ട് അരിക്കൽ, if-else കൊണ്ട് മാറ്റം |
| `03_dict_set_comprehension.py` | Dict, Set comprehension |
| `04_zip_enumerate.py` | zip (ജോഡി ആക്കൽ), enumerate (എണ്ണം കൂടെ) |
| `05_unpacking_swap.py` | പല വിലകൾ ഒരേസമയം, swap, `*` unpacking |
| `06_any_all_sum_max_min.py` | any, all, sum, max, min |
| `07_lambda_map_filter.py` | lambda, map, filter |
| `08_strings_join_fstring_slicing.py` | join, f-string, `[::-1]` reverse |
| `09_comparison_in_get.py` | Chained comparison, in, dict.get |
| `10_walrus_operator.py` | Walrus operator `:=` |
| `11_all_together.py` | എല്ലാം ചേർത്ത് ഒരു ഉദാഹരണം |

## ഓടിക്കാൻ

```bash
python3 01_ternary_if_else.py
```

എല്ലാ ഫയലും ഒന്നിച്ച്:

```bash
for f in pythonteacher/*.py; do echo "== $f"; python3 "$f"; done
```

Python 3.8 അല്ലെങ്കിൽ അതിനു മുകളിൽ വേണം (walrus `:=` കാരണം).
