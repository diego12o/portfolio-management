# Portfolio Management

## Statement

Build a portfolio management module that:

- Maintains a collection of stocks.
- Stores a target allocation for each stock.
- Calculates portfolio rebalance recommendations.
- Indicates which stocks should be bought or sold to achieve the target allocation.

## Context

Based on the feedback received during a previous recruitment process, the following improvements were made:

- Use of `Decimal` to avoid precision issues associated with `float`.
- Addition of validation rules for stock prices and target allocations.
- Inclusion of the number of shares to buy or sell in each recommendation, in addition to the monetary amount.
- Explicit support for fractional shares.
- Validation of sell operations that exceed the number of available shares.
- Addition of new unit tests to cover the changes and various edge cases.

The original repository and its commit history were preserved to reflect the evolution of the solution.

## Requirements

- Python 3.12+
- Poetry

## Installation

```bash
poetry install --no-root
```

## Running Tests

```bash
poetry run pytest
```

## Usage Example

```python
from solution.classes.stock import Stock
from solution.classes.portfolio import Portfolio

portfolio = Portfolio(
    stocks=[
        Stock("META", 100, 10, 0.4),
        Stock("AAPL", 200, 5, 0.6)
    ]
)

recommendations = portfolio.rebalance()

for recommendation in recommendations:
    print(
        recommendation.action.name,
        recommendation.symbol,
        recommendation.quantity,
        recommendation.amount
    )
```

The portfolio has a total value of 2000, with an initial allocation of 50% for each stock.

To achieve the target allocation, the following recommendations are generated:

| Action | Symbol | Quantity | Amount |
|---|---|---:|---:|
| SELL | META | 2 | 200 |
| BUY | AAPL | 1 | 200 |

### Updating a Stock Price

```python
meta = portfolio.search_stock("META")

if meta:
    meta.current_price(120)
```

The portfolio value and subsequent rebalance recommendations will automatically use the updated stock price.

## Assumptions

- All stocks are valued in the same currency.
- A stock with zero shares can be part of the target allocation.
- A target allocation of zero represents the intention to fully liquidate a position.
- Rebalancing uses the currently invested capital.
- Transaction fees, taxes, and currency conversions are not considered.
- Rebalancing generates recommendations without modifying existing stock positions.

## Design Decisions

- A single collection of `Stock` objects is maintained, with the target allocation stored as an attribute of each stock. An additional class or collection was not considered necessary, since both the current and target allocations refer to the same stocks under the assumptions of this exercise. If both collections needed to be managed independently, this decision could be reconsidered while reusing the `Stock` class.

- The sum of all target allocations must be exactly 1. Even when using `Decimal`, this comparison may reject approximate allocations. An alternative would be to introduce a tolerance, whose value and handling would depend on business rules. For this exercise, exact equality was chosen, since accepting differences is a business decision that requires defining how those differences should be managed.

- The module accepts `int`, `float`, and `Decimal` values, converting them internally using `Decimal(str(value))`. This simplifies the use of the module without requiring consumers to perform the conversions themselves.

- Both whole and fractional shares are supported to facilitate portfolio rebalancing. If only whole shares were allowed, an additional rounding strategy and a way to allocate the remaining capital would be required.

- No specific precision is defined for monetary amounts or share quantities. Calculations use the precision of the `Decimal` context, since rounding rules would depend on the currency, business requirements, and operational constraints.

- No minimum trade amount is enforced when generating recommendations, since this could introduce differences between total buy and sell amounts and cause deviations from the target allocation. Introducing such a restriction would depend on business rules, both to determine the minimum threshold and to define how the resulting differences should be handled.

- A `Recommendation` class is used to standardize the output of the `rebalance()` method, allowing other components to consume the results without depending on a specific presentation format.

- Methods for buying and selling shares were included even though the exercise only requires generating recommendations. These were considered natural behaviors of a stock position and allow recommendations to be applied in future extensions of the module.

- GitHub Actions was incorporated to automatically run unit tests on every push and pull request, making test results easier to review.

## Use of LLMs

ChatGPT was used as a supporting tool to analyze the feedback received, review the implementation, discuss design decisions, identify edge cases, and develop unit tests and documentation. It was also used to assist with writing in English.
