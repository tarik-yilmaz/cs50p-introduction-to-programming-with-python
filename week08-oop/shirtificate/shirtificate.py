"""
In a file called shirtificate.py, implement a program that prompts the user for their name and outputs, using fpdf2,
a CS50 shirtificate in a file called shirtificate.pdf
"""
from fpdf import FPDF

class Shirt:
    def __init__(self, name):
        self.name = name
        self.create_shirt()


    def create_shirt(self):
        pdf = FPDF(orientation="portrait", format="A4")
        pdf.add_page()
        pdf.set_font('Helvetica', size=40)
        pdf.cell(
            0, 40, text="CS50 Shirtificate", align='C',
        )

        pdf.image("shirtificate.png", x=10, y=70, w= 190)

        pdf.set_font('Helvetica', style='B', size=22)
        pdf.set_text_color(255, 255, 255)
        pdf.text(x=60, y= 130, text=f"{self.name} took CS50")

        pdf.output("shirtificate.pdf")


def main():
    name =  input("Name: ")
    shirt = Shirt(name)
    shirt.create_shirt()


if __name__ == "__main__":
    main()
