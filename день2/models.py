import datetime


class ShortLink:

    original_url: str
    short_code: str
    created_at: datetime.datetime
    click_count: int

    def __init__(self, original_url, short_code):
        self.original_url = original_url
        self.short_code = short_code
        self.created_at = datetime.datetime.now()
        self.click_count = 0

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

def print_summary(link):
    print(link)

link1 = ShortLink("https://example.com", "abc123")
link2 = ShortLink( "https://exame.com", "abc123")
print_summary(link1)

class PremiumShortLink(ShortLink):
    expires_at: datetime.datetime

    def __init__(self, original_url, short_code):
        super().__init__(original_url, short_code)
        self.expires_at = datetime.datetime.now()

prim_link = PremiumShortLink("https://prem.com", "prm123")
print_summary(prim_link)

class Dog:
    dog_name: str
    def __init__(self, dog_name):
        self.dog_name = dog_name

    def __str__(self) -> str:
        return self.dog_name

print_summary(Dog("bobik"))