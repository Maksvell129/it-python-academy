class StandardDelivery:
    def calculate(self, price):
        return 10


class ExpressDelivery:
    def calculate(self, price):
        return 30



class Order:
    def __init__(self, delivery_strategy):
        self.delivery_strategy = delivery_strategy

    def delivery_cost(self, price):
        return self.delivery_strategy.calculate(price)


order = Order(StandardDelivery())

print(order.delivery_cost(100))

order = Order(ExpressDelivery())

print(order.delivery_cost(100))
