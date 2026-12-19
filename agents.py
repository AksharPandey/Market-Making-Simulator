import random
from order import Order, BUY, SELL


def noise_order(price):
    x = random.choice((BUY, SELL))
    y = random.randint(-3, 3) + price
    z = random.randint(1, 10)
    return Order(x, y, z)

class MarketMaker:
    def __init__(self, spread):
        self.spread = spread
        self.cash = 0
        self.inventory = 0
        self.bid_order = None
        self.ask_order = None
        self.my_ids = set()
        self.trades_seen = 0

    def pnl(self, fair_value):
        return self.cash + self.inventory*fair_value

    def quotes(self, book, fair):
        if self.bid_order is not None:
            book.cancel_order(self.bid_order.i_d)
        if self.ask_order is not None:
            book.cancel_order(self.ask_order.i_d)

        bid = Order(BUY, round(fair - self.spread/2), random.randint(1, 5))
        ask = Order(SELL, round(fair + self.spread/2), random.randint(1, 5))
        book.submit_order(bid)
        book.submit_order(ask)
        self.my_ids.add(bid.i_d)
        self.my_ids.add(ask.i_d)
        self.bid_order = bid
        self.ask_order = ask

    def update_fills(self, book):
        for x in book.trades[self.trades_seen:]:
            if x[0] in self.my_ids:
                self.cash -= x[3]*x[2]
                self.inventory += x[2]
            if x[1] in self.my_ids:
                self.cash += x[3]*x[2]
                self.inventory -= x[2]
        self.trades_seen = len(book.trades)

