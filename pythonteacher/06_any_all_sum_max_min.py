# 06. any / all, sum / max / min (loop-ന് പകരം)

marks = [90, 75]

# any: "ഏതെങ്കിലും ഒന്ന് ശരിയാണോ" എന്ന് loop ഇല്ലാതെ നോക്കാൻ
print(any(m < 40 for m in marks))   # False (ആരും തോറ്റില്ല)

# all: "എല്ലാം ശരിയാണോ" എന്ന് നോക്കാൻ
print(all(m >= 75 for m in marks))  # True

# sum, max, min: കൂട്ടാനും വലുതും ചെറുതും കണ്ടുപിടിക്കാനും loop വേണ്ട
print(sum(marks))   # 165
print(max(marks))   # 90
print(min(marks))   # 75

# നിബന്ധനയോടെ കൂട്ടാം: 80-ന് മുകളിലുള്ളവ മാത്രം
print(sum(m for m in marks if m > 80))  # 90
