def main():
    greeting = input("Greeting: ").strip().lower()
    cash = value(greeting)
    print(f"${cash}")


def value(greeting):
    if (greeting.startswith("hello")):
        return 0
    elif (greeting.startswith("h")):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
