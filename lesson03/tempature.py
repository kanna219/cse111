def fahrenheit_to_celsius(fahr):
    cels = (fahr - 32) * 5 /9
    return cels


def main():
    # Get a fahrenheit tempature from the user.
    f = float(input("Please ener a fahrenheit tempature: "))

    # Call the fahrenheit_to_celusius function.
    c = fahrenheit_to_celsius(f)

    # Print the celisius tempature for the user to see.
    print(f"{c:.1f}")


main()