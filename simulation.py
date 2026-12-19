import random
from bookorder import OrderBook
from agents import MarketMaker, noise_order


def run_simulation(steps, spread, sigma):
    book = OrderBook()
    mm = MarketMaker(spread)
    value = 100
    true_values = []
    pnls = []
    inventories = []

    for step in range(steps):
        value += random.gauss(0, sigma)
        true_values.append(value)
        book.submit_order(noise_order(round(value)))
        mm.quotes(book, round(value))
        mm.update_fills(book)
        pnls.append(mm.pnl(value))
        inventories.append(mm.inventory)

    return true_values, pnls, inventories, len(book.trades)


