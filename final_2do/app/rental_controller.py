from dom.rental import Rental
from inf.whatsapp_message import WhatsAppMessage


class RentalController:
    def __init__(self):
        self.rentals = []

    def create_rental(self, customer, cubicles):
        message = WhatsAppMessage()
        rental = Rental(customer, cubicles, message)

        rental.reserve_cubicles()
        self.rentals.append(rental)

        return rental

    def list_rentals(self):
        return self.rentals

    def notify_expirations(self):
        for rental in self.rentals:
            rental.send_expiration_message()
