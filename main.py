#Write a program to create two classes for two different countries that consist of three methods to display the following information of respective country - capital, language and type of country. Then, use Polymorphism to create a common interface for both classes.
class Africa:
    def capital(self):
        print("The capital of Africa is Tanzania")
    def language(self):
        print("The language spoken in Africa is Swahili")
    def type(self):
        print("Africa is a developing country")

class India:
    def capital(self):
        print("The capital of India is New Delhi")
    def language(self):
        print("The language spoken in India is Hindi")
    def type(self):
        print("India is a developing country")

object1=Africa()
object2=India()
for country in (object1, object2):
    country.capital()
    country.language()
    country.type()