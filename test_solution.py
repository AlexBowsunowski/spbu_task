import unittest
import os
import tempfile
from solution import LinkedList, read_numbers_from_file, check_symmetry


class TestLinkedList(unittest.TestCase):
    
    def test_empty_list_is_symmetric(self):
        """Пустой список считается симметричным."""
        lst = LinkedList()
        self.assertTrue(lst.is_symmetric())
    
    def test_single_element_is_symmetric(self):
        """Список с одним элементом симметричен."""
        lst = LinkedList()
        lst.append(1)
        self.assertTrue(lst.is_symmetric())
    
    def test_symmetric_two_elements(self):
        """Список [1, 1] симметричен."""
        lst = LinkedList()
        lst.append(1)
        lst.append(1)
        self.assertTrue(lst.is_symmetric())
    
    def test_non_symmetric_two_elements(self):
        """Список [1, 2] не симметричен."""
        lst = LinkedList()
        lst.append(1)
        lst.append(2)
        self.assertFalse(lst.is_symmetric())
    
    def test_symmetric_odd_length(self):
        """Список [1, 2, 3, 2, 1] симметричен."""
        lst = LinkedList()
        for num in [1, 2, 3, 2, 1]:
            lst.append(num)
        self.assertTrue(lst.is_symmetric())
    
    def test_symmetric_even_length(self):
        """Список [1, 2, 2, 1] симметричен."""
        lst = LinkedList()
        for num in [1, 2, 2, 1]:
            lst.append(num)
        self.assertTrue(lst.is_symmetric())
    
    def test_non_symmetric_odd_length(self):
        """Список [1, 2, 3, 4, 5, 2, 1] не симметричен."""
        lst = LinkedList()
        for num in [1, 2, 3, 4, 5, 2, 1]:
            lst.append(num)
        self.assertFalse(lst.is_symmetric())
    
    def test_non_symmetric_even_length(self):
        """Список [1, 2, 3, 4, 2, 1] не симметричен."""
        lst = LinkedList()
        for num in [1, 2, 3, 4, 2, 1]:
            lst.append(num)
        self.assertFalse(lst.is_symmetric())
    
    def test_large_symmetric_list(self):
        """Большой симметричный список."""
        lst = LinkedList()
        numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        for num in numbers:
            lst.append(num)
        self.assertTrue(lst.is_symmetric())
    
    def test_all_same_elements(self):
        """Список из одинаковых элементов симметричен."""
        lst = LinkedList()
        for _ in range(5):
            lst.append(7)
        self.assertTrue(lst.is_symmetric())
    
    def test_append_and_size(self):
        """Проверка добавления элементов и размера."""
        lst = LinkedList()
        self.assertEqual(lst.size, 0)
        
        lst.append(1)
        self.assertEqual(lst.size, 1)
        
        lst.append(2)
        self.assertEqual(lst.size, 2)
        
        lst.append(3)
        self.assertEqual(lst.size, 3)




class TestExamples(unittest.TestCase):
    
    def test_example_symmetric(self):
        """Пример: список 1 2 3 2 1 симметричен."""
        lst = LinkedList()
        for num in [1, 2, 3, 2, 1]:
            lst.append(num)
        self.assertTrue(lst.is_symmetric())
    
    def test_example_non_symmetric(self):
        """Пример: список 1 2 3 45 2 1 не симметричен."""
        lst = LinkedList()
        for num in [1, 2, 3, 45, 2, 1]:
            lst.append(num)
        self.assertFalse(lst.is_symmetric())


if __name__ == "__main__":
    unittest.main(verbosity=2)
