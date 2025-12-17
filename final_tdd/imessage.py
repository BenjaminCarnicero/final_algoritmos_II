from abc import ABC, abstractmethod

class IMessage(ABC):

    @abstractmethod
    def send_message(self, customer, rental):
        pass
