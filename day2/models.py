from datetime import datetime
from pydantic import BaseModel, field_validator, Field


class ShortLink(BaseModel):

    original_url: str
    short_code: str
    created_at: datetime = Field(default_factory=datetime.now)
    click_count: int = 0

    @property
    def clicks(self) -> int:
        return self.click_count

    def register_click(self):
        self.click_count += 1

    def __str__(self) -> str:
        return f"{self.short_code} -> {self.original_url} ({self.click_count} clicks)"

    def __eq__(self, other) -> bool:
        if not isinstance(other, ShortLink):
            return NotImplemented
        return self.short_code == other.short_code

    def __hash__(self) -> int:
        return hash(self.short_code)

    @field_validator("original_url")
    @classmethod
    def validate(cls, v):
        if not (v.startswith("http://") or v.startswith("https://")):
            raise ValueError("Invalid URL")
        else:
            return v

def print_summary(link):
    print(link)

link1 = ShortLink(original_url="https://example.com", short_code="abc123")
link2 = ShortLink(original_url="https://exame.com", short_code="abc123")
print_summary(link1)

class PremiumShortLink(ShortLink):
    expires_at: datetime = Field(default_factory=datetime.now)

    def __init__(self, original_url, short_code):
        super().__init__(original_url=original_url, short_code=short_code)
        self.expires_at = datetime.now()

prim_link = PremiumShortLink(original_url="https://prem.com", short_code="prm123")
print_summary(prim_link)

class Dog:
    dog_name: str
    def __init__(self, dog_name):
        self.dog_name = dog_name

    def __str__(self) -> str:
        return self.dog_name

print_summary(Dog("bobik"))