from decimal import Decimal
import pytest
from solution.classes.stock import Stock


def test_market_value():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    assert stock.market_value == Decimal("1000")


def test_update_price():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.current_price(150)

    assert stock.price == Decimal("150")
    assert stock.market_value == Decimal("1500")


def test_buy_stock():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.buy_stock(5)

    assert stock.quantity == Decimal("15")


def test_sell_stock_partial_quantity():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.sell_stock(3)

    assert stock.quantity == Decimal("7")


def test_sell_stock_all_quantity():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.sell_stock(10)

    assert isinstance(stock.quantity, Decimal)
    assert stock.quantity == Decimal("0")


@pytest.mark.parametrize(
    "available_quantity, sell_quantity",
    [
        (10, 20),
        (0, 1),
        (0.5, 0.6)
    ]
)
def test_sell_stock_more_than_available_quantity(
    available_quantity, sell_quantity
):

    stock = Stock(
        symbol="META",
        price=100,
        quantity=available_quantity,
        target_allocation=1.0
    )

    with pytest.raises(ValueError):
        stock.sell_stock(sell_quantity)

    assert stock.quantity == Decimal(str(available_quantity))


def test_market_value_after_buy():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.buy_stock(5)

    assert stock.market_value == Decimal("1500")


def test_market_value_after_sell():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.sell_stock(5)

    assert stock.market_value == Decimal("500")


def test_stock_converts_numeric_values_to_decimal():

    test_cases = [
        (100, 10, 1),
        (100.0, 10.0, 1.0),
        (Decimal("100"), Decimal("10"), Decimal("1"))
    ]

    for price, quantity, target_allocation in test_cases:

        stock = Stock(
            symbol="META",
            price=price,
            quantity=quantity,
            target_allocation=target_allocation
        )

        assert isinstance(stock.price, Decimal)
        assert isinstance(stock.quantity, Decimal)
        assert isinstance(stock.target_allocation, Decimal)

        assert stock.price == Decimal("100")
        assert stock.quantity == Decimal("10")
        assert stock.target_allocation == Decimal("1")


def test_market_value_decimal_precision():

    stock = Stock(
        symbol="META",
        price=0.1,
        quantity=3,
        target_allocation=1.0
    )

    assert isinstance(stock.market_value, Decimal)
    assert stock.market_value == Decimal("0.3")


def test_update_price_with_float():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=1.0
    )

    stock.current_price(10.99)

    assert isinstance(stock.price, Decimal)
    assert stock.price == Decimal("10.99")
    assert stock.market_value == Decimal("109.90")


def test_buy_fractional_stock():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=0.1,
        target_allocation=1.0
    )

    stock.buy_stock(0.2)

    assert isinstance(stock.quantity, Decimal)
    assert stock.quantity == Decimal("0.3")


def test_sell_fractional_stock():

    stock = Stock(
        symbol="META",
        price=100,
        quantity=0.3,
        target_allocation=1.0
    )

    stock.sell_stock(0.1)

    assert isinstance(stock.quantity, Decimal)
    assert stock.quantity == Decimal("0.2")

@pytest.mark.parametrize(
    "price",
    [
        0,
        -100,
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity")
    ]
)
def test_stock_rejects_invalid_price(price):

    with pytest.raises(ValueError):
        Stock(
            symbol="META",
            price=price,
            quantity=10,
            target_allocation=1.0
        )

@pytest.mark.parametrize(
    "price",
    [
        0,
        -100,
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity")
    ]
)
def test_update_price_rejects_invalid_price(price):

    stock = Stock("META", 100, 10, 1.0)

    with pytest.raises(ValueError):
        stock.current_price(price)

    assert stock.price == Decimal("100")

def test_stock_accepts_small_positive_price():

    stock = Stock("META", 0.001, 10, 1.0)

    assert stock.price == Decimal("0.001")

@pytest.mark.parametrize(
    "target_allocation",
    [
        -0.1,
        1.1,
        Decimal("NaN"),
        Decimal("Infinity"),
        Decimal("-Infinity")
    ]
)
def test_stock_rejects_invalid_target_allocation(target_allocation):

    with pytest.raises(ValueError):
        Stock(
            symbol="META",
            price=100,
            quantity=10,
            target_allocation=target_allocation
        )

@pytest.mark.parametrize(
    "target_allocation",
    [
        Decimal("0"),
        Decimal("0.5"),
        Decimal("1")
    ]
)
def test_stock_accepts_valid_target_allocation(target_allocation):

    stock = Stock(
        symbol="META",
        price=100,
        quantity=10,
        target_allocation=target_allocation
    )

    assert stock.target_allocation == target_allocation

@pytest.mark.parametrize(
    "quantity",
    [-1, -0.5, float("nan"), float("inf"), float("-inf")]
)
def test_stock_rejects_invalid_quantity(quantity):

    with pytest.raises(ValueError):
        Stock("META", 100, quantity, 1)

@pytest.mark.parametrize(
    "quantity",
    [-1, -0.5, float("nan"), float("inf"), float("-inf")]
)
def test_buy_stock_rejects_invalid_quantity(quantity):

    stock = Stock("META", 100, 10, 1)

    with pytest.raises(ValueError):
        stock.buy_stock(quantity)

    assert stock.quantity == Decimal("10")

@pytest.mark.parametrize(
    "quantity",
    [-1, -0.5, float("nan"), float("inf"), float("-inf")]
)
def test_sell_stock_rejects_invalid_quantity(quantity):

    stock = Stock("META", 100, 10, 1)

    with pytest.raises(ValueError):
        stock.sell_stock(quantity)

    assert stock.quantity == Decimal("10")

def test_stock_accepts_zero_quantity():

    stock = Stock("META", 100, 0, 1)

    assert stock.quantity == Decimal("0")
    assert stock.market_value == Decimal("0")
