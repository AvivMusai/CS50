import inflect
p = inflect.engine()
names = []

try:
      while True:
            name = input("Name: ")
            names.append(name)


except EOFError:
        pass

phrase=p.join(names)
print(f"\nAdieu, adieu, to {phrase}")

'''
try:
        while True:
            line = input().strip()
            if not line:
                continue
            key = line.strip()
            grocery[key] = grocery.get(key, 0) + 1
    except EOFError:
        pass

'''
