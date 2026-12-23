"""Editor-ന്റെ auto complete സൂചിക ഉണ്ടാക്കുന്ന പ്രോഗ്രാം.

യഥാർത്ഥ Python-ൽ നിന്ന് function-കളുടെ പേരും വിവരവും എടുക്കും,
Brython-ൽ ഉള്ളവ മാത്രം വെച്ച് index.html-ന്റെ ഉള്ളിൽ എഴുതും.
numpy, pandas എന്നിവ install ചെയ്തിരിക്കണം (pip install numpy pandas).

    python build_index.py ../index.html
"""
import collections, datetime, decimal, fractions, importlib, inspect, io, json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
BRY = json.loads((HERE / 'brython_names.json').read_text())

# ---- signatures Python does not report itself ----
SIG = {
    'print': "*values, sep=' ', end='\\n'", 'range': 'start, stop, step', 'input': "prompt=''", 'int': 'x, base=10', 'float': 'x', 'str': 'object',
    'list': 'iterable', 'dict': '**items', 'set': 'iterable', 'tuple': 'iterable', 'frozenset': 'iterable', 'bool': 'x', 'max': '*values, key=None, default=None',
    'min': '*values, key=None, default=None', 'zip': '*iterables', 'map': 'function, iterable', 'filter': 'function, iterable', 'enumerate': 'iterable, start=0',
    'type': 'object', 'iter': 'object', 'next': 'iterator, default', 'reversed': 'sequence', 'slice': 'start, stop, step', 'getattr': 'object, name, default',
    'dir': 'object', 'vars': 'object', 'super': '', 'open': "file, mode='r', encoding=None", 'bytes': 'x', 'complex': 'real, imag', 'property': 'fget', 'object': '',
    'classmethod': 'function', 'staticmethod': 'function', 'exit': '', 'quit': '', 'help': 'object', 'sorted': 'iterable, key=None, reverse=False',
    'round': 'number, ndigits=None', 'sum': 'iterable, start=0', 'isinstance': 'object, type', 'issubclass': 'cls, type',
    'str.count': 'sub', 'str.find': 'sub', 'str.index': 'sub', 'str.rfind': 'sub', 'str.rindex': 'sub', 'str.startswith': 'prefix', 'str.endswith': 'suffix',
    'str.format': '*values', 'str.maketrans': 'x, y', 'str.replace': 'old, new, count=-1', 'str.join': 'iterable', 'dict.get': 'key, default=None', 'dict.pop': 'key, default=None',
    'dict.update': 'other', 'dict.setdefault': 'key, default=None', 'dict.fromkeys': 'keys, value=None', 'list.index': 'value', 'list.sort': 'key=None, reverse=False',
    'math.log': 'x, base', 'math.hypot': '*coordinates', 'random.randrange': 'start, stop, step=1',
    'datetime.datetime': 'year, month, day, hour=0, minute=0, second=0', 'datetime.date': 'year, month, day', 'datetime.time': 'hour=0, minute=0, second=0',
    'datetime.timedelta': 'days=0, seconds=0, minutes=0, hours=0, weeks=0', 'collections.Counter': 'iterable', 'collections.deque': 'iterable, maxlen=None',
    'collections.defaultdict': 'default_factory', 'collections.OrderedDict': '', 'collections.namedtuple': 'typename, field_names', 'itertools.product': '*iterables, repeat=1',
    'itertools.chain': '*iterables', 'itertools.zip_longest': '*iterables, fillvalue=None', 'itertools.count': 'start=0, step=1', 'itertools.repeat': 'object, times',
}
# ---- what a call gives back: s str, i int, f float, b bool, L list of str, S same type, e element, v value, n nothing, @X an X ----
RET = {}
def ret(prefix, code, names):
    for n in names.split():
        RET[prefix + n] = code
ret('str.', 's', 'capitalize casefold center expandtabs format format_map join ljust lower lstrip removeprefix removesuffix replace rjust rstrip strip swapcase title translate upper zfill')
ret('str.', 'L', 'split rsplit splitlines'); ret('str.', 'i', 'count find index rfind rindex')
ret('str.', 'b', 'startswith endswith isalnum isalpha isascii isdecimal isdigit isidentifier islower isnumeric isprintable isspace istitle isupper'); ret('str.', '@bytes', 'encode')
ret('bytes.', 's', 'decode hex')
ret('list.', 'S', 'copy'); ret('list.', 'e', 'pop'); ret('list.', 'i', 'count index'); ret('list.', 'n', 'append clear extend insert remove reverse sort')
ret('tuple.', 'i', 'count index')
ret('dict.', 'I', 'items'); ret('dict.', 'K', 'keys'); ret('dict.', 'V', 'values'); ret('dict.', 'v', 'get pop setdefault'); ret('dict.', 'S', 'copy'); ret('dict.', 'n', 'clear update')
for c in ('set.', 'frozenset.'):
    ret(c, 'S', 'copy difference intersection symmetric_difference union'); ret(c, 'b', 'isdisjoint issubset issuperset')
ret('set.', 'e', 'pop'); ret('set.', 'n', 'add clear discard remove update difference_update intersection_update symmetric_difference_update')
ret('int.', 'i', 'bit_length bit_count'); ret('float.', 'b', 'is_integer')
ret('math.', 'i', 'ceil floor trunc factorial gcd lcm comb perm isqrt'); ret('math.', 'b', 'isclose isfinite isinf isnan')
ret('math.', 'f', 'acos acosh asin asinh atan atan2 atanh cbrt copysign cos cosh degrees dist erf erfc exp exp2 expm1 fabs fmod fsum gamma hypot ldexp lgamma log log10 log1p log2 pow radians remainder sin sinh sqrt tan tanh e inf nan pi tau')
ret('random.', 'f', 'random uniform gauss triangular betavariate'); ret('random.', 'i', 'randint randrange'); ret('random.', 'E0', 'choice'); ret('random.', 'L0', 'sample choices'); ret('random.', 'n', 'shuffle seed')
ret('json.', 's', 'dumps'); ret('re.', 'L', 'findall split'); ret('re.', 's', 'sub escape'); ret('re.', '@Match', 'match search fullmatch'); ret('re.', '@Pattern', 'compile')
ret('Pattern.', 'L', 'findall split'); ret('Pattern.', 's', 'sub'); ret('Pattern.', '@Match', 'match search fullmatch'); ret('Match.', 's', 'group'); ret('Match.', 'i', 'start end')
ret('time.', 'f', 'time perf_counter monotonic process_time'); ret('time.', 's', 'strftime ctime asctime')
ret('string.', 's', 'ascii_letters ascii_lowercase ascii_uppercase digits hexdigits octdigits printable punctuation whitespace capwords')
ret('statistics.', 'f', 'mean fmean median stdev pstdev variance pvariance geometric_mean harmonic_mean'); ret('statistics.', 'E0', 'mode'); ret('copy.', 'A0', 'copy deepcopy')
ret('datetime.', '@datetime', 'datetime'); ret('datetime.', '@date', 'date'); ret('datetime.', '@time', 'time'); ret('datetime.', '@timedelta', 'timedelta')
for c in ('datetime.', 'date.'):
    ret(c, 's', 'strftime isoformat ctime'); ret(c, 'i', 'year month day weekday isoweekday toordinal'); ret(c, 'S', 'replace')
ret('datetime.', 'i', 'hour minute second microsecond'); RET['datetime.#'] = 'x'
ret('timedelta.', 'i', 'days seconds microseconds'); ret('timedelta.', 'f', 'total_seconds'); ret('time.', 'i', 'hour minute second')
for n in 'Counter deque defaultdict OrderedDict'.split():
    RET['collections.' + n] = '@' + n
for c in ('Counter.', 'defaultdict.', 'OrderedDict.'):
    ret(c, 'I', 'items'); ret(c, 'K', 'keys'); ret(c, 'V', 'values'); ret(c, 'v', 'get pop')
RET['Counter.most_common'] = 'M'; ret('deque.', 'e', 'pop popleft')
RET['decimal.Decimal'] = '@Decimal'; RET['fractions.Fraction'] = '@Fraction'
ret('file.', 's', 'read readline'); ret('file.', 'L', 'readlines'); ret('html.', 's', 'escape unescape'); ret('textwrap.', 's', 'fill dedent indent shorten'); ret('textwrap.', 'L', 'wrap')
ret('', 's', 'input str chr repr ascii bin hex oct format'); ret('', 'i', 'int len ord hash id'); ret('', 'f', 'float'); ret('', 'b', 'bool isinstance issubclass callable any all hasattr')
ret('', 'A0', 'abs reversed'); ret('', 'E0', 'max min sum next'); ret('', 'L0', 'sorted list'); ret('', '@file', 'open'); ret('', 'n', 'print')

# numpy and pandas: only in the real Python (Pyodide)
ret('numpy.', '@ndarray', 'array arange zeros ones full eye linspace concatenate vstack hstack stack sort argsort unique where dot matmul transpose sqrt exp log sin cos abs round floor ceil cumsum power clip reshape isnan ndarray')
ret('numpy.', 'f', 'sum mean median std var min max percentile pi inf nan'); ret('numpy.', 'i', 'argmin argmax count_nonzero')
RET['numpy.random'] = '#numpy.random'; RET['numpy.linalg'] = '#numpy.linalg'
ret('numpy.random.', '@ndarray', 'rand randn randint choice normal uniform permutation'); ret('numpy.linalg.', '@ndarray', 'inv solve'); ret('numpy.linalg.', 'f', 'det norm')
ret('ndarray.', 'S', 'T reshape flatten ravel astype copy transpose dot cumsum round clip argsort'); ret('ndarray.', 'f', 'sum mean std var min max'); ret('ndarray.', 'i', 'argmin argmax ndim size'); ret('ndarray.', 'l', 'tolist'); ret('ndarray.', 'n', 'sort fill')
ret('pandas.', '@DataFrame', 'DataFrame read_csv read_json concat merge pivot_table get_dummies'); ret('pandas.', '@Series', 'Series to_datetime to_numeric')
ret('DataFrame.', 'S', 'head tail sort_values fillna dropna drop drop_duplicates rename merge join reset_index set_index astype query sample nlargest nsmallest copy assign T describe isna pivot_table agg apply'); ret('DataFrame.', '@Series', 'sum mean min max count nunique')
ret('DataFrame.', 's', 'to_string to_csv to_json'); ret('DataFrame.', '@GroupBy', 'groupby'); ret('DataFrame.', '#S', 'loc iloc'); ret('DataFrame.', 'n', 'info')
ret('Series.', 'S', 'head tail sort_values fillna dropna apply map astype isna round cumsum replace copy isin between describe'); ret('Series.', '@Series', 'value_counts'); ret('Series.', 'f', 'sum mean median min max std'); ret('Series.', 'i', 'count nunique')
ret('Series.', 'l', 'tolist'); ret('Series.', '@ndarray', 'unique values'); ret('Series.', '@SeriesStr', 'str'); ret('SeriesStr.', '@Series', 'upper lower title strip replace contains startswith endswith split len')
ret('GroupBy.', '@DataFrame', 'sum mean min max count size agg first last apply')

# ---- meaning in simple Malayalam, and the PHP name for the same job ----
DOC = {
    'print': ('സ്ക്രീനിൽ കാണിക്കും', 'echo'), 'input': ('ആളോട് ചോദിച്ച് ഉത്തരം വാങ്ങും. കിട്ടുന്നത് എപ്പോഴും വാക്ക് (str)', 'readline'), 'len': ('എത്ര എണ്ണം ഉണ്ടെന്ന് പറയും', 'count, strlen'),
    'range': ('തുടക്കം മുതൽ അവസാനത്തിന് തൊട്ടുമുമ്പ് വരെ എണ്ണും', 'for'), 'int': ('പൂർണ്ണസംഖ്യ ആക്കും', 'intval'), 'float': ('ദശാംശ സംഖ്യ ആക്കും', 'floatval'), 'str': ('വാക്ക് ആക്കും', 'strval'),
    'list': ('List ആക്കും', 'array'), 'dict': ('Dictionary ഉണ്ടാക്കും', 'array'), 'set': ('ആവർത്തനം ഇല്ലാത്ത കൂട്ടം ആക്കും', 'array_unique'), 'tuple': ('മാറ്റാൻ പറ്റാത്ത list ആക്കും', ''),
    'sum': ('എല്ലാം കൂട്ടും', 'array_sum'), 'min': ('ഏറ്റവും ചെറുത്', 'min'), 'max': ('ഏറ്റവും വലുത്', 'max'), 'abs': ('മൈനസ് കളയും', 'abs'), 'round': ('അടുത്തുള്ള സംഖ്യയിലേക്ക് മാറ്റും', 'round'),
    'sorted': ('ക്രമത്തിലാക്കിയ പുതിയ list തരും', 'sort'), 'reversed': ('തിരിച്ചുള്ള ക്രമത്തിൽ തരും', 'array_reverse'), 'enumerate': ('എണ്ണവും സാധനവും ഒരുമിച്ച് തരും', 'foreach $i => $x'),
    'zip': ('രണ്ട് list-ൽ നിന്ന് ഓരോന്ന് ജോഡിയാക്കും', 'array_combine'), 'map': ('ഓരോന്നിലും function ഓടിക്കും', 'array_map'), 'filter': ('വേണ്ടത് മാത്രം എടുക്കും', 'array_filter'),
    'type': ('ഏത് തരമാണെന്ന് പറയും', 'gettype'), 'isinstance': ('ഈ തരമാണോ എന്ന് നോക്കും', 'instanceof'), 'any': ('ഒന്നെങ്കിലും ശരിയാണോ', ''), 'all': ('എല്ലാം ശരിയാണോ', ''), 'bool': ('ശരിയോ തെറ്റോ ആക്കും', 'boolval'),
    'open': ('ഫയൽ തുറക്കും', 'fopen'), 'chr': ('നമ്പറിനുള്ള അക്ഷരം', 'chr'), 'ord': ('അക്ഷരത്തിന്റെ നമ്പർ', 'ord'), 'super': ('മുകളിലെ class-നെ വിളിക്കും', 'parent::'), 'exit': ('പ്രോഗ്രാം നിർത്തും', 'exit'),
    'str.upper': ('എല്ലാം വലിയ അക്ഷരം', 'strtoupper'), 'str.lower': ('എല്ലാം ചെറിയ അക്ഷരം', 'strtolower'), 'str.title': ('ഓരോ വാക്കിന്റെയും ആദ്യം വലുത്', 'ucwords'), 'str.capitalize': ('ആദ്യത്തെ അക്ഷരം മാത്രം വലുത്', 'ucfirst'),
    'str.strip': ('രണ്ടറ്റത്തെയും space കളയും', 'trim'), 'str.lstrip': ('ഇടത്തെ space കളയും', 'ltrim'), 'str.rstrip': ('വലത്തെ space കളയും', 'rtrim'), 'str.split': ('മുറിച്ച് list ആക്കും', 'explode'),
    'str.join': ('List-ലെ വാക്കുകൾ ചേർത്ത് ഒന്നാക്കും', 'implode'), 'str.replace': ('ഒന്നിന് പകരം മറ്റൊന്ന് വെക്കും', 'str_replace'), 'str.find': ('എവിടെയാണെന്ന് പറയും. ഇല്ലെങ്കിൽ -1', 'strpos'), 'str.index': ('എവിടെയാണെന്ന് പറയും. ഇല്ലെങ്കിൽ error', 'strpos'),
    'str.count': ('എത്ര തവണ ഉണ്ടെന്ന് പറയും', 'substr_count'), 'str.startswith': ('ഇതുകൊണ്ടാണോ തുടങ്ങുന്നത്', 'str_starts_with'), 'str.endswith': ('ഇതുകൊണ്ടാണോ തീരുന്നത്', 'str_ends_with'), 'str.isdigit': ('അക്കങ്ങൾ മാത്രമാണോ', 'ctype_digit'),
    'str.isalpha': ('അക്ഷരങ്ങൾ മാത്രമാണോ', 'ctype_alpha'), 'str.zfill': ('മുമ്പിൽ 0 ചേർത്ത് നീളം ഒപ്പിക്കും', 'str_pad'), 'str.center': ('നടുക്ക് വെക്കും', 'str_pad'), 'str.ljust': ('ഇടത്തോട്ട് ചേർത്ത് വെക്കും', 'str_pad'), 'str.rjust': ('വലത്തോട്ട് ചേർത്ത് വെക്കും', 'str_pad'), 'str.format': ('{ } ഉള്ള സ്ഥലത്ത് വിലകൾ വെക്കും', 'sprintf'),
    'list.append': ('അവസാനം ഒന്ന് ചേർക്കും', 'array_push'), 'list.pop': ('ഒന്ന് എടുത്ത് മാറ്റും (പറഞ്ഞില്ലെങ്കിൽ അവസാനത്തേത്)', 'array_pop'), 'list.insert': ('പറഞ്ഞ സ്ഥലത്ത് ചേർക്കും', 'array_splice'), 'list.remove': ('ഈ വില ആദ്യം കാണുന്നത് കളയും', 'unset'),
    'list.extend': ('മറ്റൊരു list മുഴുവൻ ചേർക്കും', 'array_merge'), 'list.sort': ('ഇതേ list-നെ ക്രമത്തിലാക്കും', 'sort'), 'list.reverse': ('ഇതേ list-നെ തിരിച്ചിടും', 'array_reverse'), 'list.index': ('എത്രാമത്തേതാണെന്ന് പറയും', 'array_search'), 'list.count': ('എത്ര തവണ ഉണ്ടെന്ന് പറയും', 'array_count_values'),
    'list.copy': ('ഒരു പകർപ്പ് തരും', '$b = $a'), 'list.clear': ('എല്ലാം കളയും', '$a = []'),
    'dict.items': ('പേരും വിലയും ഒരുമിച്ച് തരും', '$k => $v'), 'dict.keys': ('പേരുകൾ മാത്രം', 'array_keys'), 'dict.values': ('വിലകൾ മാത്രം', 'array_values'), 'dict.get': ('വില എടുക്കും. ഇല്ലെങ്കിൽ error വരില്ല', '$a[k] ?? x'), 'dict.pop': ('എടുത്ത് മാറ്റും', 'unset'),
    'dict.update': ('മറ്റൊരു dictionary ചേർക്കും', 'array_merge'), 'dict.setdefault': ('ഇല്ലെങ്കിൽ മാത്രം വില വെക്കും', '??='), 'dict.copy': ('ഒരു പകർപ്പ് തരും', '$b = $a'), 'dict.clear': ('എല്ലാം കളയും', '$a = []'),
    'set.add': ('ഒന്ന് ചേർക്കും', ''), 'set.remove': ('ഒന്ന് കളയും', 'unset'), 'set.union': ('രണ്ടിലെയും എല്ലാം', 'array_merge'), 'set.intersection': ('രണ്ടിലും ഉള്ളത് മാത്രം', 'array_intersect'), 'set.difference': ('ഇതിൽ മാത്രം ഉള്ളത്', 'array_diff'),
    'math.sqrt': ('വർഗ്ഗമൂലം', 'sqrt'), 'math.ceil': ('മുകളിലെ പൂർണ്ണസംഖ്യ', 'ceil'), 'math.floor': ('താഴത്തെ പൂർണ്ണസംഖ്യ', 'floor'), 'math.pi': ('പൈ', 'M_PI'), 'math.pow': ('എത്ര തവണ ഗുണിക്കണം', 'pow'),
    'random.randint': ('രണ്ട് നമ്പറിന് ഇടയിൽ ഒരെണ്ണം (രണ്ടും ഉൾപ്പെടും)', 'rand'), 'random.choice': ('ഒരെണ്ണം നറുക്കെടുക്കും', 'array_rand'), 'random.shuffle': ('കലക്കിമറിക്കും', 'shuffle'), 'random.random': ('0-നും 1-നും ഇടയിൽ ഒരു സംഖ്യ', 'lcg_value'), 'random.sample': ('ആവർത്തിക്കാതെ കുറച്ചെണ്ണം എടുക്കും', 'array_rand'),
    'json.dumps': ('Python വിവരം JSON വാക്കാക്കും', 'json_encode'), 'json.loads': ('JSON വാക്ക് Python വിവരമാക്കും', 'json_decode'), 'datetime.now': ('ഇപ്പോഴത്തെ സമയം', 'date'), 'datetime.strftime': ('ഇഷ്ടമുള്ള രൂപത്തിൽ തീയതി', 'date'), 'date.today': ('ഇന്നത്തെ തീയതി', 'date'), 'date.strftime': ('ഇഷ്ടമുള്ള രൂപത്തിൽ തീയതി', 'date'),
    're.findall': ('ഒക്കുന്നതെല്ലാം list ആയി തരും', 'preg_match_all'), 're.search': ('എവിടെയെങ്കിലും ഉണ്ടോ എന്ന് നോക്കും', 'preg_match'), 're.match': ('തുടക്കത്തിൽ ഉണ്ടോ എന്ന് നോക്കും', 'preg_match'), 're.sub': ('ഒക്കുന്നത് മാറ്റി എഴുതും', 'preg_replace'), 're.split': ('ഒക്കുന്ന സ്ഥലത്ത് മുറിക്കും', 'preg_split'),
    'numpy.array': ('List-നെ array ആക്കും. മൊത്തം കണക്ക് ഒറ്റയടിക്ക് ചെയ്യാം', ''), 'numpy.arange': ('ക്രമമായ സംഖ്യകളുടെ array', 'range'), 'numpy.zeros': ('എല്ലാം 0 ഉള്ള array', 'array_fill'), 'numpy.ones': ('എല്ലാം 1 ഉള്ള array', 'array_fill'),
    'numpy.linspace': ('രണ്ട് സംഖ്യക്കിടയിൽ തുല്യ അകലത്തിൽ', ''), 'numpy.where': ('ശരിയാണെങ്കിൽ ഒന്ന്, അല്ലെങ്കിൽ മറ്റൊന്ന്', '? :'), 'numpy.sum': ('എല്ലാം കൂട്ടും', 'array_sum'), 'numpy.mean': ('ശരാശരി', ''), 'numpy.max': ('ഏറ്റവും വലുത്', 'max'), 'numpy.min': ('ഏറ്റവും ചെറുത്', 'min'), 'numpy.sort': ('ക്രമത്തിലാക്കും', 'sort'), 'numpy.unique': ('ആവർത്തനം ഇല്ലാതെ', 'array_unique'),
    'ndarray.shape': ('എത്ര വരി, എത്ര നിര', ''), 'ndarray.reshape': ('വരിയും നിരയും മാറ്റി അടുക്കും', 'array_chunk'), 'ndarray.sum': ('എല്ലാം കൂട്ടും', 'array_sum'), 'ndarray.mean': ('ശരാശരി', ''), 'ndarray.max': ('ഏറ്റവും വലുത്', 'max'), 'ndarray.min': ('ഏറ്റവും ചെറുത്', 'min'), 'ndarray.argmax': ('ഏറ്റവും വലുത് എത്രാമത്തേതാണ്', ''), 'ndarray.tolist': ('സാധാരണ list ആക്കും', ''),
    'pandas.DataFrame': ('Excel പോലുള്ള പട്ടിക ഉണ്ടാക്കും', ''), 'pandas.read_csv': ('CSV ഫയൽ പട്ടികയാക്കും', 'fgetcsv'), 'pandas.concat': ('പട്ടികകൾ ഒന്നിന് താഴെ ഒന്നായി ചേർക്കും', 'array_merge'), 'pandas.merge': ('രണ്ട് പട്ടിക ഒരു നിര നോക്കി ചേർക്കും', 'SQL JOIN'),
    'DataFrame.head': ('ആദ്യത്തെ കുറച്ച് വരികൾ', 'array_slice'), 'DataFrame.tail': ('അവസാനത്തെ കുറച്ച് വരികൾ', 'array_slice'), 'DataFrame.info': ('പട്ടികയുടെ ചുരുക്കം', ''), 'DataFrame.describe': ('ശരാശരി, ചെറുത്, വലുത് എല്ലാം ഒരുമിച്ച്', ''), 'DataFrame.shape': ('എത്ര വരി, എത്ര നിര', ''), 'DataFrame.columns': ('നിരകളുടെ പേരുകൾ', 'array_keys'),
    'DataFrame.sort_values': ('ഒരു നിര നോക്കി ക്രമത്തിലാക്കും', 'SQL ORDER BY'), 'DataFrame.groupby': ('ഒരുപോലുള്ളവ കൂട്ടമാക്കും', 'SQL GROUP BY'), 'DataFrame.fillna': ('ഒഴിഞ്ഞ സ്ഥലം നിറയ്ക്കും', '??'), 'DataFrame.dropna': ('ഒഴിവുള്ള വരികൾ കളയും', 'array_filter'), 'DataFrame.drop': ('വരിയോ നിരയോ കളയും', 'unset'), 'DataFrame.loc': ('പേര് പറഞ്ഞ് എടുക്കും', ''), 'DataFrame.iloc': ('നമ്പർ പറഞ്ഞ് എടുക്കും', ''),
    'Series.sum': ('എല്ലാം കൂട്ടും', 'array_sum'), 'Series.mean': ('ശരാശരി', ''), 'Series.max': ('ഏറ്റവും വലുത്', 'max'), 'Series.min': ('ഏറ്റവും ചെറുത്', 'min'), 'Series.value_counts': ('ഓരോന്നും എത്ര തവണ', 'array_count_values'), 'Series.unique': ('ആവർത്തനം ഇല്ലാതെ', 'array_unique'), 'Series.apply': ('ഓരോന്നിലും function ഓടിക്കും', 'array_map'), 'Series.tolist': ('സാധാരണ list ആക്കും', ''),
    'time.time': ('ഇപ്പോഴത്തെ സമയം സെക്കൻഡിൽ', 'microtime'), 'Counter.most_common': ('കൂടുതൽ തവണ വന്നവ ആദ്യം', 'arsort'), 'collections.Counter': ('ഓരോന്നും എത്ര തവണ എന്ന് എണ്ണും', 'array_count_values'), 'copy.deepcopy': ('മുഴുവൻ പുതിയ പകർപ്പ്', ''), 'statistics.mean': ('ശരാശരി', ''),
}
# ---- typing the PHP word offers the Python way (| is where the caret goes) ----
PHP = {
    'echo': 'print(|)', 'print_r': 'print(|)', 'var_dump': 'print(type(|))', 'printf': "print(f'|')", 'strlen': 'len(|)', 'count': 'len(|)', 'sizeof': 'len(|)', 'strtoupper': '|.upper()', 'strtolower': '|.lower()',
    'ucfirst': '|.capitalize()', 'ucwords': '|.title()', 'trim': '|.strip()', 'ltrim': '|.lstrip()', 'rtrim': '|.rstrip()', 'explode': "|.split(',')", 'implode': "','.join(|)", 'str_replace': "|.replace('', '')",
    'substr': '|[0:5]', 'strpos': "|.find('')", 'strrev': '|[::-1]', 'str_repeat': '| * 3', 'str_contains': "'' in |", 'sprintf': "f'{|}'", 'number_format': "f'{|:,.2f}'", 'intval': 'int(|)', 'floatval': 'float(|)', 'strval': 'str(|)', 'gettype': 'type(|)',
    'is_array': 'isinstance(|, list)', 'is_string': 'isinstance(|, str)', 'is_numeric': '|.isdigit()', 'is_null': '| is None', 'isset': '| is not None', 'empty': 'not |', 'array_push': '|.append()', 'array_pop': '|.pop()', 'array_shift': '|.pop(0)',
    'array_unshift': '|.insert(0, )', 'array_merge': '| + ', 'array_keys': '|.keys()', 'array_values': '|.values()', 'array_key_exists': "'' in |", 'in_array': "'' in |", 'array_sum': 'sum(|)', 'array_map': '[x for x in |]', 'array_filter': '[x for x in | if x]',
    'array_reverse': '|[::-1]', 'array_slice': '|[0:3]', 'array_unique': 'set(|)', 'array_search': '|.index()', 'usort': '|.sort(key=lambda x: x)', 'rsort': '|.sort(reverse=True)', 'array_column': "[x[''] for x in |]", 'array_combine': 'dict(zip(|, ))',
    'floor': 'math.floor(|)', 'ceil': 'math.ceil(|)', 'sqrt': 'math.sqrt(|)', 'rand': 'random.randint(1, |)', 'mt_rand': 'random.randint(1, |)', 'shuffle': 'random.shuffle(|)', 'json_encode': 'json.dumps(|)', 'json_decode': 'json.loads(|)', 'readline': 'input(|)',
    'foreach': 'for | in :', 'function': 'def |():', 'elseif': 'elif |:', 'switch': 'match |:', 'null': 'None', 'NULL': 'None', 'array': '[|]', 'this': 'self', 'require': 'import ', 'include': 'import ', 'die': 'exit()', 'catch': 'except |:', 'throw': 'raise |', 'extends': 'class |():',
}
MODS = '''math random datetime json re collections itertools functools string statistics time copy operator textwrap decimal
fractions calendar enum dataclasses typing heapq bisect uuid hashlib base64 csv io pprint secrets html keyword contextlib sys os'''.split()
SKIP = {'sys': None, 'os': None, 'typing': 'Any Callable Dict List Optional Set Tuple Union Iterable TypedDict NamedTuple Literal'.split(), 'operator': 'itemgetter attrgetter add sub mul truediv mod'.split()}
KEEP_SYS = {'sys': 'version version_info maxsize argv path exit'.split(), 'os': 'getcwd listdir path sep'.split()}


def sig(key, obj):
    if key in SIG:
        return SIG[key]
    try:
        s = inspect.signature(obj)
    except (ValueError, TypeError):
        return ''
    out = []
    for p in s.parameters.values():
        if p.name in ('self', 'cls', 'type') or p.name.startswith('_'):
            continue
        t = {p.VAR_POSITIONAL: '*', p.VAR_KEYWORD: '**'}.get(p.kind, '') + p.name
        if p.default is not p.empty:
            d = repr(p.default)
            t += '=' + (d if len(d) < 14 and '<' not in d else '…')
        out.append(t)
    return ', '.join(out[:7])


def entry(prefix, name, obj):
    key = prefix + name
    r = RET.get(key, '')
    return name + (f'({sig(key, obj)})' if callable(obj) else '') + (f'>{r}' if r else '')


def members(label, obj, allowed):
    names = [n for n in dir(obj) if not n.startswith('_') and n in allowed]
    return [entry(label + '.', n, getattr(obj, n)) for n in names]


types = {c.__name__: members(c.__name__, c, BRY['types'][c.__name__]) for c in (str, list, dict, set, tuple, int, float, bytes, frozenset)}
D = datetime
for label, obj in {'datetime': D.datetime.now(), 'date': D.date.today(), 'time': D.time(1), 'timedelta': D.timedelta(1), 'Counter': collections.Counter('a'), 'deque': collections.deque(),
                   'defaultdict': collections.defaultdict(int), 'OrderedDict': collections.OrderedDict(), 'Decimal': decimal.Decimal(1), 'Fraction': fractions.Fraction(1, 2),
                   'Match': re.search('a', 'a'), 'Pattern': re.compile('a'), 'file': io.StringIO()}.items():
    types[label] = members(label, obj, BRY['classes'][label])
# class-level constructors give back the class itself
for label, names in {'datetime': 'now today strptime fromisoformat combine', 'date': 'today fromisoformat'}.items():
    types[label] = [re.sub(r'>.*', '', e) + '>@' + label if e.split('(')[0] in names.split() else e for e in types[label]]

mods = {}
for m in MODS:
    mod = importlib.import_module(m)
    names = KEEP_SYS.get(m) or SKIP.get(m) or getattr(mod, '__all__', None) or [n for n in dir(mod) if not n.startswith('_') and not inspect.ismodule(getattr(mod, n))]
    mods[m] = [entry(m + '.', n, getattr(mod, n)) for n in names if n in BRY['mods'][m] and hasattr(mod, n) and not n.startswith('_')]

# numpy and pandas: a chosen list of the names used most
import numpy, pandas
NP = '''array arange zeros ones linspace where sum mean max min sort unique median std var argmin argmax full eye concatenate vstack hstack stack argsort dot matmul transpose reshape
sqrt exp log sin cos abs round floor ceil cumsum power clip any all count_nonzero percentile isnan pi inf nan random linalg ndarray int64 float64'''
ND = 'shape reshape sum mean max min argmax tolist ndim size dtype T flatten ravel std var argmin sort argsort astype copy transpose dot cumsum round any all fill clip'
PD = 'DataFrame Series read_csv concat merge read_json to_datetime to_numeric date_range isna notna cut get_dummies pivot_table Timestamp'
DF = '''head tail info describe shape columns sort_values groupby fillna dropna drop loc iloc index dtypes sum mean min max count nunique value_counts isna drop_duplicates rename merge join
reset_index set_index apply astype to_csv to_dict to_string to_json query sample iterrows itertuples nlargest nsmallest pivot_table T values copy assign agg'''
SE = '''sum mean max min value_counts unique apply tolist head tail median std count nunique sort_values isna fillna dropna map astype str dt index values round describe between isin idxmax idxmin
cumsum replace copy shape'''
frame = pandas.DataFrame({'a': [1]}); series = pandas.Series(['a'])


def chosen(label, obj, names):
    out = []
    for n in names.split():
        attr = None if n == 'dt' else getattr(obj, n)
        e = entry(label + '.', n, attr)
        out.append(re.sub(r'\(.*\)', '', e) if n in ('loc', 'iloc', 'str', 'random', 'linalg') else e)
    return out


extra = ['numpy', 'numpy.random', 'numpy.linalg', 'pandas']
mods['numpy'] = chosen('numpy', numpy, NP); mods['pandas'] = chosen('pandas', pandas, PD)
mods['numpy.random'] = chosen('numpy.random', numpy.random, 'randint rand randn choice normal uniform shuffle permutation seed default_rng')
mods['numpy.linalg'] = chosen('numpy.linalg', numpy.linalg, 'inv det solve norm eig')
types['ndarray'] = chosen('ndarray', numpy.array([1]), ND); types['DataFrame'] = chosen('DataFrame', frame, DF); types['Series'] = chosen('Series', series, SE)
types['GroupBy'] = chosen('GroupBy', frame.groupby('a'), 'sum mean min max count size agg first last apply'); types['SeriesStr'] = chosen('SeriesStr', series.str, 'upper lower title strip replace contains startswith endswith split len')

import builtins
fns, excs = [], []
for n in dir(builtins):
    if n.startswith('_') or n not in BRY['types']['builtins'] or n in ('True', 'False', 'None', 'Ellipsis', 'NotImplemented', 'copyright', 'credits', 'license', 'aiter', 'anext', 'breakpoint', 'compile', 'memoryview'):
        continue
    o = getattr(builtins, n)
    (excs.append(n) if isinstance(o, type) and issubclass(o, BaseException) else fns.append(entry('', n, o)))

index = {'b': fns, 'x': [e for e in excs if not e.endswith('Warning')], 't': types, 'm': mods, 'd': DOC, 'php': PHP, 'extra': extra}
text = json.dumps(index, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
page = pathlib.Path(sys.argv[1])
html = page.read_text(encoding='utf8')
new, n = re.subn(r'(<script type="application/json" id="idx">).*?(</script>)', lambda k: k[1] + text + k[2], html, flags=re.S)
assert n == 1, 'index.html-ൽ സൂചികയുടെ സ്ഥലം കണ്ടില്ല'
page.write_text(new, encoding='utf8')
print(len(fns), 'functions,', sum(map(len, types.values())), 'methods,', len(mods), 'modules with', sum(map(len, mods.values())), 'names,', len(PHP), 'PHP words,', len(text.encode()) // 1024, 'KB')
