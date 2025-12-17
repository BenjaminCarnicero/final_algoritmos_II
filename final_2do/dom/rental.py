from dom.imessage import IMessage
from dom.cubicle import Cubicle
from dom.customer import Customer


class Rental:
    def __init__(
        self,
        customer: Customer,
        cubicles: list[Cubicle],
        message: IMessage
    ):
        self.customer = customer
        self.cubicles = cubicles
        self.message = message

    def send_expiration_message(self):
        self.message.send_message(self.customer, self)

    def reserve_cubicles(self):
        for cubicle in self.cubicles:
            cubicle.reserve()

    def release_cubicles(self):
        for cubicle in self.cubicles:
            cubicle.release()

    def __str__(self):
        cubicles_str = ", ".join(c.description for c in self.cubicles)
        return (
            f"Alquiler - Cliente: {self.customer.name}, "
            f"Cubiculos: [{cubicles_str}]"
        )
