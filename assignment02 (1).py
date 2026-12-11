class Shipment:
    def __init__(self, code, description, weight, fee, destination, address):
        if description.strip() == "" or destination.strip() == "":
            raise ValueError("Description and destination cannot be empty")
        if weight <= 0 or fee <= 0:
            raise ValueError("Weight and fee must be greater than 0")
        self.tracking_code = code
        self.description = description
        self.weight = weight
        self.delivery_fee = fee
        self.destination = destination
        self.delivery_address = address

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5

    def update_delivery_fee(self, fee):
        if fee <= 0:
            raise ValueError("Fee must be greater than 0")
        self.delivery_fee = fee

    def print_shipment(self):
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description   : {self.description}")
        print(f"Weight        : {self.weight:g} KG")
        print(f"Delivery Fee  : {self.delivery_fee:g} EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("Standard Shipment\n")
        super().print_shipment()
        print(f"Estimated Cost: {self.estimated_cost:g} EGP")


class ExpressShipment(Shipment):
    def __init__(self, code, description, weight, fee, destination, address, extra_fee):
        super().__init__(code, description, weight, fee, destination, address)
        if extra_fee < 0:
            raise ValueError("Extra fee must be >= 0")
        self.extra_fee = extra_fee

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    def print_shipment(self):
        print("Express Shipment\n")
        super().print_shipment()
        print(f"Extra Fee     : {self.extra_fee:g} EGP")
        print(f"Estimated Cost: {self.estimated_cost:g} EGP")


class InternationalShipment(Shipment):
    def __init__(self, code, description, weight, fee, destination, address, country, customs_fee):
        super().__init__(code, description, weight, fee, destination, address)
        if country.strip() == "" or customs_fee < 0:
            raise ValueError("Invalid country or customs fee")
        self.destination_country = country
        self.customs_fee = customs_fee

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    def print_shipment(self):
        print("International Shipment\n")
        super().print_shipment()
        print(f"Destination Country : {self.destination_country}")
        print(f"Customs Fee         : {self.customs_fee:g} EGP")
        print(f"Estimated Cost      : {self.estimated_cost:g} EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = []

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.__shipments[key]
        for s in self.__shipments:
            if s.tracking_code == key:
                return s
        return None

    def add_shipment(self, shipment):
        if len(self.__shipments) >= 20:
            print("Delivery center is full.")
            return
        self.__shipments.append(shipment)
        print("Shipment Added Successfully.")

    def remove_shipment(self, code):
        s = self[code]
        if s is None:
            return False
        self.__shipments.remove(s)
        return True

    def print_all_shipments(self):
        print("=" * 40)
        print("Delivery Center :", self.center_name)
        print("=" * 40)
        for s in self.__shipments:
            s.print_shipment()
            print("\n" + "-" * 40 + "\n")


def read_shipment(kind):
    while True:
        try:
            print(f"\n--- {kind} Shipment ---")
            data = [input("Tracking Code: "), input("Description: "),
                    float(input("Weight: ")), float(input("Delivery Fee: ")),
                    input("Destination: "), input("Delivery Address: ")]
            if kind == "Standard":
                return StandardShipment(*data)
            if kind == "Express":
                return ExpressShipment(*data, float(input("Extra Fee: ")))
            return InternationalShipment(*data, input("Destination Country: "), float(input("Customs Fee: ")))
        except ValueError as e:
            print("Invalid data:", e)


center = DeliveryCenter(input("Enter Delivery Center Name: "))
shipments = [read_shipment("Standard"), read_shipment("Express"), read_shipment("International")]
print()
for s in shipments:
    center.add_shipment(s)
print()
center.print_all_shipments()

found = center[input("Enter tracking code to search: ")]
if found:
    found.print_shipment()
else:
    print("Shipment not found.")

if center.remove_shipment(input("\nEnter tracking code to remove: ")):
    print("Shipment removed.\n")
else:
    print("Shipment not found.\n")
center.print_all_shipments()
