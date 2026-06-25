from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(self, student_id, name):
        self.id = student_id
        self.name = name

    @abstractmethod
    def show_info(self):
        pass