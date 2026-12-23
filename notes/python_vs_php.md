# Python-ഉം PHP-യും തമ്മിലുള്ള വ്യത്യാസം

PHP-യിൽ ഏതൊക്കെ വരികൾ ഉള്ളിലാണെന്ന് തീരുമാനിക്കുന്നത് `{ }` ആണ്. Python-ൽ അത് ചെയ്യുന്നത് `:`-ഉം 4 space-ഉം ആണ്.

| കാര്യം | PHP | Python |
|---|---|---|
| Variable | `$mark = 92;` | `mark = 92` |
| Key, value | `'mark' => 92` | `'mark': 92` |
| Loop | `foreach ($a as $d) {` | `for d in a:` |
| Key കൂടെ | `foreach ($d as $k => $v) {` | `for k, v in d.items():` |
| Function | `function f($x) {` | `def f(x):` |
| അല്ലെങ്കിൽ | `elseif` | `elif` |
| കാണിക്കാൻ | `echo $mark;` | `print(mark)` |
| വാക്കുകൾ ചേർത്ത് കാണിക്കാൻ | `echo $name . " : A\n";` | `print(name, ': A')` |
| 1 കൂട്ടാൻ | `$passed++;` | `passed += 1` |
