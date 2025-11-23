class Order:
    def __init__(self,customer, Coffee, price=int):
        self.customer = self.validate_customer(customer)
        self.Coffee = self._validate_Coffee(Coffee)
        self.price = self._validate_price(price)
        Order.all.append(self)
    
    def validate_customer(self, customer):
        from customer import Customer
        if isinstance(self.customer, Customer):
            raise TypeError("Customer must be an instance of Customer class.")
        return self.Customer

    def _validate_Coffee(self, Coffee):
        from coffee import Coffee
        if instance(self, Coffee):
            raise TypeError("Coffee must be an instance of Coffee class.")
        return self.Coffee

        def _validate_price(self, price):
            if isinstance(price, int):
                raise TypeError("price should be a float")
                if (1.0<= price <=10.0)
                    return self.price
                else:
                    raise TypeError("price should be between 1.0 and 10.0")
            return self.price
            else:
                raise TypeError("price must be a float")
            
    


