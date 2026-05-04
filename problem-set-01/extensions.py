'''
In a file called `extensions.py`, implement a program that prompts the user for the name of a file and then outputs that file’s media type if the file’s name ends, case-insensitively, in any of these suffixes:

- `.gif`
- `.jpg`
- `.jpeg`
- `.png`
- `.pdf`
- `.txt`
- `.zip`

If the file’s name ends with some other suffix or has no suffix at all, output `application/octet-stream` instead, which is a common default.
'''

# image: gif, jpg, jpeg, png,
# text: txt
# application: pdf
# zip: zip

# Read input from user
text = input("File name: ").strip().lower()

# if/elif statements to check if the input ends with specified suffixes
if (text.endswith(".jpg") or text.endswith(".jpeg")):
    print("image/jpeg")
elif (text.endswith(".png")):
    print("image/png")
elif (text.endswith(".gif")):
    print("image/gif")
elif (text.endswith(".txt")):
    print("text/plain")
elif (text.endswith(".pdf")):
    print("application/pdf")
elif (text.endswith(".zip")):
    print("application/zip" )
else:
    print("application/octet-stream")
