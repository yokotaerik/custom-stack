import pytest
from unittest.mock import Mock, MagicMock, patch
from src.custom_stack_class import CustomStack
from src.number_asc_order import NumberAscOrder


class TestNumberAscOrder:

    def test_sort_with_six_numbers(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [27, 49, 3, 58, 15, 42]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [3, 15, 27, 42, 49, 58]
        assert len(result) == 6

    def test_sort_with_empty_stack(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.return_value = True
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == []
        assert len(result) == 0

    def test_sort_with_single_element(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, True]
        mock_stack.size.return_value = 1
        mock_stack.pop.return_value = 42
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [42]
        assert len(result) == 1

    def test_sort_with_duplicate_numbers(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [1, 5, 3, 10, 5, 10]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [1, 3, 5, 5, 10, 10]
        assert len(result) == 6

    def test_sort_with_floating_point_numbers(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, True]
        mock_stack.size.return_value = 5
        mock_stack.pop.side_effect = [4.3, 2.1, 5.8, 1.2, 3.5]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [1.2, 2.1, 3.5, 4.3, 5.8]
        assert len(result) == 5

    def test_sort_with_negative_numbers(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [-2, 3, 0, -15, 10, -5]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [-15, -5, -2, 0, 3, 10]
        assert len(result) == 6

    def test_sort_already_sorted(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [6, 5, 4, 3, 2, 1]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [1, 2, 3, 4, 5, 6]

    def test_sort_reverse_sorted(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [1, 2, 3, 4, 5, 6]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [1, 2, 3, 4, 5, 6]

    def test_sort_with_invalid_parameter(self):
        with pytest.raises(TypeError):
            NumberAscOrder.sort([1, 2, 3])
        
        with pytest.raises(TypeError):
            NumberAscOrder.sort("not a stack")
        
        with pytest.raises(TypeError):
            NumberAscOrder.sort(None)

    def test_sort_with_non_numeric_elements(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, True]
        mock_stack.size.return_value = 3
        mock_stack.pop.side_effect = [20, "text"]
        
        with pytest.raises(ValueError):
            NumberAscOrder.sort(mock_stack)

    def test_sort_with_mixed_int_float(self):
        mock_stack = Mock(spec=CustomStack)
        mock_stack.is_empty.side_effect = [False, False, False, False, False, False, False, True]
        mock_stack.size.return_value = 6
        mock_stack.pop.side_effect = [0.5, 4, 2.5, 5, 1.5, 3]
        
        result = NumberAscOrder.sort(mock_stack)
        
        assert result == [0.5, 1.5, 2.5, 3, 4, 5]
