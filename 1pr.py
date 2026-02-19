class Human:
    def __init__(self, name, age):
        self.name = name      # публічний атрибут
        self._age = age       # інкапсуляція (захищений)

    def activity(self):
        return "Людина живе та працює"


class Student(Human):
    def __init__(self, name, age, university):
        super().__init__(name, age)
        self.__university = university   # інкапсуляція (приватний)

    # поліморфізм (перевизначення методу)
    def activity(self):
        return "Студент навчається"

    def get_university(self):
        return self.__university


# використання
human = Human("Олег", 30)
student = Student("Анна", 19, "КПІ")

print(human.activity())
print(student.activity())
print("Університет студента:", student.get_university())
