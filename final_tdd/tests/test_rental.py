import unittest
from rental import Rental

"""
Test TDD:
Verifica que Rental delega el envio del mensaje
sin depender de la implementacion concreta.
"""


# Mock de IMessage
class MockMessage:
    def __init__(self):
        self.was_called = False

    def send_message(self, customer, rental):
        self.was_called = True


class TestRental(unittest.TestCase):

    def test_send_expiration_message_calls_message(self):
        # Arrange/preparar
        message = MockMessage()
        customer = None          
        cubicles = []            

        rental = Rental(customer, cubicles, "2025-01-01", "2025-01-10", message)

        # Act/ejecutar
        rental.send_expiration_message()

        # Assert/verificar
        self.assertTrue(message.was_called)


if __name__ == "__main__":
    unittest.main()
