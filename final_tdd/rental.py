from imessage import IMessage

class Rental:
    def __init__(self, customer, cubicles, start_date, end_date, message: IMessage):
        self.customer = customer
        self.cubicles = cubicles
        self.start_date = start_date
        self.end_date = end_date
        self.message = message

    def send_expiration_message(self):
        self.message.send_message(self.customer, self)
