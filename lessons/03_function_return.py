# പാഠം 3: function, എണ്ണൽ, return

a = [
    {'name': 'Anu', 'mark': 92},
    {'name': 'Rahul', 'mark': 67},
    {'name': 'Meera', 'mark': 35}
]


def show_grades(students):
    passed = 0
    for d in students:
        mark = d['mark']
        if mark >= 80:
            print(d['name'], ': A')
            passed += 1
        elif mark >= 50:
            print(d['name'], ': B')
            passed += 1
        else:
            print(d['name'], ': Fail')
    return passed           # for-ന്റെ അതേ അകലം. അകത്തായാൽ ആദ്യത്തെ കുട്ടിയിൽ നിൽക്കും


result = show_grades(a)
print('Passed:', result)
