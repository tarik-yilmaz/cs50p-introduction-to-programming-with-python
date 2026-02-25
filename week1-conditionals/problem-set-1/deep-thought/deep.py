text = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip(" ")

if (text == "yes" or text == "42" or text == "forty-two" or text == "forty two"):
    print("yes")
else:
    print("No")