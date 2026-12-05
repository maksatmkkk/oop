class Person:
    def __init__(self, name, bday,occupation,higher_education):
        self.name = name
        self.bday = bday
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        if (self.higher_education == False ):
            print(f"меня зовут {self.name}, я родился {self.bday}, по профессии {self.occupation}, высшего образования нет")
        else:
            print(
                f"меня зовут {self.name}, я родился {self.bday}, по профессии {self.occupation}, высшего образования есть")

Dima = Person("Dima","19 марта 2002 года","Юрист",True)
Dima.introduce()