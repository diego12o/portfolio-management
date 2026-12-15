from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Stock:
    """
    Represents a stock with its symbol, current price, and quantity.
    """
    symbol: str
    price: Decimal
    quantity: Decimal
    target_allocation: Decimal

    def __post_init__(self):
        self.price = Decimal(str(self.price))
        self.quantity = Decimal(str(self.quantity))
        self.target_allocation = Decimal(str(self.target_allocation))

    @property
    def market_value(self) -> Decimal:
        """
        Calculate the market value of the stock.
        """
        return self.price * self.quantity

    def current_price(self, current_price: Decimal | float | int) -> None:
        """
        Update the current price of the stock.
        """
        self.price = Decimal(str(current_price))

    def sell_stock(self, quantity: Decimal | float | int) -> None:
        """
        Sell a specified quantity of the stock.
        """
        quantity = Decimal(str(quantity))

        if quantity >= self.quantity:
            self.quantity = Decimal("0")
            return

        self.quantity = self.quantity - quantity

    def buy_stock(self, quantity: Decimal | float | int) -> None:
        """
        Buy a specified quantity of the stock.
        """
        quantity = Decimal(str(quantity))
        self.quantity = self.quantity + quantity