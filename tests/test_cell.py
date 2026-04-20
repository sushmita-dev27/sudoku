import pytest
from src.models.cell import Cell


class TestCell:

    # --- Basic creation ---

    def test_cell_default_is_empty(self):
        cell = Cell()
        assert cell.is_empty() is True

    def test_cell_default_value_is_zero(self):
        cell = Cell()
        assert cell.value == 0

    def test_cell_created_with_value(self):
        cell = Cell(value=5)
        assert cell.value == 5

    def test_cell_is_not_empty_when_has_value(self):
        cell = Cell(value=5)
        assert cell.is_empty() is False

    # --- Pre-filled flag ---

    def test_cell_not_pre_filled_by_default(self):
        cell = Cell()
        assert cell.is_pre_filled is False

    def test_cell_marked_as_pre_filled(self):
        cell = Cell(value=7, is_pre_filled=True)
        assert cell.is_pre_filled is True

    # --- set_value ---

    def test_set_value_on_empty_cell(self):
        cell = Cell()
        cell.set_value(4)
        assert cell.value == 4

    def test_set_value_raises_if_pre_filled(self):
        cell = Cell(value=5, is_pre_filled=True)
        with pytest.raises(ValueError):
            cell.set_value(3)

    # --- clear ---

    def test_clear_empty_cell(self):
        cell = Cell(value=4)
        cell.clear()
        assert cell.is_empty() is True

    def test_clear_raises_if_pre_filled(self):
        cell = Cell(value=5, is_pre_filled=True)
        with pytest.raises(ValueError):
            cell.clear()
