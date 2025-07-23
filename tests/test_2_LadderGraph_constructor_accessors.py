import unittest
from copy import deepcopy

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)
LadderGraph = None
if not LadderGraph:
     from LadderGraph import LadderGraph as LadderGraph

from valid_ladders_word_list import get_valid_word_list

class TestLetterMasks(unittest.TestCase):
    @classmethod
    def setUpClass(self):
        self.words_3 = [w for w in get_valid_word_list() if len(w) == 3] 
        self.words_4 = [w for w in get_valid_word_list() if len(w) == 4]
        self.words_5 = [w for w in get_valid_word_list() if len(w) == 5]
        self.letter_graph_3 = LadderGraph(3, self.words_3)
        self.letter_graph_4 = LadderGraph(4, self.words_4)
        self.letter_graph_5 = LadderGraph(5, self.words_5)
        self.original_adj_list3 = deepcopy(self.letter_graph_3.adjacency_list)
        self.original_adj_list4 = deepcopy(self.letter_graph_4.adjacency_list)
        self.original_adj_list5 = deepcopy(self.letter_graph_5.adjacency_list)
        
    def mutation_check(self):
        self.assertEqual(self.letter_graph_3.adjacency_list, self.original_adj_list3, f"looks like you're mutating your adjacency list!!!")
        self.assertEqual(self.letter_graph_4.adjacency_list, self.original_adj_list4, f"looks like you're mutating your adjacency list!!!")
        self.assertEqual(self.letter_graph_5.adjacency_list, self.original_adj_list5, f"looks like you're mutating your adjacency list!!!")

    def test_0(self):
        """LadderGraph- __init__, is_valid_word, is_valid_ladder, get_rung_length, hamming_distance- Data Types"""
        actual = self.letter_graph_3.is_valid_word("cat")
        self.assertIsInstance(actual, bool, "is_valid_word should return a str")

        ladder = ('zoo', 'coo', 'cot', 'cat')
        actual = self.letter_graph_3.get_rung_length(ladder)
        self.assertIsInstance(actual, int, "get_rung_length should return an int")

        actual = self.letter_graph_3.is_valid_ladder(ladder)
        self.assertIsInstance(actual, bool, "is_valid_ladder should return a bool for a valid ladder")
        ladder = ('zoo', 'bet', 'cot', 'cat')
        actual = self.letter_graph_3.is_valid_ladder(ladder)
        self.assertIsInstance(actual, bool, "is_valid_ladder should return a bool for an invalid ladder")
       
        w1 = "melt"
        w2 = "poll"
        actual = self.letter_graph_4.hamming_distance(w1, w2)
        self.assertIsInstance(actual, int)
    
    def test_1(self):
        """is_valid_word- 3 letters"""
        valid_words = ["cat", "Cat", "CAT"]
        for word in valid_words:
            actual = self.letter_graph_3.is_valid_word(word)
            self.assertTrue(actual, f"{word} is a valid word")
        
        invalid_words = ["zZz", "hate", ""]
        for word in invalid_words:
            actual = self.letter_graph_3.is_valid_word(word)
            self.assertFalse(actual, f"{word} is an invalid word")
        self.mutation_check()
    
    def test_2(self):
        """is_valid_word- 4 letters"""
        valid_words = ["cake", "Cake", "CAKE"]
        for word in valid_words:
            actual = self.letter_graph_4.is_valid_word(word)
            self.assertTrue(actual, f"{word} is a valid word")
        
        invalid_words = ["hello", "ZXZZ", ""]
        for word in invalid_words:
            actual = self.letter_graph_4.is_valid_word(word)
            self.assertFalse(actual, f"{word} is an invalid word")
        self.mutation_check()

    def test_3(self):
        """is_valid_ladder- valid ladders of different lengths/capitalizations, same word pair"""
        valid_ladders = [('zoo', 'coo', 'cot', 'cat'),('zoo', 'coo', 'cox', 'cot', 'cat'), ('ZOO', 'cOo', 'Cot', 'cat')]
        for ladder in valid_ladders:
            actual = self.letter_graph_3.is_valid_ladder(ladder)
            self.assertTrue(actual, f"{ladder} is a valid ladder")
        self.mutation_check()

    def test_4(self):
        """is_valid_ladder- invalid ladders"""
        invalid_ladders = [('cat',), ('zoo', 'coo', 'cat'),('zoo', 'coo', 'ccv', 'cot', 'cat')]
        for ladder in invalid_ladders:
            actual = self.letter_graph_3.is_valid_ladder(ladder)
            self.assertFalse(actual, f"{ladder} is not a valid ladder")
        self.mutation_check()

    def test_5(self):
        """is_valid_ladder- 0 rungs"""
        ladder = ("cat", "hat")
        actual = self.letter_graph_3.is_valid_ladder(ladder)
        self.assertTrue(actual, f"{ladder} is a valid ladder")
        self.mutation_check()
        
    def test_6(self):
        """get_rung_length- 0"""
        ladder = ("cake", "cape")
        actual = self.letter_graph_4.get_rung_length(ladder)
        self.assertEqual(actual, 0, f"{ladder} has a rung length of 0")
        self.mutation_check()

    def test_7(self):
        """get_rung_length- Invalid ladder"""
        ladder = ('pike', 'pipe', 'pope', "pack")
        actual = self.letter_graph_4.get_rung_length(ladder)
        self.assertEqual(actual, -1, f"{ladder} has a rung length of -1")
        self.mutation_check()

    def test_8(self):
        """get_rung_length- 1"""
        ladder = ('pit', 'pat', 'cat')
        actual = self.letter_graph_3.get_rung_length(ladder)
        self.assertEqual(actual, 1, f"{ladder} has a rung length of 1")
        self.mutation_check()

    def test_9(self):
        """get_rung_length- 5"""
        ladder = ('pike', 'pipe', 'pope', "pole", "hole", "mole", "molt")
        actual = self.letter_graph_4.get_rung_length(ladder)
        self.assertEqual(actual, 5, f"{ladder} has a rung length of 5")
        self.mutation_check()

    def test_10(self):
        """__hamming_distance - 1"""
        expected = 1
        w1 = "cat"
        w2 = "hat"
        actual = self.letter_graph_3.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "hold"
        w2 = "hole"
        actual = self.letter_graph_4.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "pitch"
        w2 = "patch"
        actual = self.letter_graph_5.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        self.mutation_check()

    def test_11(self):
        """__hamming_distance - 0"""
        expected = 0
        w1 = "hat"
        w2 = "hat"
        actual = self.letter_graph_3.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "hold"
        w2 = "hold"
        actual = self.letter_graph_4.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "pitch"
        w2 = "pitch"
        actual = self.letter_graph_5.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        self.mutation_check()

    def test_12(self):
        """__hamming_distance - >= 2"""
        expected = 3
        w1 = "cat"
        w2 = "are"
        actual = self.letter_graph_3.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "melt"
        w2 = "poll"
        actual = self.letter_graph_4.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = "match"
        w2 = "punch"
        actual = self.letter_graph_5.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        self.mutation_check()

    def test_13(self):
        """__hamming_distance - empty strings"""
        expected = 0
        w1 = ""
        w2 = ""
        actual = self.letter_graph_3.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = ""
        w2 = ""
        actual = self.letter_graph_4.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        w1 = ""
        w2 = ""
        actual = self.letter_graph_5.hamming_distance(w1, w2)
        self.assertEqual(actual, expected, f"{w1} and {w2} have a hamming distance of {expected}")
        self.mutation_check()
  
if __name__ == "__main__":
    unittest.main(verbosity=2)