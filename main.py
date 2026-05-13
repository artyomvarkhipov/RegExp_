from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
pprint(contacts_list)

contacts_dict = {}  # словарь для объединения дубликатов
for contact in contacts_list:
    # Причесываем ФИО
    full_name_list = " ".join(contact[:3]).split()
    full_name_list = (full_name_list + ["", ""])[:3]
    contact[:3] = full_name_list[:3]

    # Причесываем номера телефонов
    phone_pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(\s*\(?доб\.?\s*(\d+)\)?)?"
    phone_sub = r"+7(\2)\3-\4-\5 доб.\7"
    contact[5] = re.sub(phone_pattern, phone_sub, contact[5]).strip()
    contact[5] = contact[5].replace(" доб.None", "").strip()

    # Причесываем дубликаты
    name_key = (contact[0], contact[1])  # уникальный ключ ФИО
    if name_key not in contacts_dict:
        contacts_dict[name_key] = contact
    else:
        # Если дубликат найден — заполняются пустые ячейки новыми данными
        for i in range(len(contact)):
            if not contacts_dict[name_key][i]:
                contacts_dict[name_key][i] = contact[i]
fixed_contact_list = list(contacts_dict.values())

# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(fixed_contact_list)
