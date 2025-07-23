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
from word_ladder_test_data import get_word_ladder_test_data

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
        """LadderGraph- build_adj_list - Data Types"""
        word_list=["hit","pit","eat","fat","cat","hat","pot"]
        actual = self.letter_graph_3.build_adj_list(word_list)
        self.assertIsInstance(actual, dict)
        for key in actual.keys():
            self.assertIsInstance(key, str)
            self.assertIsInstance(actual[key], set)
            for word in actual[key]:
                self.assertIsInstance(word, str)  
        self.mutation_check()

       
    def test_1(self):
        """build_adj_list - empty list"""
        word_list=[]
        expected = dict()
        actual = self.letter_graph_3.build_adj_list(word_list)
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")

        actual = self.letter_graph_4.build_adj_list(word_list)
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")

        actual = self.letter_graph_5.build_adj_list(word_list)
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")
        self.mutation_check()

    def test_2(self):
        """build_adj_list - tiny_dictionary"""
        word_list=["hat","pat","eat"]
        actual = self.letter_graph_3.build_adj_list(word_list)
        expected =  {'hat': {'eat', 'pat'}, 'pat': {'eat', 'hat'}, 'eat': {'pat', 'hat'}}
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")
        self.mutation_check()

    def test_3(self):
        """build_adj_list - small_dictionary"""
        word_list=["hit","pit","eat","fat","cat","hat","pot"]
        actual = self.letter_graph_3.build_adj_list(word_list)
        expected =  {'hit': {'hat', 'pit'}, 'pit': {'hit', 'pot'}, 'eat': {'hat', 'fat', 'cat'}, 'fat': {'hat', 'eat', 'cat'}, 'cat': {'hat', 'fat', 'eat'}, 'hat': {'fat', 'hit', 'eat', 'cat'}, 'pot': {'pit'}}
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")

        word_list=["foul","fool","cool","pool","poll","pole","pope","pale","sale", "sage", "page", "pall", "fall", "fail", "foil"]
        actual = self.letter_graph_4.build_adj_list(word_list)
        expected =  {'foul': {'foil', 'fool'}, 'fool': {'foul', 'pool', 'foil', 'cool'}, 'cool': {'pool', 'fool'}, 'pool': {'cool', 'fool', 'poll'}, 
                     'poll': {'pall', 'pool', 'pole'}, 'pole': {'pope', 'poll', 'pale'}, 'pope': {'pole'}, 'pale': {'pall', 'sale', 'pole', 'page'}, 
                     'sale': {'sage', 'pale'}, 'sage': {'sale', 'page'}, 'page': {'sage', 'pale'}, 'pall': {'fall', 'poll', 'pale'}, 
                     'fall': {'pall', 'fail'}, 'fail': {'foil', 'fall'}, 'foil': {'foul', 'fool', 'fail'}}
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")
        self.mutation_check()

    
    def test_4(self):
        """build_adj_list - valid_ladder_word_list"""
        word_list=self.words_3
        actual = self.letter_graph_3.build_adj_list(word_list)
        expected =  get_word_ladder_test_data()[3]
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")

        word_list=self.words_4
        actual = self.letter_graph_4.build_adj_list(word_list)
        expected =  get_word_ladder_test_data()[4]
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")

        word_list=self.words_5
        actual = self.letter_graph_4.build_adj_list(word_list)
        expected = get_word_ladder_test_data()[5]
        self.assertEqual(actual, expected, f"Word list: {word_list} should have this adjacency list {expected}")
        self.mutation_check()
        
if __name__ == "__main__":
    unittest.main(verbosity=2)