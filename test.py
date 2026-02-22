import unittest
from unittest.mock import patch
import main

class TestLineIntersections(unittest.TestCase):

    # ==========================================
    # ТЕСТУВАННЯ МАТЕМАТИЧНОЇ ЛОГІКИ (ПЕРЕТИНИ)
    # ==========================================
    
    def test_intersection_single_point(self):
        """Тест: дві прямі перетинаються в одній точці."""
        # y - x = 0 (через точки 0,0 та 10,10) -> A=10, B=-10, C=0
        line1 = (10, -10, 0)
        # x/10 + y/10 = 1 -> 10x + 10y - 100 = 0 -> A=10, B=10, C=-100
        line2 = (10, 10, -100)
        
        result = main.get_intersection(line1, line2)
        self.assertEqual(result, (5.0, 5.0))

    def test_intersection_parallel(self):
        """Тест: дві прямі паралельні."""
        # x/10 + y/10 = 1 -> 10x + 10y - 100 = 0
        line1 = (10, 10, -100)
        # x/20 + y/20 = 1 -> 20x + 20y - 400 = 0
        line2 = (20, 20, -400)
        
        result = main.get_intersection(line1, line2)
        self.assertEqual(result, 'PARALLEL')

    def test_intersection_coincide(self):
        """Тест: дві прямі співпадають."""
        line1 = (10, 10, -100)
        line2 = (20, 20, -200) # Пропорційні коефіцієнти
        
        result = main.get_intersection(line1, line2)
        self.assertEqual(result, 'COINCIDE')

    # ==========================================
    # ТЕСТУВАННЯ ПРИПУСТИМИХ КЛАСІВ (6 тестів згідно завдання)
    # Діапазон: [-121; 121]
    # ==========================================

    @patch('builtins.input', side_effect=['-121'])
    def test_valid_1_left_boundary(self, mock_input):
        """а) 1) усіх прямих - ліва границя класу (-121)"""
        val = main.get_valid_input("Prompt: ")
        self.assertEqual(val, -121.0)

    @patch('builtins.input', side_effect=['121'])
    def test_valid_2_right_boundary(self, mock_input):
        """а) 2) усіх прямих - права границя класу (121)"""
        val = main.get_valid_input("Prompt: ")
        self.assertEqual(val, 121.0)

    @patch('builtins.input', side_effect=['10'])
    def test_valid_3_typical_value(self, mock_input):
        """а) 3) усіх прямих - типове значення ('середина') класу"""
        val = main.get_valid_input("Prompt: ")
        self.assertEqual(val, 10.0)

    @patch('builtins.input', side_effect=['-120', '10', '120'])
    def test_valid_4_mixed_boundaries(self, mock_input):
        """а) 4) перша найближча до лівої, друга типове, третя найближча до правої"""
        val1 = main.get_valid_input("P1: ")
        val2 = main.get_valid_input("P2: ")
        val3 = main.get_valid_input("P3: ")
        self.assertEqual(val1, -120.0)
        self.assertEqual(val2, 10.0)
        self.assertEqual(val3, 120.0)

    @patch('builtins.input', side_effect=['-120', '-119', '20'])
    def test_valid_5_two_left_one_typical(self, mock_input):
        """а) 5) дві найближчі до лівої, третя типове"""
        self.assertEqual(main.get_valid_input("P1: "), -120.0)
        self.assertEqual(main.get_valid_input("P2: "), -119.0)
        self.assertEqual(main.get_valid_input("P3: "), 20.0)

    @patch('builtins.input', side_effect=['120', '119', '30'])
    def test_valid_6_two_right_one_typical(self, mock_input):
        """а) 6) дві найближчі до правої, третя типове"""
        self.assertEqual(main.get_valid_input("P1: "), 120.0)
        self.assertEqual(main.get_valid_input("P2: "), 119.0)
        self.assertEqual(main.get_valid_input("P3: "), 30.0)

    # ==========================================
    # ТЕСТУВАННЯ НЕПРИПУСТИМИХ КЛАСІВ ТА ВИКЛЮЧЕНЬ (3 тести)
    # ==========================================

    @patch('builtins.input', side_effect=['-122', '0']) 
    def test_invalid_1_left_out_of_bounds(self, mock_input):
        """б) 1) ліва границя неприпустимого класу (-122)"""
        # Функція get_valid_input буде просити ввести знову, якщо помилка.
        # Ми даємо спочатку невірне '-122', а потім вірне '0', щоб зупинити цикл.
        val = main.get_valid_input("Prompt: ")
        self.assertEqual(val, 0.0) # Має прийняти лише друге значення

    @patch('builtins.input', side_effect=['122', '0'])
    def test_invalid_2_right_out_of_bounds(self, mock_input):
        """б) 2) права границя неприпустимого класу (122)"""
        val = main.get_valid_input("Prompt: ")
        self.assertEqual(val, 0.0)

    @patch('builtins.input', side_effect=['0', '5'])
    def test_invalid_3_zero_for_segments(self, mock_input):
        """б) 3) типове неприпустиме значення (a або b = 0)"""
        # Для параметрів a та b прямих 2 і 3 нуль заборонений
        val = main.get_valid_input("Prompt: ", forbid_zero=True)
        self.assertEqual(val, 5.0) # Прийме лише '5', відхиливши '0'

if __name__ == '__main__':
    unittest.main(verbosity=2)