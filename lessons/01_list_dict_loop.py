# പാഠം 1: list-ന്റെ ഉള്ളിൽ dictionary, പിന്നെ for loop

students = [
    {'name': 'Anu', 'mark': 92},
    {'name': 'Rahul', 'mark': 67},
    {'name': 'Meera', 'mark': 35}
]

# നേരെ എടുക്കുന്ന രീതി
for d in students:
    print(d['name'], d['mark'])

# key-യും value-യും ഒരുമിച്ച് എടുക്കാൻ .items() വേണം
for d in students:
    for key, data in d.items():
        if key == 'mark':
            print(data)
