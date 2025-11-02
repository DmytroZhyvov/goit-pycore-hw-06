from collections import UserDict


class Field:
    """Base class for fields"""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    """Class to store a contact name. Required field"""

    def __init__(self, value:str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty or contain only spaces")
        super().__init__(value.strip())

class Phone(Field):
    """Class to store phone numbers"""

    def __init__(self, value: str):
        if not isinstance(value, str) or not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain 10 digits.")
        super().__init__(value)


class Record:
    """Class to store contact data (name and phone numbers)"""

    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: list[Phone] = []

    # Add phone number to a contact
    def add_phone(self, phone_number: str):
        if self.find_phone(phone_number):
            raise ValueError("Phone number already in use. Enter a new phone number.")
        self.phones.append(Phone(phone_number))

    # Delete contact's phone number if it exists
    def remove_phone(self, phone_number: str):
        phone = self.find_phone(phone_number)
        if phone:
            self.phones.remove(phone)
            return True
        return False

    # Edit contact's phone number
    def edit_phone(self, current_number: str, new_number: str):
        phone = self.find_phone(current_number)
        if not phone:
            raise ValueError("Phone number not found.")

        if self.find_phone(new_number):
            raise ValueError("Phone number already in use. Enter a new phone number.")

        phone.value = Phone(new_number).value

        return True

    # Find contact phone number
    def find_phone(self, phone_number: str):
        return next((phone for phone in self.phones if phone.value == phone_number), None)

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Class to store contact records"""

    # Add a new record
    def add_record(self, record: Record):
        self.data[record.name.value] = record

    # Find a record by contact name
    def find(self, name: str):
        return self.data.get(name)

    # Delete a record by contact name
    def delete(self, name: str):
        if name in self.data:
            del self.data[name]
            return True
        return False

