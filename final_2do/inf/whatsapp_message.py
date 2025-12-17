from dom.imessage import IMessage


class WhatsAppMessage(IMessage):
    def send_message(self, customer, rental):
        print(
            f"[WhatsApp] Aviso enviado a {customer.name} "
            f"({customer.phone}) por vencimiento de alquiler."
        )
