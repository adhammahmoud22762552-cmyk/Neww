def check(name, age):
    name = str(name).strip()
    age = int(age)
    ok = bool(name) and 7 <= age <= 120
    return {"ok": ok, "name": name, "age": age}
