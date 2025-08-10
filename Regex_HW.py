import csv
import re

with open ('phonebook_raw.csv', encoding = 'utf-8') as file:
    phonebook = list(csv.reader(file, delimiter= ','))

# Задача 1
for row in phonebook[1:]:
    full_name = ' '.join(row[:3]).split()
    lastname = full_name[0] if len(full_name)>0 else ''
    firstname = full_name[1] if len(full_name)>1 else ''
    surname = full_name[2] if len(full_name)>2 else ''
    row[0] = lastname
    row[1] = firstname
    row[2] = surname

# Задача 2
    pattern = r'(\+7|8)\s*\(?(\d{3})\)?[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})(\s\(?)?(доб\.?)?\s?(\d+)?(\))?'
    pattern_sub = r'+7(\2)\3-\4-\5 \7\8'

    result = re.sub (pattern, pattern_sub, row[5])
    row[5] = result.strip()

# Задача 3
unique_contacts = {}
for row in phonebook[1:]:
    key = row[0], row[1]
    if key not in unique_contacts:
        unique_contacts[key] = row
    else:
        exist = unique_contacts[key]
        print (exist)
        for i in range(2, 7):
            if not exist[i].strip() and row[i].strip():
                exist[i] = row[i]

    correct_phonebook = [phonebook[0]]
    correct_phonebook.extend(unique_contacts.values())

    with open("phonebook.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(correct_phonebook)






