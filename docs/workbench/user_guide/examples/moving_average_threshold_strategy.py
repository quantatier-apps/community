from quantaworkbench_ctastrategy import CtaTemplate


class MovingAverageThresholdStrategy(CtaTemplate):
    # One entry per run. Leave the position open at the end.
    def on_init(self):
        self.order_ids = []
        self.fill_price = None

    # Use two completed half hours, even at a quarter past.
    def reference_price(self):
        if not self.ta.ready(interval="30m", bars=2):
            return None
        return self.ta.sma(period=2, interval="30m")

    # Check the spread once per completed 15-minute bar.
    def on_15min_bar(self, bar):
        average = self.reference_price()
        if average is None or self.order_ids:
            return
        if bar.close_price - average >= 3:
            self.order_ids = self.buy(price=bar.close_price, volume=2)

    # Read the execution price only after a fill arrives.
    def on_trade(self, trade):
        self.fill_price = trade.price
