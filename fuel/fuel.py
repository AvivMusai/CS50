def main():
    while True:
        try:
            fraction = input("Fraction: ").strip()
            x_str, y_str = fraction.split("/")
            x = int(x_str)
            y = int(y_str)

            # Validate values
            if x < 0:
                raise ValueError("numerator must be non-negative")
            if y == 0:
                raise ZeroDivisionError("denominator must not be zero")
            if y < 0:
                raise ValueError("denominator must be positive")
            if x > y:
                raise ValueError("numerator cannot be greater than denominator")

            percent = round((x / y) * 100)

            if percent <= 1:
                print("E")
            elif percent >= 99:
                print("F")
            else:
                
                print(f"{percent}%")

            break  # valid input handled, exit loop

        except (ValueError, ZeroDivisionError):
            # Any parsing error, invalid integers, division by zero,
            # or our explicit validation failures should prompt again.
            continue





main()

