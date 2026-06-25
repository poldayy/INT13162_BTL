from models.person import Person


class Student(Person):

    def __init__(self, student_id, name, class_name):
        super().__init__(student_id, name)
        self.class_name = class_name

    def show_info(self):
        print(
            f"{self.id:<10}"
            f"{self.name:<25}"
            f"{self.class_name}"
        )