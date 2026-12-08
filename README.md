# Python Betting App

[![tests](https://github.com/eliasdphiri/Python-Betting_App/actions/workflows/tests.yml/badge.svg)](https://github.com/eliasdphiri/Python-Betting_App/actions/workflows/tests.yml)

A text-based slot machine written in plain Python. No third-party packages.

## How It Works

| Step | What happens |
| --- | --- |
| Deposit | You enter a starting balance in whole dollars. |
| Lines | You choose how many of the 3 rows to bet on. |
| Bet | You choose a bet per line, from $1 to $100, limited by your balance. |
| Spin | Three reels are drawn. A line wins when all three columns match on it. |
| Payout | A winning line pays the bet times the symbol value. |

| Symbol | Count per reel | Payout multiplier |
| --- | --- | --- |
| A | 2 | 5 |
| B | 4 | 4 |
| C | 6 | 3 |
| D | 8 | 2 |

The game ends when you press `q` or run out of money.

## Run

```bash
python main.py
```

## Test

```bash
python -m unittest
```

Requires Python 3.8 or newer.

## License

MIT. See [LICENSE](LICENSE).
