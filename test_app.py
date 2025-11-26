import unittest
from unittest.mock import patch
from io import StringIO
import app

class TestNumberGuessingGame(unittest.TestCase):

    @patch('random.randint')
    @patch('builtins.input')
    def test_correct_guess(self, mock_input, mock_randint):
        # Set up the mock return values
        mock_randint.return_value = 5
        mock_input.return_value = '5'

        # Redirect stdout to capture the print statements
        with patch('sys.stdout', new=StringIO()) as fake_out:
            app.start_game()
            # Check if the success message is in the output
            self.assertIn("You got it! The number was 5", fake_out.getvalue())

    @patch('random.randint')
    @patch('builtins.input', side_effect=['3', '5'])
    def test_low_guess(self, mock_input, mock_randint):
        # Set up the mock return values
        mock_randint.return_value = 5

        # Redirect stdout to capture the print statements
        with patch('sys.stdout', new=StringIO()) as fake_out:
            app.start_game()
            # Check if the "Too low!" message is in the output
            self.assertIn("Too low!", fake_out.getvalue())
            # Check that the game continued and the success message is also present
            self.assertIn("You got it! The number was 5", fake_out.getvalue())

    @patch('random.randint')
    @patch('builtins.input', side_effect=['8', '5'])
    def test_high_guess(self, mock_input, mock_randint):
        # Set up the mock return values
        mock_randint.return_value = 5

        # Redirect stdout to capture the print statements
        with patch('sys.stdout', new=StringIO()) as fake_out:
            app.start_game()
            # Check if the "Too high!" message is in the output
            self.assertIn("Too high!", fake_out.getvalue())
            # Check that the game continued and the success message is also present
            self.assertIn("You got it! The number was 5", fake_out.getvalue())

    @patch('random.randint')
    @patch('builtins.input', side_effect=['abc', '5'])
    def test_invalid_input(self, mock_input, mock_randint):
        # Set up the mock return values
        mock_randint.return_value = 5

        # Redirect stdout to capture the print statements
        with patch('sys.stdout', new=StringIO()) as fake_out:
            app.start_game()
            # Check if the invalid input message is in the output
            self.assertIn("Invalid input. Please enter a whole number.", fake_out.getvalue())
            # Check that the game continued and the success message is also present
            self.assertIn("You got it! The number was 5", fake_out.getvalue())

if __name__ == '__main__':
    unittest.main()
