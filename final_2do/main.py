from app.rental_controller import RentalController
from dom.customer import Customer
from dom.cubicle import Cubicle
from datetime import date


def show_menu():
    print("\n=== Sistema de Alquiler QBIGOTec ===")
    print("1. Crear cliente")
    print("2. Crear alquiler")
    print("3. Listar alquileres")
    print("4. Mostrar cubiculos")
    print("5. Notificar vencimientos")
    print("0. Salir")


def print_rental_receipt(rental, rental_number, cubicle_type, quantity):
    today = date.today()

    print("\n====================================")
    print("           RECIBO DE ALQUILER")
    print("------------------------------------")
    print(f"Alquiler Nro: {rental_number}")
    print(f"Cliente: {rental.customer.name}")
    print(f"Telefono: {rental.customer.phone}")
    print(f"Email: {rental.customer.email}")

    print("\nDetalle del alquiler:")
    print(f"Tipo de cubiculo: {cubicle_type}")
    print(f"Cantidad: {quantity}")

    print("\nFecha de emision:", today)
    print("====================================\n")


def main():
    # Persistencia en memoria
    customers = []

    # Cubiculos hardcodeados
    cubicles = [
        Cubicle(1, "Cubiculo estandar"),
        Cubicle(2, "Cubiculo accesible"),
        Cubicle(3, "Cubiculo premium")
    ]

    controller = RentalController()

    while True:
        show_menu()
        option = input("Seleccione una opcion: ")

        if option == "1":
            customer_id = int(input("ID del cliente: "))
            name = input("Nombre del cliente: ")
            phone = input("Telefono del cliente: ")
            email = input("Email del cliente: ")

            customer = Customer(customer_id, name, phone, email)
            customers.append(customer)

            print("Cliente creado correctamente.")

        elif option == "2":
            if not customers:
                print("No hay clientes cargados.")
                continue

            print("\nClientes disponibles:")
            for c in customers:
                print(f"ID: {c.customer_id} - Nombre: {c.name}")

            customer_id = int(input("Ingrese el ID del cliente: "))
            customer = next((c for c in customers if c.customer_id == customer_id), None)

            if customer is None:
                print("Cliente no encontrado.")
                continue

            # Cubiculos disponibles por tipo
            available_by_type = {}
            for cub in cubicles:
                if cub.is_available:
                    available_by_type.setdefault(cub.description, []).append(cub)

            if not available_by_type:
                print("No hay cubiculos disponibles.")
                continue

            print("\nTipos de cubiculo disponibles:")
            types = list(available_by_type.keys())
            for i, t in enumerate(types, start=1):
                print(f"{i} - {t} ({len(available_by_type[t])} disponibles)")

            type_option = int(input("Seleccione tipo de cubiculo: ")) - 1
            if type_option < 0 or type_option >= len(types):
                print("Tipo invalido.")
                continue

            selected_type = types[type_option]
            available_cubicles = available_by_type[selected_type]

            quantity = int(input("Ingrese la cantidad: "))
            if quantity > len(available_cubicles):
                print("No hay suficiente cantidad disponible.")
                continue

            selected_cubicles = available_cubicles[:quantity]

            rental = controller.create_rental(
                customer,
                selected_cubicles
            )

            rental_number = len(controller.list_rentals())
            print_rental_receipt(rental, rental_number, selected_type, quantity)

        elif option == "3":
            print("\n=== Alquileres ===")
            for rental in controller.list_rentals():
                print(rental)

        elif option == "4":
            print("\nCubiculos:")
            for c in cubicles:
                estado = "Disponible" if c.is_available else "Reservado"
                print(f"ID {c.cubicle_id} - {c.description} - {estado}")

        elif option == "5":
            controller.notify_expirations()
            print("Notificaciones de vencimiento enviadas.")

        elif option == "0":
            print("Saliendo del sistema.")
            break

        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()
