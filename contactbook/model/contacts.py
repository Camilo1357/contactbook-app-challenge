from dataclasses import dataclass, field

@dataclass
class ContactBook:


    def __init__(self,):
        Contacts: dict[str, Contact] = field(init=False, default_factory=dict)

    def add__contact(self, name: str, phone: str, email: str, tags: list[str]):
        name: str
        phone: str
        email: str
        tags: list[str]

        Contact = Contact(name = name, phone = phone, email = email, tags = tags)






    def deleate_contact(self, phone: str):
        pass

    def list_contacts(self)-> list[Contact]:
        pass

    def contacts_by_tag(self, tag: str) -> list[Contacts]:
        pass

    def search_by_criteria(self, name: str = "", phone: str = "", email: str = "") -> list[Contacts]:
        pass