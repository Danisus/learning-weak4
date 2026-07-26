import datetime


def describe_person(name: str, age: int, **kwargs) -> None:
    print(f"name: {name}")
    print(f"age: {age}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

danis = ["forza", "genshin", "geoguessr"]
azamat = ["cs2", "anton"]
artem = ["cs", "kenshin", "sir", "minecraft"]

def find_user_age(users: dict, name: str) -> int | None:
    for key, value in users.items():
        if key == name:
            return value
    return None

users = {"danis": 17, "anton": 20, "aza": 18}
print(find_user_age(users, "danis"))

def parse_coordinates(raw: str) -> tuple[float, float]:
    coordinates = raw.split(",")
    return float(coordinates[0]), float(coordinates[1])

print(parse_coordinates("55.75,37.61"))

class ShortLink:

    original_url: str
    short_code: str
    created_at: datetime.datetime
    click_count: int

    def __init__(self, original_url: str, short_code: str) -> None:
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