import itertools

SELL = "sell"
BUY = "buy"
count = itertools.count()
id_count = itertools.count()


class Order:
    def __init__(self, side, price, quantity):
        if side not in [BUY, SELL] or quantity <= 0:
            raise ValueError("Not buy or sell")

        self.i_d = next(id_count)
        self.side = side
        self.price = price
        self.quantity = quantity
        self.timestamp = next(count)


