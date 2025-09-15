from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Contact:
    name: str
    phone: str
    email: str
    tags: list[str] = field(default_factory = list)
    creation_date: datetime = field(init = False , default_factory = datetime.now)

    def add_tag(self, tag: str):
        self.tags.append(tag)

    def __str__(self) -> str:
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}, Tags: {self.tags}, Created_on: {self.creation_date}"









