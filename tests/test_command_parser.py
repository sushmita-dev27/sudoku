from src.services.command_parser import CommandParser, CommandType


class TestCommandParser:

    def setup_method(self):
        self.parser = CommandParser()

    # --- Simple keywords ---

    def test_parse_hint(self):
        command = self.parser.parse("hint")
        assert command.type == CommandType.HINT

    def test_parse_hint_uppercase(self):
        command = self.parser.parse("HINT")
        assert command.type == CommandType.HINT

    def test_parse_check(self):
        command = self.parser.parse("check")
        assert command.type == CommandType.CHECK

    def test_parse_quit(self):
        command = self.parser.parse("quit")
        assert command.type == CommandType.QUIT

    def test_parse_exit_as_quit(self):
        command = self.parser.parse("exit")
        assert command.type == CommandType.QUIT

    def test_parse_q_as_quit(self):
        command = self.parser.parse("q")
        assert command.type == CommandType.QUIT

    # --- PLACE command ---

    def test_parse_place_number(self):
        command = self.parser.parse("A3 4")
        assert command.type == CommandType.PLACE
        assert command.row == 0
        assert command.col == 2
        assert command.value == 4

    def test_parse_place_lowercase(self):
        command = self.parser.parse("a3 4")
        assert command.type == CommandType.PLACE
        assert command.row == 0
        assert command.col == 2

    def test_parse_place_last_cell(self):
        command = self.parser.parse("I9 9")
        assert command.type == CommandType.PLACE
        assert command.row == 8
        assert command.col == 8
        assert command.value == 9

    # --- CLEAR command ---

    def test_parse_clear(self):
        command = self.parser.parse("C5 clear")
        assert command.type == CommandType.CLEAR
        assert command.row == 2
        assert command.col == 4

    def test_parse_clear_uppercase(self):
        command = self.parser.parse("C5 CLEAR")
        assert command.type == CommandType.CLEAR

    # --- INVALID commands ---

    def test_parse_empty_string(self):
        command = self.parser.parse("")
        assert command.type == CommandType.INVALID

    def test_parse_number_out_of_range_high(self):
        command = self.parser.parse("A3 15")
        assert command.type == CommandType.INVALID
        assert "1 and 9" in command.error_message

    def test_parse_number_out_of_range_low(self):
        command = self.parser.parse("A3 0")
        assert command.type == CommandType.INVALID
        assert "1 and 9" in command.error_message

    def test_parse_invalid_value(self):
        command = self.parser.parse("A3 X")
        assert command.type == CommandType.INVALID

    def test_parse_invalid_row(self):
        command = self.parser.parse("Z9 4")
        assert command.type == CommandType.INVALID

    def test_parse_missing_action(self):
        command = self.parser.parse("A3")
        assert command.type == CommandType.INVALID

    def test_parse_extra_spaces(self):
        command = self.parser.parse("  A3   4  ")
        assert command.type == CommandType.PLACE
        assert command.value == 4