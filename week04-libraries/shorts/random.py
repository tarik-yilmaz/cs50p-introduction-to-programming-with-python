cards = ["jack", "queen", "king"]

def main(): ...

main()


import random

cards = ["jack", "queen", "king"]


def main():
    print(random.choice(cards))


main()



import random

cards = ["jack", "queen", "king"]


def main():
    print(random.choices(cards, k=2))


main()



import random

cards = ["jack", "queen", "king"]


def main():
    print(random.choices(cards, weights=[100, 0, 0], k=2))


main()



import random

cards = ["jack", "queen", "king"]


def main():
    print(random.sample(cards, k=2))


main()



import random

cards = ["jack", "queen", "king"]


def main():
    random.seed(0)
    print(random.sample(cards, k=2))


main()