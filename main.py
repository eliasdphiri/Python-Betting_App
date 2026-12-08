"""A text-based slot machine.

Deposit a balance, choose how many lines to bet on and how much to bet per
line, then spin. A line wins when every column shows the same symbol on it.
"""
import random

MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

# How many of each symbol sit on a reel. Rarer symbols pay more.
symbol_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8,
}

# Payout multiplier for a winning line of each symbol.
symbol_values = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
}


def check_winnings(columns, lines, bet, values):
    """Return the total winnings and the list of winning line numbers."""
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines


def get_slot_machine_spin(rows, cols, symbols):
    """Spin the reels: each column draws rows symbols without replacement."""
    all_symbols = []
    for symbol, count in symbols.items():
        for _ in range(count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)

    return columns


def print_slot_machine(columns):
    for row in range(len(columns[0])):
        print(" | ".join(column[row] for column in columns))


def deposit():
    while True:
        amount = input("How much would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            print("Amount must be greater than $0.")
        else:
            print("Please enter a whole number.")
    return amount


def get_number_of_lines(max_lines=MAX_LINES):
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{max_lines}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= max_lines:
                break
            print(f"Number of lines must be between 1 and {max_lines}.")
        else:
            print("Please enter a whole number.")
    return lines


def get_bet(max_bet=MAX_BET):
    while True:
        amount = input("How much would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= max_bet:
                break
            print(f"Amount must be between ${MIN_BET} and ${max_bet}.")
        else:
            print("Please enter a whole number.")
    return amount


def spin(balance):
    """Play one round and return the change in balance."""
    # Never offer more lines or a bigger bet than the balance can cover.
    affordable_lines = min(MAX_LINES, balance // MIN_BET)
    lines = get_number_of_lines(affordable_lines)
    while True:
        bet = get_bet(min(MAX_BET, balance // lines))
        total_bet = bet * lines
        if total_bet > balance:
            print(
                "You do not have enough money in your wallet to bet that amount. "
                f"Your current balance is ${balance}. Try again with a smaller amount."
            )
        else:
            break
    print(f"You are betting ${bet} on {lines} line(s). Your total bet is ${total_bet}.")

    slots = get_slot_machine_spin(ROWS, COLS, symbol_count)

    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_values)
    print(f"You won ${winnings}.")
    if winning_lines:
        print("You won on line(s):", *winning_lines)
    return winnings - total_bet


def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        if balance < MIN_BET:
            print("You are out of money.")
            break
        answer = input("Press Enter to play (q to quit).")
        if answer.strip().lower() == "q":
            break
        balance += spin(balance)

    print(f"You are left with ${balance}.")


if __name__ == "__main__":
    main()
