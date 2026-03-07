def main():
    grocery_list()

def grocery_list():
    my_list = {}

    while True:
        try:
            item = input().upper()

            if item in my_list:
                my_list[item] += 1
            else:
                my_list[item] = 1

        except EOFError:
            break

    for k, v in sorted(my_list.items()):
        print(v, k)


if __name__ == "__main__":
    main()