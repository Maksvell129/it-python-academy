

def pay(payment_type: str, amount):
    if payment_type == "card":
        print("Оплата картой")
    elif payment_type == "cash":
        print("Оплата наличными")
    elif payment_type == "crypto":
        print("Оплата криптовалютой")
    elif payment_type == "ecommerce":
        print("...")


class CardPayment:
    def pay(self, amount):
        print("Оплата картой")


class CashPayment:
    def pay(self, amount):
        print("Оплата наличными")


def process_payment(payment: CashPayment | CardPayment, amount):
    payment.pay(amount)
