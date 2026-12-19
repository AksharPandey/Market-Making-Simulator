import heapq


class OrderBook:
    def __init__(self):
        self.bids = []
        self.asks = []
        self.orders = {}
        self.trades = []

    def add_order(self, order):
        if order.side == 'buy':
            heapq.heappush(self.bids, (-order.price, order.timestamp, order.i_d))
        else:
            heapq.heappush(self.asks, (order.price, order.timestamp, order.i_d))

        self.orders[order.i_d] = order

    def best_bid(self):
        while self.bids:
            x = self.bids[0]
            if x[2] in self.orders:
                return -x[0]
            else:
                heapq.heappop(self.bids)

    def best_ask(self):
        while self.asks:
            x = self.asks[0]
            if x[2] in self.orders:
                return x[0]
            else:
                heapq.heappop(self.asks)

    def cancel_order(self, order_id):
        if order_id in self.orders:
            del self.orders[order_id]

    def match_buy(self, order):
        while order.quantity > 0 and (self.best_ask() is not None) and self.best_ask() <= order.price:
            base = self.orders[self.asks[0][2]]
            trades = min(base.quantity, order.quantity)
            order.quantity -= trades
            base.quantity -= trades
            if base.quantity == 0:
                del self.orders[base.i_d]
            self.trades.append((order.i_d, base.i_d, trades, base.price))

    def match_sell(self, order):
        while order.quantity > 0 and (self.best_bid() is not None) and self.best_bid() >= order.price:
            base = self.orders[self.bids[0][2]]
            trades = min(base.quantity, order.quantity)
            order.quantity -= trades
            base.quantity -= trades
            if base.quantity == 0:
                del self.orders[base.i_d]
            self.trades.append((base.i_d, order.i_d, trades, base.price))

    def submit_order(self, order):
        if order.side == 'buy':
            self.match_buy(order)
        else:
            self.match_sell(order)

        if order.quantity > 0:
            self.add_order(order)


