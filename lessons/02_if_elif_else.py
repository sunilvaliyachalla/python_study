# പാഠം 2: മാർക്ക് നോക്കി ഗ്രേഡ് കണ്ടുപിടിക്കുക

students = [
    {'name': 'Anu', 'mark': 92},
    {'name': 'Rahul', 'mark': 67},
    {'name': 'Meera', 'mark': 35}
]

for d in students:
    mark = d['mark']
    if mark >= 80:
        print(d['name'], ': A')
    elif mark >= 50:        # 80 മുതൽ ഉള്ളവരെ മുകളിലെ if പിടിച്ചുകഴിഞ്ഞു
        print(d['name'], ': B')
    else:
        print(d['name'], ': Fail')
