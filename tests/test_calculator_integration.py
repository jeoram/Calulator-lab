"""
Integration tests for calculator application
"""
import pytest
from unittest.mock import patch
from src.calculator import (
    get_numbers,
    get_choice,
    perform_operation,
    display_menu
)


class TestGetNumbers:
    """Test number input function"""
    
    @patch('builtins.input', side_effect=['5', '3'])
    def test_get_numbers_valid(self, mock_input):
        num1, num2 = get_numbers()
        assert num1 == 5.0
        assert num2 == 3.0
    
    @patch('builtins.input', side_effect=['10.5', '2.5'])
    def test_get_numbers_floats(self, mock_input):
        num1, num2 = get_numbers()
        assert num1 == 10.5
        assert num2 == 2.5
    
    @patch('builtins.input', side_effect=['abc'])
    def test_get_numbers_invalid(self, mock_input):
        with pytest.raises(ValueError):
            get_numbers()


class TestGetChoice:
    """Test menu choice function"""
    
    @patch('builtins.input', return_value='1')
    def test_get_choice_valid(self, mock_input):
        assert get_choice() == 1
    
    @patch('builtins.input', return_value='4')
    def test_get_choice_valid_four(self, mock_input):
        assert get_choice() == 4
    
    @patch('builtins.input', return_value='5')
    def test_get_choice_out_of_range(self, mock_input):
        with pytest.raises(ValueError):
            get_choice()
    
    @patch('builtins.input', return_value='0')
    def test_get_choice_zero(self, mock_input):
        with pytest.raises(ValueError):
            get_choice()
    
    @patch('builtins.input', return_value='abc')
    def test_get_choice_invalid(self, mock_input):
        with pytest.raises(ValueError):
            get_choice()


class TestPerformOperation:
    """Test operation execution"""
    
    def test_perform_addition(self):
        result = perform_operation(1, 5, 3)
        assert result == 8
    
    def test_perform_subtraction(self):
        result = perform_operation(2, 10, 4)
        assert result == 6
    
    def test_perform_multiplication(self):
        result = perform_operation(3, 6, 7)
        assert result == 42
    
    def test_perform_division(self):
        result = perform_operation(4, 15, 3)
        assert result == 5
    
    def test_perform_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            perform_operation(4, 10, 0)


class TestDisplayMenu:
    """Test menu display"""
    
    @patch('builtins.print')
    def test_display_menu(self, mock_print):
        display_menu()
        assert mock_print.call_count >= 5


class TestEndToEnd:
    """End-to-end integration tests"""
    
    @patch('builtins.input', side_effect=['1', '10', '5', 'n'])
    @patch('builtins.print')
    def test_calculator_addition_flow(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        # Verify the calculator ran without errors
        assert mock_input.call_count == 4
    
    @patch('builtins.input', side_effect=['2', '20', '8', 'n'])
    @patch('builtins.print')
    def test_calculator_subtraction_flow(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        assert mock_input.call_count == 4
    
    @patch('builtins.input', side_effect=['3', '4', '5', 'n'])
    @patch('builtins.print')
    def test_calculator_multiplication_flow(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        assert mock_input.call_count == 4
    
    @patch('builtins.input', side_effect=['4', '20', '4', 'n'])
    @patch('builtins.print')
    def test_calculator_division_flow(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        assert mock_input.call_count == 4
    
    @patch('builtins.input', side_effect=['4', '10', '0', 'n'])
    @patch('builtins.print')
    def test_calculator_division_by_zero_handling(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        # Should handle error gracefully
        assert mock_input.call_count == 4
    
    @patch('builtins.input', side_effect=['5', '1', '10', '5', 'n'])
    @patch('builtins.print')
    def test_calculator_invalid_choice_recovery(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        # Should recover from invalid choice
        assert mock_input.call_count == 5
    
    @patch('builtins.input', side_effect=['1', '10', '5', 'y', '2', '20', '5', 'n'])
    @patch('builtins.print')
    def test_calculator_multiple_operations(self, mock_print, mock_input):
        from src.calculator import run_calculator
        run_calculator()
        # Should handle multiple operations
        assert mock_input.call_count == 8