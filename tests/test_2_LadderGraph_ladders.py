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

class TestAllLadders(unittest.TestCase):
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
        """get_shortest_ladder, get_all_shortest_ladders, get_all_ladders- Data Types"""
        w1="pit"
        w2="cat"
        max_rungs=2
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        self.assertIsInstance(actual, set, "get_all_shortest_ladders should return a set")
        for ladder in actual:
            self.assertIsInstance(ladder, tuple, "get_all_shortest_ladders should return a set of tuples")
            for word in ladder:
                self.assertIsInstance(word, str, "get_all_shortest_ladders should return a set of tuples of str")

        actual = self.letter_graph_3.get_shortest_ladder(w1, w2)
        self.assertIsInstance(actual, tuple, "get_shortest_ladder should return a tuple")
        for word in actual:
            self.assertIsInstance(word, str, "get_shortest_ladder should return a tuple of str")
        
        actual = self.letter_graph_3.get_all_shortest_ladders(w1, w2)
        self.assertIsInstance(actual, set, "get_all_shortest_ladders should return a set")
        for ladder in actual:
            self.assertIsInstance(ladder, tuple, "get_all_shortest_ladders should return a set of tuples")
            for word in ladder:
                self.assertIsInstance(word, str, "get_all_shortest_ladders should return a set of tuples of str")
        self.mutation_check()

    def test_1(self):
        """get_all_ladders- pit->cat, max_rungs=1"""
        w1="pit"
        w2="cat"
        max_rungs=1
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        expected = {('pit', 'pat', 'cat')}
        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_2(self):
        """get_all_ladders- pit->cat, max_rungs=2"""
        w1="pit"
        w2="cat"
        max_rungs=2
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)

        expected = {('pit', 'pat', 'oat', 'cat'), ('pit', 'put', 'cut', 'cat'), ('pit', 'pat', 'sat', 'cat'), 
                    ('pit', 'pat', 'hat', 'cat'), ('pit', 'sit', 'sat', 'cat'), ('pit', 'pat', 'vat', 'cat'), 
                    ('pit', 'pat', 'mat', 'cat'), ('pit', 'tit', 'tat', 'cat'), ('pit', 'pat', 'fat', 'cat'), 
                    ('pit', 'bit', 'bat', 'cat'), ('pit', 'pat', 'tat', 'cat'), ('pit', 'pat', 'bat', 'cat'), 
                    ('pit', 'pat', 'rat', 'cat'), ('pit', 'pat', 'eat', 'cat'), ('pit', 'pot', 'cot', 'cat'), 
                    ('pit', 'pet', 'pat', 'cat'), ('pit', 'hit', 'hat', 'cat'), ('pit', 'pot', 'pat', 'cat'), 
                    ('pit', 'put', 'pat', 'cat'), ('pit', 'pat', 'cat'), ('pit', 'fit', 'fat', 'cat')}

        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_3(self):
        """get_all_ladders- zoo->cat, max_rungs=2"""
        w1="zoo"
        w2="cat"
        max_rungs=2
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        expected = {('zoo', 'coo', 'cot', 'cat')}

        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_4(self):
        """get_all_ladders- zoo->cat, max_rungs=1"""
        w1="zoo"
        w2="cat"
        max_rungs=1
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        expected = set() #not possible with only 1 rung
        
        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_5(self):
        """get_all_ladders- zoo->cat, max_rungs=3"""
        w1="zoo"
        w2="cat"
        max_rungs=3
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        expected = {('zoo', 'too', 'tot', 'tat', 'cat'), ('zoo', 'coo', 'cot', 'cut', 'cat'), ('zoo', 'coo', 'cog', 'cot', 'cat'), 
                    ('zoo', 'too', 'coo', 'cot', 'cat'), ('zoo', 'coo', 'coy', 'cot', 'cat'), ('zoo', 'coo', 'cod', 'cot', 'cat'), 
                    ('zoo', 'coo', 'cot', 'cwt', 'cat'), ('zoo', 'moo', 'mao', 'mat', 'cat'), ('zoo', 'too', 'tot', 'cot', 'cat'), 
                    ('zoo', 'coo', 'cob', 'cab', 'cat'), ('zoo', 'goo', 'got', 'cot', 'cat'), ('zoo', 'coo', 'cot', 'cat'),
                    ('zoo', 'coo', 'con', 'cot', 'cat'), ('zoo', 'coo', 'cop', 'cap', 'cat'), ('zoo', 'moo', 'coo', 'cot', 'cat'), 
                    ('zoo', 'woo', 'coo', 'cot', 'cat'), ('zoo', 'goo', 'coo', 'cot', 'cat'), ('zoo', 'coo', 'cos', 'cot', 'cat'), 
                    ('zoo', 'coo', 'cow', 'caw', 'cat'), ('zoo', 'coo', 'cob', 'cot', 'cat'), ('zoo', 'coo', 'cop', 'cot', 'cat'), 
                    ('zoo', 'coo', 'cod', 'cad', 'cat'), ('zoo', 'coo', 'cow', 'cot', 'cat'), ('zoo', 'coo', 'con', 'can', 'cat'), 
                    ('zoo', 'boo', 'coo', 'cot', 'cat'), ('zoo', 'coo', 'cox', 'cot', 'cat')}
        
        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_6(self):
        """get_all_ladders- queue->smile, max_rungs=5"""
        w1="queue"
        w2="smile"
        max_rungs=3
        actual = self.letter_graph_3.get_all_ladders(w1, w2,max_rungs)
        expected = set() #not possible
        
        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_7(self):
        """get_all_ladders- fell->wilt, max_rungs=2"""
        w1="fell"
        w2="wilt"
        max_rungs=2
        actual = self.letter_graph_4.get_all_ladders(w1, w2,max_rungs)
        expected = {('fell', 'felt', 'welt', 'wilt'), ('fell', 'fill', 'will', 'wilt'), 
                    ('fell', 'well', 'welt', 'wilt'), ('fell', 'well', 'will', 'wilt')}

        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_8(self):
        """get_all_ladders- fell->wilt, max_rungs=3"""
        w1="fell"
        w2="wilt"
        max_rungs=3
        actual = self.letter_graph_4.get_all_ladders(w1, w2,max_rungs)
        expected = {('fell', 'cell', 'celt', 'welt', 'wilt'), ('fell', 'fill', 'till', 'tilt', 'wilt'), ('fell', 'fill', 'mill', 'milt', 'wilt'), 
                    ('fell', 'bell', 'well', 'will', 'wilt'), ('fell', 'fall', 'fill', 'will', 'wilt'), ('fell', 'felo', 'felt', 'welt', 'wilt'), 
                    ('fell', 'fill', 'dill', 'will', 'wilt'), ('fell', 'tell', 'well', 'welt', 'wilt'), ('fell', 'fill', 'sill', 'will', 'wilt'), 
                    ('fell', 'dell', 'dill', 'will', 'wilt'), ('fell', 'fill', 'jill', 'jilt', 'wilt'), ('fell', 'bell', 'belt', 'welt', 'wilt'), 
                    ('fell', 'fill', 'pill', 'will', 'wilt'), ('fell', 'felt', 'pelt', 'welt', 'wilt'), ('fell', 'sell', 'well', 'will', 'wilt'), 
                    ('fell', 'fill', 'bill', 'will', 'wilt'), ('fell', 'fill', 'jill', 'will', 'wilt'), ('fell', 'fill', 'will', 'wilt'), 
                    ('fell', 'tell', 'well', 'will', 'wilt'), ('fell', 'tell', 'till', 'will', 'wilt'), ('fell', 'fill', 'mill', 'will', 'wilt'), 
                    ('fell', 'fill', 'sill', 'silt', 'wilt'), ('fell', 'cell', 'well', 'welt', 'wilt'), ('fell', 'felt', 'belt', 'welt', 'wilt'), 
                    ('fell', 'sell', 'sill', 'will', 'wilt'), ('fell', 'well', 'weld', 'wild', 'wilt'), ('fell', 'fill', 'gill', 'will', 'wilt'), 
                    ('fell', 'well', 'wall', 'will', 'wilt'), ('fell', 'fill', 'kill', 'kilt', 'wilt'), ('fell', 'fill', 'will', 'wile', 'wilt'), 
                    ('fell', 'full', 'fill', 'will', 'wilt'), ('fell', 'dell', 'well', 'welt', 'wilt'), ('fell', 'felt', 'celt', 'welt', 'wilt'), 
                    ('fell', 'tell', 'till', 'tilt', 'wilt'), ('fell', 'well', 'welt', 'wilt'), ('fell', 'fill', 'will', 'wild', 'wilt'), 
                    ('fell', 'fill', 'hill', 'hilt', 'wilt'), ('fell', 'yell', 'well', 'welt', 'wilt'), ('fell', 'felt', 'melt', 'welt', 'wilt'), 
                    ('fell', 'felt', 'welt', 'wilt'), ('fell', 'sell', 'sill', 'silt', 'wilt'), ('fell', 'fill', 'gill', 'gilt', 'wilt'), 
                    ('fell', 'bell', 'well', 'welt', 'wilt'), ('fell', 'fill', 'will', 'wily', 'wilt'), ('fell', 'well', 'weld', 'welt', 'wilt'), 
                    ('fell', 'cell', 'well', 'will', 'wilt'), ('fell', 'fall', 'wall', 'will', 'wilt'), ('fell', 'fill', 'hill', 'will', 'wilt'), 
                    ('fell', 'fill', 'file', 'wile', 'wilt'), ('fell', 'felt', 'melt', 'milt', 'wilt'), ('fell', 'fill', 'kill', 'will', 'wilt'), 
                    ('fell', 'yell', 'well', 'will', 'wilt'), ('fell', 'well', 'will', 'wild', 'wilt'), ('fell', 'well', 'will', 'wile', 'wilt'), 
                    ('fell', 'well', 'will', 'wily', 'wilt'), ('fell', 'bell', 'bill', 'will', 'wilt'), ('fell', 'fill', 'till', 'will', 'wilt'),
                      ('fell', 'dell', 'well', 'will', 'wilt'), ('fell', 'sell', 'well', 'welt', 'wilt'), ('fell', 'well', 'will', 'wilt')}

        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_9(self):
        """get_all_ladders- show->cold, max_rungs=5"""
        w1="show"
        w2="cold"
        max_rungs=5
        actual = self.letter_graph_4.get_all_ladders(w1, w2,max_rungs)
        expected = {('show', 'shot', 'soot', 'moot', 'molt', 'colt', 'cold'), ('show', 'shot', 'soot', 'boot', 'bolt', 'colt', 'cold'), ('show', 'shot', 'soot', 'toot', 'coot', 'colt', 'cold'), 
                    ('show', 'slow', 'slot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'foot', 'food', 'fold', 'cold'), ('show', 'chow', 'chop', 'coop', 'coot', 'colt', 'cold'), 
                    ('show', 'shod', 'shot', 'soot', 'coot', 'colt', 'cold'), ('show', 'slow', 'slot', 'clot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'hoot', 'coot', 'colt', 'cold'), 
                    ('show', 'shot', 'soot', 'foot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'coot', 'cost', 'colt', 'cold'), 
                    ('show', 'shot', 'slot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'slot', 'clot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'coot', 'colt', 'cola', 'cold'), 
                    ('show', 'shop', 'chop', 'coop', 'coot', 'colt', 'cold'), ('show', 'shot', 'scot', 'soot', 'coot', 'colt', 'cold'), ('show', 'scow', 'scot', 'soot', 'coot', 'colt', 'cold'), 
                    ('show', 'shoe', 'shot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'loot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'moot', 'coot', 'colt', 'cold'), 
                    ('show', 'shoo', 'shot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'coot', 'colt', 'cole', 'cold'), ('show', 'shot', 'soot', 'moot', 'mood', 'mold', 'cold'), 
                    ('show', 'shot', 'soot', 'coot', 'coat', 'colt', 'cold'), ('show', 'shot', 'soot', 'moot', 'molt', 'mold', 'cold'), ('show', 'shot', 'soot', 'coot', 'copt', 'colt', 'cold'), 
                    ('show', 'shot', 'soot', 'hoot', 'hood', 'hold', 'cold'), ('show', 'shot', 'soot', 'root', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'boot', 'coot', 'colt', 'cold'), 
                    ('show', 'shop', 'shot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'spot', 'soot', 'coot', 'colt', 'cold'), ('show', 'shot', 'soot', 'boot', 'bolt', 'bold', 'cold')}

        self.assertEqual(actual, expected)
        self.mutation_check()

    def test_10(self):
        """get_all_ladders- show->time, max_rungs=3"""
        w1="show"
        w2="time"
        max_rungs=3
        actual = self.letter_graph_4.get_all_ladders(w1, w2,max_rungs)
        expected = set() #not possible with only 3 rungs
        self.assertEqual(actual, expected)
        self.mutation_check()
        
    def test_11(self):
        """get_shortest_ladder, get_all_shortest_ladders- PIT -> CAT"""
        w1="PIT"
        w2="CAT"

        actual = self.letter_graph_3.get_shortest_ladder(w1, w2)
        expected = ('pit', 'pat', 'cat')
        self.assertEqual(actual, expected, "get_shortest_ladder should return a tuple with 1 rung")
    
        actual = self.letter_graph_3.get_all_shortest_ladders(w1, w2)
        expected = {('pit', 'pat', 'cat')}
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 1 ladder")
        self.mutation_check()

    def test_12(self):
        """get_shortest_ladder, get_all_shortest_ladders- pit -> CAT"""
        w1="pit"
        w2="CAT"
        
        expected = {('pit', 'pat', 'cat')}

        actual = self.letter_graph_3.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_all_shortest_ladders should return a tuple with 1 rung")

        actual = self.letter_graph_3.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 1 ladder")
        self.mutation_check()

    def test_13(self):
        """get_shortest_ladder, get_all_shortest_ladders- ate -> cat"""
        w1="ate"
        w2="cat"
        expected = {('ate', 'ape', 'apt', 'opt', 'oat', 'cat')}

        actual = self.letter_graph_3.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_all_shortest_ladders should return a tuple with 1 rung")

        actual = self.letter_graph_3.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 1 ladder")
        self.mutation_check()

    def test_14(self):
        """get_shortest_ladder, get_all_shortest_ladders- kite -> BEST"""
        w1="kite"
        w2="BEST"
        expected = {('kite', 'kits', 'bits', 'bets', 'bess', 'best'), 
                    ('kite', 'bite', 'bate', 'base', 'bast', 'best'), 
                    ('kite', 'kate', 'bate', 'base', 'bast', 'best'), 
                    ('kite', 'bite', 'bits', 'bets', 'bess', 'best')}
        actual = self.letter_graph_4.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a tuple with 4 rungs")

        actual = self.letter_graph_4.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 4 ladders, wach with 4 rungs")
        self.mutation_check()

    def test_15(self):
        """get_shortest_ladder, get_all_shortest_ladders- kite -> kilt"""
       
        w1="kite"
        w2="kilt"
        expected = {('kite', 'mite', 'mile', 'milt', 'kilt'), 
                    ('kite', 'mite', 'mitt', 'milt', 'kilt')}
        
        actual = self.letter_graph_4.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a tuple with 3 rungs")

        actual = self.letter_graph_4.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 2 ladders, wach with 3 rungs")
        self.mutation_check()

    def test_16(self):
        """get_shortest_ladder, get_all_shortest_ladders- show -> cold"""
       
        w1="show"
        w2="cold"
        expected = {('show', 'shot', 'soot', 'coot', 'colt', 'cold')}

        actual = self.letter_graph_4.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a tuple with 4 rungs")

        actual = self.letter_graph_4.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 1 ladder with 4 rungs")
        self.mutation_check()

    def test_17(self):
        """get_shortest_ladder, get_all_shortest_ladders- mossy -> house"""
       
        w1="mossy"
        w2="house"
        expected = {('mossy', 'mousy', 'mouse', 'house')}

        actual = self.letter_graph_5.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a tuple with 2 rungs")

        actual = self.letter_graph_5.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 1 ladder with 2 rungs")
        self.mutation_check()

    def test_18(self):
        """get_shortest_ladder, get_all_shortest_ladders- mathy -> house"""
       
        w1="mathy"
        w2="house"
        expected = set()

        actual = self.letter_graph_5.get_shortest_ladder(w1, w2)
        self.assertEqual(actual, tuple(), "get_shortest_ladder should return an empty tuple")

        actual = self.letter_graph_5.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return an empty set")
        self.mutation_check()

    def test_19(self):
        """get_shortest_ladder, get_all_shortest_ladders- windy -> water"""
       
        w1="windy"
        w2="water"
        expected = {('windy', 'winds', 'wands', 'wanes', 'waves', 'waver', 'water'), 
                    ('windy', 'winds', 'wines', 'wives', 'waves', 'waver', 'water'), 
                    ('windy', 'winds', 'wands', 'wanes', 'wages', 'wager', 'water'), 
                    ('windy', 'winds', 'wands', 'wanes', 'wades', 'wader', 'water'), 
                    ('windy', 'winds', 'wines', 'wanes', 'waves', 'waver', 'water'), 
                    ('windy', 'winds', 'wines', 'wanes', 'wades', 'wader', 'water'), 
                    ('windy', 'winds', 'wines', 'wanes', 'wages', 'wager', 'water')}

        actual = self.letter_graph_5.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a tuple with 5 rungs")

        actual = self.letter_graph_5.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 7 ladders with 5 rungs")
        self.mutation_check()

    def test_20(self):
        """get_shortest_ladder, get_all_shortest_ladders- show -> time"""
       
        w1="show"
        w2="time"
        expected = {
            ('show', 'shot', 'soot', 'toot', 'tort', 'tore', 'tome', 'time'), 
            ('show', 'shot', 'soot', 'toot', 'tort', 'tore', 'tire', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'tort', 'tore', 'tire', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'sore', 'some', 'tome', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'sore', 'sire', 'tire', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'sore', 'tore', 'tome', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'sore', 'tore', 'tire', 'time'), 
            ('show', 'shot', 'soot', 'sort', 'tort', 'tore', 'tome', 'time')}

        actual = self.letter_graph_4.get_shortest_ladder(w1, w2)
        self.assertIn(actual, expected, "get_shortest_ladder should return a ladder with 6 rungs")

        actual = self.letter_graph_4.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return a set with 8 ladders with 6 rungs")
        self.mutation_check()

    def test_21(self):
        """get_shortest_ladder, get_all_shortest_ladders- show -> show"""
       
        w1="show"
        w2="show"
        expected = set() 

        actual = self.letter_graph_4.get_shortest_ladder(w1, w2)
        self.assertEqual(actual, tuple(), "get_shortest_ladder should return an empty tuple")

        actual = self.letter_graph_4.get_all_shortest_ladders(w1, w2)
        self.assertEqual(actual, expected, "get_all_shortest_ladders should return an empty set")
        self.mutation_check()
        
    # @weight(1)
    # @number("2.11")
    # def test_11(self):
    #     """all_shortest_ladders- all_shortest_ladders aren't longer than randomly generated ladders"""
    #     words = filter_word_list(get_valid_word_list(), 4)
    #     graph = build_ladder_graph_solution(words)
    #     for _ in range(100):
    #         gen_ladder = randomly_generate_walk(4, words, graph)
    #         start = gen_ladder[0]
    #         end = gen_ladder[-1]
    #         print(start,"->", end)
    #         print(gen_ladder)
    #         for short_ladder in all_shortest_ladders(graph, start, end, words):
    #             print(short_ladder)
    #             self.assertGreaterEqual(6, len(short_ladder))
    #             for word in short_ladder:
    #                 self.assertIn(word, words)

    # @weight(1)
    # @number("2.12")
    # def test_12(self):
    #     """all_shortest_ladders- all_shortest_ladders are ladders"""
    #     words = filter_word_list(get_valid_word_list(), 4)
    #     graph = build_ladder_graph_solution(words)
    #     for _ in range(100):
    #         gen_ladder = randomly_generate_walk(4, words, graph)
    #         start = gen_ladder[0]
    #         end = gen_ladder[-1]
    #         print(start,"->", end)
    #         print(gen_ladder)
    #         for short_ladder in all_shortest_ladders(graph, start, end, words):
    #             self.assert_(is_ladder(short_ladder, start, end))
    
    # @weight(1)
    # @number("2.11")
    # def test_11(self):
    #     """get_all_ladders- randomly generated ladder is in all ladders."""
    #     words = filter_word_list(get_valid_word_list(), 4)
    #     graph = build_ladder_graph_solution(words)
    #     for _ in range(100):
    #         gen_ladder = randomly_generate_walk(4, words, graph)
    #         start = gen_ladder[0]
    #         end = gen_ladder[-1]
    #         if start != end and is_ladder(gen_ladder, start, end):
    #             print(start,"->", end)
    #             print("randomly generated ladder", gen_ladder)
    #             ladders = all_ladders(graph, start, end, words, max_rungs = len(gen_ladder)-2)
    #             self.assertIn(gen_ladder, ladders)

    # @weight(1)
    # @number("2.12")
    # def test_12(self):
    #     """get_all_ladders- all ladders are ladders."""
    #     words = filter_word_list(get_valid_word_list(), 4)
    #     graph = build_ladder_graph_solution(words)
    #     for _ in range(100):
    #        gen_ladder = randomly_generate_walk(4, words, graph)
    #        start = gen_ladder[0]
    #        end = gen_ladder[-1]
    #        if start != end:
    #            print(start,"->", end)
    #            for ladder in all_ladders(graph, start, end, words, max_rungs = len(gen_ladder)-2):
    #                print("checking your computed ladder", ladder)
    #                self.assert_(is_ladder(ladder, start, end))

if __name__ == "__main__":
    unittest.main()