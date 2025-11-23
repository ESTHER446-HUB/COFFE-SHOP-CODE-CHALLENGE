from order import Order

class Customer:
    all = []

    def __init__(self, name="string"):
        self.name = name
        self._order = []
        Customer.all.append(self)
        
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        if isinstance(name, str) and 1 <= len(name) <= 15:
            self._name = name
        else:
            raise ValueError("Name must be a string between 1 and 15 characters")
        
    def create_order(self, coffee, price):
        new_order = Order(self, coffee, price)
        return new_order

    def orders(self):
        return [order for order in Order.all if order.customer == self]
    def coffees(self):
        return list({order.coffee for order in self.orders()})
    def total_spent(self):
        return sum(order.price for order in self.orders())
    def num_orders(self):
        return len(self.orders())
    def average_order_price(self):
        orders = self.orders()
        if not orders:
            return 0
        return sum(order.price for order in orders) / len(orders)

        @classmethod
        def most_aficionado(cls,coffee):
            great_customer = None
            max_spent = 0

            for customer in cls.all:
                total_spent = sum(order.price for order in customer.orders() if order.coffee == coffee)
                if total_spent > max_spent:
                    max_spent = total_spent
                    great_customer = customer
            return great_customer if max_spent > 0 else None

