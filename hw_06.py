import re
from collections import UserDict

def input_error(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Контакт не знайдено."
        except ValueError as e:
            return f"Помилка: {e}"
        except IndexError:
            return "Недостатньо аргументів. Спробуйте ще раз."
    return wrapper

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass

class Phone(Field):
    def __init__(self, value):
        digits_only = re.sub(r"\D", "", value)

        if digits_only.startswith("380") and len(digits_only) == 12:
            digits_only = digits_only[-10:]

        if len(digits_only) != 10:
            raise ValueError("Номер телефону має містити рівно 10 цифр (без коду країни).")

        self.raw = digits_only
        super().__init__(self.format_number())

    def format_number(self):
        return f"{self.raw[:3]}-{self.raw[3:6]}-{self.raw[6:]}"

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    @input_error
    def add_phones(self, phone_list):
        for number in phone_list:
            self.phones.append(Phone(number))
        return "Телефони додано."

    @input_error
    def edit_phone(self, old, new):
        for i, phone in enumerate(self.phones):
            if phone.raw == re.sub(r"\D", "", old)[-10:]:
                self.phones[i] = Phone(new)
                return "Номер оновлено."
        raise KeyError("Старий номер не знайдено.")

    @input_error
    def find_phone(self, number):
        for phone in self.phones:
            if phone.raw == re.sub(r"\D", "", number)[-10:]:
                return phone
        raise KeyError("Номер не знайдено.")

    def __str__(self):
        phones = "; ".join(str(p) for p in self.phones)
        return f"{self.name.value}: {phones}"

class AddressBook(UserDict):
    @input_error
    def add_record(self, record):
        self.data[record.name.value] = record
        return "Контакт додано."

    @input_error
    def find(self, name):
        return self.data[name]

    @input_error
    def delete(self, name):
        del self.data[name]
        return "Контакт видалено."

def main():
    book = AddressBook()
    print("Вітаю! Це ваша адресна книга.")
    print("Введіть команду у форматі: add Ім'я, телефон, робочий телефон (за наявності)")

    while True:
        user_input = input("Введіть команду: ").strip()
        if not user_input:
            continue

        parts = user_input.split()
        command = parts[0].lower()
        args = " ".join(parts[1:]).split(",")
        args = [arg.strip() for arg in args if arg.strip()]

        if command == "exit":
            print("До зустрічі!")
            break

        elif command == "add":
            name = args[0]
            phones = args[1:]
            record = Record(name)
            print(record.add_phones(phones))
            print(book.add_record(record))

        elif command == "edit":
            name = args[0]
            old = args[1]
            new = args[2]
            record = book.find(name)
            print(record.edit_phone(old, new))

        elif command == "phone":
            name = args[0]
            record = book.find(name)
            print(record)

        elif command == "find":
            name = args[0]
            record = book.find(name)
            print(record)

        elif command == "delete":
            name = args[0]
            print(book.delete(name))

        elif command == "all":
            if not book.data:
                print("Адресна книга порожня.")
            else:
                for record in book.data.values():
                    print(record)

        else:
            print("Невідома команда. Спробуйте: add, edit, phone, find, delete, all, exit.")

if __name__ == "__main__":
    main()