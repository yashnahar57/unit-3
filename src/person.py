from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name):
        self._name = name

    def get_name(self):
        return self._name

    @abstractmethod
    def display_report(self):
        pass
