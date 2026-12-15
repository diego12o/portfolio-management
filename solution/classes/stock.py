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

        self._validate_price(self.price)
        self._validate_quantity(self.quantity)
        self._validate_target_allocation(self.target_allocation)

    @staticmethod
    def _validate_price(price: Decimal) -> None:
        """
        Validate that the stock price is finite and greater than zero.
        """
        if not price.is_finite() or price <= 0:
            raise ValueError("Stock price must be finite and greater than zero")

    @staticmethod
    def _validate_quantity(quantity: Decimal) -> None:
        """
        Validate that the stock quantity is finite and non-negative.
        """
        if not quantity.is_finite() or quantity < 0:
            raise ValueError(
                "Stock quantity must be finite and non-negative"
            )

    @staticmethod
    def _validate_target_allocation(target_allocation: Decimal) -> None:
        """
        Validate that the target allocation is finite and between 0 and 1.
        """
        if not target_allocation.is_finite() or not 0 <= target_allocation <= 1:
            raise ValueError(
                "Target allocation must be finite and between 0 and 1"
            )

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
        price = Decimal(str(current_price))
        self._validate_price(price)

        self.price = price

    def sell_stock(self, quantity: Decimal | float | int) -> None:
        """
        Sell a specified quantity of the stock.
        """
        quantity = Decimal(str(quantity))
        self._validate_quantity(quantity)

        if quantity > self.quantity:
            raise ValueError("Sell quantity exceeds available shares")

        self.quantity = self.quantity - quantity

    def buy_stock(self, quantity: Decimal | float | int) -> None:
        """
        Buy a specified quantity of the stock.
        """
        quantity = Decimal(str(quantity))
        self._validate_quantity(quantity)

        self.quantity = self.quantity + quantity