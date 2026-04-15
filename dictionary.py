capitals = {"USA":"Washington D.C" ,
            "Zimbabwe":"Harare",
            "India":"New Delhi",
            "China":"Beijing",
            "Russia":"Moscow"}

if capitals.get("Japana"):
    print("That capital exists")
else:
    print("That capital doesn't exist")

capitals.update({"Germany":"Berlin"})
capitals.update({"USA":"Detroit"})
capitals.pop("China")

keys = capitals.keys()
values = capitals.values()
print(keys)
print(values)


for key,values in capitals.items():
    print(f"{key}:{values}")