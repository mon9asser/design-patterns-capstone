from abc import ABC, abstractmethod

class PaymentProvider(ABC):
    
    @abstractmethod
    def pay(amount:float) -> str:
        pass


class Stripe(PaymentProvider):
    def pay(self,amount:float) -> str:
        return f"[Stripe] processed payment of {amount}"
    
class PayPal(PaymentProvider):
    def pay(self,amount:float) -> str:
        return f"[PayPal] processed payment of {amount}"

class Paddle(PaymentProvider):
    def pay(self, amount:float) -> str:
        return f"[Paddle] processed payment of {amount}"

class PaymentCreator(ABC):
    
    @abstractmethod 
    def create_payment_provider() -> PaymentProvider:
        pass

    def process_payment(self, amount:float):
        creator = self.create_payment_provider();
        return creator.pay(amount)


class StripeCreator(PaymentCreator):
    def create_payment_provider(self) -> PaymentProvider:
        return Stripe();


class PayPalCreator(PaymentCreator):
    def create_payment_provider(self) -> PaymentProvider:
        return PayPal();


class PaddleCreator(PaymentCreator):
    def create_payment_provider(self) -> PaymentProvider:
        return Paddle()

 

creators = [
    StripeCreator(),
    PayPalCreator(),
    PaddleCreator()
]

for creator in creators:
    result = creator.process_payment(150.00)
    print(result)