profile = {"name":"Arun",
           "age": 33,
           "city" : "Banglore",
}
print(profile)
profile ["age"] = 27
print("set directly", profile)
profile ["age"] += 27
print(profile)

skill = {"python", "java", "python"}
print(skill)
subject = {"english", "java", "maths"}
common = skill ^ subject
print(common)
frozen = frozenset(skill)
print(frozen)