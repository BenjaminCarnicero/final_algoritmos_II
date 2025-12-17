from imessage import IMessage

class WhatsAppMessage(IMessage):

    def send_message(self, customer, rental):
        print("WhatsApp enviado al cliente")
