#currency converter
class currency:
        def currency_converter(self,amount,from_c,to):
            self.amount=amount
            self.from_c=from_c
            self.to=to
            if self.from_c == "USD":
                if self.to == "INR":
                    print (amount * 74.0)
                elif self.to == "EUR":
                    print(amount * 0.85)
                elif self.to == "GBP":
                    print(amount * 0.75)
            elif self.from_c == "INR":
                if self.to == "USD":
                    print (amount / 74.0)
                elif self.to == "EUR":
                    print((amount / 74.0) * 0.85)
                elif self.to == "GBP":
                    print((amount / 74.0) * 0.75)
            elif self.from_c == "EUR":
                if self.to == "USD":
                    print((amount / 0.85 )* 74.0)
                elif self.to == "INR":
                    print((amount / 0.85) * 74.0)
                elif self.to == "GBP":
                    print(amount * 0.88)
            elif self.from_c == "GBP":
                if self.to == "USD":
                    print((amount / 0.75 )* 74.0)
                elif self.to == "INR":
                    print((amount / 0.75) * 74.0)
                elif self.to == "EUR":
                    print(amount / 0.88)
            else:
                raise ValueError("Unsupported currency conversion")
amount=int(input("Enter amount to convert: "))
from_c=input("Enter from currency (USD, INR, EUR, GBP): ")
to=input("Enter to currency (USD, INR, EUR, GBP): ")
c=currency()
c.currency_converter(amount, from_c, to)