def build_and_print_grocery():
    grocery = {}
    try:
        while True:
            line = input().strip()
            if not line:
                continue
            key = line.strip()
            grocery[key] = grocery.get(key, 0) + 1
    except EOFError:
        pass

    # Sort keys alphabetically (case-insensitive) and print each item in UPPERCASE with its count
    for item, count in sorted(grocery.items(), key=lambda kv: kv[0].casefold()):
        print(f"{count} {item.upper()}")


if __name__ == "__main__":
    build_and_print_grocery()
