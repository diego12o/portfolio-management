import pytest
from decimal import Decimal

from solution.classes.portfolio import Portfolio
from solution.classes.stock import Stock
from solution.classes.recommendation import Action


def test_empty_portfolio_is_invalid():

    with pytest.raises(ValueError):
        Portfolio(stocks=[])


def test_single_stock_with_100_percent_allocation():

    portfolio = Portfolio(
        stocks=[
            Stock(
                symbol="META",
                price=100,
                quantity=10,
                target_allocation=1.0
            )
        ]
    )

    recommendations = portfolio.rebalance()

    assert recommendations == []


def test_total_value_with_multiple_stocks():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.3),
            Stock("AAPL", 200, 5, 0.3),
            Stock("MSFT", 500, 2, 0.4)
        ]
    )

    assert portfolio.total_value() == Decimal("3000")


def test_search_stock_is_case_sensitive():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 1.0)
        ]
    )

    assert portfolio.search_stock("meta") is None


def test_search_stock_returns_same_instance():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 1.0)
        ]
    )

    stock = portfolio.search_stock("META")

    assert stock is portfolio.stocks[0]


def test_rebalance_generates_only_buy_recommendation():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 2, 0.8),   # 200
            Stock("AAPL", 100, 8, 0.2)    # 800
        ]
    )

    recommendations = portfolio.rebalance()

    buy_recommendations = [
        r for r in recommendations
        if r.action == Action.BUY
    ]

    assert len(buy_recommendations) == 1
    assert buy_recommendations[0].symbol == "META"


def test_rebalance_generates_only_sell_recommendation():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 8, 0.2),   # 800
            Stock("AAPL", 100, 2, 0.8)    # 200
        ]
    )

    recommendations = portfolio.rebalance()

    sell_recommendations = [
        r for r in recommendations
        if r.action == Action.SELL
    ]

    assert len(sell_recommendations) == 1
    assert sell_recommendations[0].symbol == "META"


def test_allocation_less_than_one_fails():

    with pytest.raises(ValueError):
        Portfolio(
            stocks=[
                Stock("META", 100, 10, 0.3),
                Stock("AAPL", 200, 5, 0.3)
            ]
        )


def test_allocation_greater_than_one_fails():

    with pytest.raises(ValueError):
        Portfolio(
            stocks=[
                Stock("META", 100, 10, 0.8),
                Stock("AAPL", 200, 5, 0.5)
            ]
        )


def test_updating_stock_affects_portfolio_value():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 1.0)
        ]
    )

    portfolio.stocks[0].current_price(200)

    assert portfolio.total_value() == Decimal("2000")

def test_total_value_with_decimal_prices():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 0.1, 1, 0.5),
            Stock("AAPL", 0.2, 1, 0.5)
        ]
    )

    total_value = portfolio.total_value()

    assert isinstance(total_value, Decimal)
    assert total_value == Decimal("0.3")

def test_allocation_with_decimal_weights():

    portfolio = Portfolio(
        stocks=[
            Stock(f"STOCK_{i}", 100, 1, 0.1)
            for i in range(10)
        ]
    )

    assert len(portfolio.stocks) == 10

def test_duplicate_stock_symbols_are_invalid():

    with pytest.raises(ValueError, match="Stock symbols must be unique"):
        Portfolio(
            stocks=[
                Stock("META", 100, 10, 0.4),
                Stock("META", 100, 5, 0.6)
            ]
        )

def test_rebalance_with_decimal_amounts():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 0.1, 1, 0.5),
            Stock("AAPL", 0.2, 1, 0.5)
        ]
    )

    recommendations = portfolio.rebalance()

    meta = next(r for r in recommendations if r.symbol == "META")
    aapl = next(r for r in recommendations if r.symbol == "AAPL")

    assert isinstance(meta.amount, Decimal)
    assert isinstance(aapl.amount, Decimal)

    assert meta.action == Action.BUY
    assert meta.amount == Decimal("0.05")

    assert aapl.action == Action.SELL
    assert aapl.amount == Decimal("0.05")

def test_approximate_allocation_is_invalid():

    with pytest.raises(ValueError):
        Portfolio(
            stocks=[
                Stock("META", 100, 10, 0.3333333),
                Stock("AAPL", 100, 10, 0.3333333),
                Stock("MSFT", 100, 10, 0.3333333)
            ]
        )

def test_rebalance_with_zero_target_allocation():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0),
            Stock("AAPL", 200, 5, 1)
        ]
    )

    recommendations = portfolio.rebalance()

    meta = next(r for r in recommendations if r.symbol == "META")

    assert meta.action == Action.SELL
    assert meta.amount == Decimal("1000")

def test_rebalance_recommendation_amount_and_quantity():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.4),
            Stock("AAPL", 200, 5, 0.6)
        ]
    )

    recommendations = portfolio.rebalance()

    meta = next(
        r for r in recommendations
        if r.symbol == "META"
    )

    aapl = next(
        r for r in recommendations
        if r.symbol == "AAPL"
    )

    assert len(recommendations) == 2

    assert meta.action == Action.SELL
    assert meta.amount == Decimal("200")
    assert meta.quantity == Decimal("2")

    assert aapl.action == Action.BUY
    assert aapl.amount == Decimal("200")
    assert aapl.quantity == Decimal("1")

def test_rebalance_with_fractional_shares():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 1, 0.25),
            Stock("AAPL", 200, 0.5, 0.75)
        ]
    )

    recommendations = portfolio.rebalance()

    meta = next(r for r in recommendations if r.symbol == "META")
    aapl = next(r for r in recommendations if r.symbol == "AAPL")

    assert meta.action == Action.SELL
    assert isinstance(meta.quantity, Decimal)
    assert meta.quantity == Decimal("0.5")
    assert meta.amount == Decimal("50")

    assert aapl.action == Action.BUY
    assert isinstance(aapl.quantity, Decimal)
    assert aapl.quantity == Decimal("0.25")
    assert aapl.amount == Decimal("50")

def test_balanced_portfolio_returns_no_recommendations():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 4, 0.4),
            Stock("AAPL", 200, 3, 0.6)
        ]
    )

    assert portfolio.rebalance() == []

def test_zero_value_portfolio_returns_no_recommendations():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 0, 0.4),
            Stock("AAPL", 200, 0, 0.6)
        ]
    )

    assert portfolio.rebalance() == []

def test_rebalance_with_zero_initial_quantity():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.4),
            Stock("AAPL", 200, 0, 0.6)
        ]
    )

    recommendations = portfolio.rebalance()

    aapl = next(r for r in recommendations if r.symbol == "AAPL")

    assert aapl.action == Action.BUY
    assert aapl.quantity == Decimal("3")
    assert aapl.amount == Decimal("600")

def test_rebalance_reflects_updated_stock_price():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.5),
            Stock("AAPL", 200, 5, 0.5)
        ]
    )

    assert portfolio.rebalance() == []

    portfolio.stocks[0].current_price(200)

    recommendations = portfolio.rebalance()

    meta = next(r for r in recommendations if r.symbol == "META")
    aapl = next(r for r in recommendations if r.symbol == "AAPL")

    assert meta.action == Action.SELL
    assert meta.quantity == Decimal("2.5")
    assert meta.amount == Decimal("500")

    assert aapl.action == Action.BUY
    assert aapl.quantity == Decimal("2.5")
    assert aapl.amount == Decimal("500")

def test_rebalance_does_not_modify_portfolio():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.4),
            Stock("AAPL", 200, 5, 0.6)
        ]
    )

    portfolio.rebalance()

    assert portfolio.stocks[0].quantity == Decimal("10")
    assert portfolio.stocks[1].quantity == Decimal("5")
    assert portfolio.total_value() == Decimal("2000")

def test_applying_recommendations_achieves_target_allocation():

    portfolio = Portfolio(
        stocks=[
            Stock("META", 100, 10, 0.2),
            Stock("AAPL", 200, 5, 0.3),
            Stock("MSFT", 500, 2, 0.5)
        ]
    )

    initial_value = portfolio.total_value()
    recommendations = portfolio.rebalance()

    for recommendation in recommendations:
        stock = portfolio.search_stock(recommendation.symbol)

        if recommendation.action == Action.BUY:
            stock.buy_stock(recommendation.quantity)
        else:
            stock.sell_stock(recommendation.quantity)

    assert portfolio.total_value() == initial_value

    for stock in portfolio.stocks:
        assert stock.market_value / initial_value == stock.target_allocation

    assert portfolio.rebalance() == []

