import unittest
from collections import Counter
from unittest import mock

import main


class CheckWinningsTests(unittest.TestCase):
    def test_all_lines_win(self):
        columns = [["A", "B", "C"], ["A", "B", "C"], ["A", "B", "C"]]
        winnings, lines = main.check_winnings(columns, 3, 10, main.symbol_values)
        self.assertEqual(winnings, (5 + 4 + 3) * 10)
        self.assertEqual(lines, [1, 2, 3])

    def test_only_lines_bet_on_are_checked(self):
        columns = [["D", "A", "A"], ["C", "A", "A"], ["D", "A", "A"]]
        winnings, lines = main.check_winnings(columns, 1, 10, main.symbol_values)
        self.assertEqual((winnings, lines), (0, []))

    def test_single_winning_line(self):
        columns = [["D", "A", "B"], ["D", "B", "C"], ["D", "C", "A"]]
        winnings, lines = main.check_winnings(columns, 3, 7, main.symbol_values)
        self.assertEqual((winnings, lines), (2 * 7, [1]))


class SpinTests(unittest.TestCase):
    def test_shape_and_symbol_limits(self):
        for _ in range(200):
            columns = main.get_slot_machine_spin(main.ROWS, main.COLS, main.symbol_count)
            self.assertEqual(len(columns), main.COLS)
            for column in columns:
                self.assertEqual(len(column), main.ROWS)
                for symbol, seen in Counter(column).items():
                    self.assertLessEqual(seen, main.symbol_count[symbol])

    def test_round_never_costs_more_than_the_balance(self):
        # Balance of 2: ask for 3 lines (refused), then 2 lines at $1 each.
        answers = iter(["3", "2", "5", "1"])
        with mock.patch("builtins.input", lambda _prompt="": next(answers)):
            with mock.patch("builtins.print"):
                change = main.spin(2)
        self.assertGreaterEqual(change, -2)

    def test_game_ends_when_the_balance_is_gone(self):
        losing_spin = [["A", "B", "C"], ["B", "C", "D"], ["C", "D", "A"]]
        answers = iter(["1", "", "1", "1"])
        with mock.patch("builtins.input", lambda _prompt="": next(answers)):
            with mock.patch.object(main, "get_slot_machine_spin", return_value=losing_spin):
                with mock.patch("builtins.print") as printed:
                    main.main()
        output = " ".join(str(call.args[0]) for call in printed.call_args_list if call.args)
        self.assertIn("You are out of money.", output)
        self.assertIn("You are left with $0.", output)


if __name__ == "__main__":
    unittest.main()
