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
