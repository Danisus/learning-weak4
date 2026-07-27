def methWithFor(nums):
    res_list = []
    for item in nums:
        if item % 2 == 0:
            res_list.append(item * 2)
        else:
            res_list.append(item)
    return res_list

def methWithComprehensions(nums):
    res_list = [i * 2 if i % 2 ==0 else i for i in nums]
    return res_list

def describe_person(name, age, **kwargs):
    print(f"name: {name}")
    print(f"age: {age}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

danis = ["forza", "genshin", "geoguessr"]
azamat = ["cs2", "anton"]
artem = ["cs", "kenshin", "sir", "minecraft"]

favorite_games = {"danis": danis, "azamat": azamat, "artem": artem}

for name, games in favorite_games.items():
    print(f"{name}: {len(games)} игр(ы)")


def add_item(item, target_list=[]):
    target_list.append(item)
    return target_list

print(add_item(2))
print(add_item(3))
print(add_item(2))
# типа из за того что мы не передаем лист у нас все сохраняется в target_list или что

shortener = ("URL Shortener API", "Java", "in progress")
name, lang, status = shortener
print(name, lang, status)