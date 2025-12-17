class Cubicle:
    def __init__(self, cubicle_id: int, description: str):
        self.cubicle_id = cubicle_id
        self.description = description
        self.is_available = True

    def reserve(self):
        self.is_available = False

    def release(self):
        self.is_available = True

    def __str__(self):
        status = "Available" if self.is_available else "Reserved"
        return f"Cubicle[{self.cubicle_id}] {self.description} - {status}"
