import unittest
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)
GraphHelper = None
if not GraphHelper:
    from GraphHelper import GraphHelper as GraphHelper  

class Test_GraphHelper_shortest_paths(unittest.TestCase):
    def setUp(self):
      self.binary_tree_graph ={
       'A':{'B'},
       'B':{'F','A','D'},
       'C':{'D'},
       'D':{'B','C','E'},
       'E':{'D'},
       'F':{'B', 'G'},
       'G':{'F','I'},
       'H':{'I'},
       'I':{'G', 'H'}
      }
      self.student_binary_tree_graph = GraphHelper(self.binary_tree_graph)
      self.empty_graph = GraphHelper(dict())
      small_dictionary={
       "foul":["fool", "foil"],
       "fool":["foul", "foil", "cool", "pool"],
       "cool":["fool", "pool"],
       "pool":["fool", "poll"],
       "poll":["pool", "pall", "pole"],
       "pole":["poll", "pale", "pope"],
       "pope":["pole"],
       "pale":["pole","pall","page","sale"],
       "sale":["pale","sage"],
       "sage":["sale","page"],
       "page":["pale", "sage"],
       "pall":["poll", "pale", "fall"],
       "fall":["fail","pall"],
       "fail":["fall","foil"],
       "foil":["foul", "fail"]
      }
      self.small_dictionary = GraphHelper(small_dictionary)
      disconnected_graph={
        'Asa':[], 
        'Bear':['Cate'],
        'Cate':['Bear', 'Dave'],
        'Dave':['Cate','Eve'], 
        'Eve':['Dave'], 
        'Finn':['Ginny', 'Haruki', 'Ivan'], 
        'Ginny':['Finn','Haruki'], 
        'Haruki':['Ginny', 'Finn'], 
        'Ivan':['Finn']
      }
      self.disconnected_graph = GraphHelper(disconnected_graph)

    def test_0(self):
        """Shortest Ladders-  Data Types"""
        actual = self.small_dictionary.get_shortest_bfs_path("fool", "sage")
        self.assertIsInstance(actual, tuple, "get_shortest_bfs_path should return a tuple.")
        for node in actual:
            self.assertIsInstance(node, str, "get_shortest_bfs_path should return a tuple of str.")
        
        actual = self.small_dictionary.get_shortest_bfs_path_length("fool", "sage")
        self.assertIsInstance(actual, int, "get_shortest_bfs_path_length should return an int.")

        actual = self.small_dictionary.get_all_shortest_bfs_paths("fool", "sage")
        self.assertIsInstance(actual, set, "get_all_shortest_bfs_path should return a set.")
        for node in actual:
            self.assertIsInstance(node, tuple, "get_shortest_bfs_path should return a set of tuples.")
            for word in node:
               self.assertIsInstance(word, str, "get_shortest_bfs_path should return a set of tuples of str.")
 
    def test_1(self):
        """get_shortest_bfs_path_length """
        actual = self.small_dictionary.get_shortest_bfs_path_length("fool", "sage")
        self.assertEqual(actual, 6)

        actual = self.small_dictionary.get_shortest_bfs_path_length("xxxx", "sage")
        self.assertEqual(actual, 0, "Invalid paths should return a a path length of 0")

    def test_2(self):
        """get_shortest_bfs_path - invalid words"""
        start = "Jake"
        target = "Cate"
        actual = self.disconnected_graph.get_shortest_bfs_path(start, target)
        expected = tuple()
        self.assertEqual(actual, expected)
  
    def test_3(self):
        """get_shortest_bfs_path - 1 valid path"""
        start = "Haruki"
        target = "Ivan"
        actual = self.disconnected_graph.get_shortest_bfs_path(start, target)
        expected = ('Haruki','Finn', 'Ivan')
        self.assertEqual(actual, expected)
        start = "Ivan"
        target = "Haruki"
        actual = self.disconnected_graph.get_shortest_bfs_path(start, target)
        expected = ('Ivan', 'Finn', 'Haruki')
        self.assertEqual(actual, expected)
 
    def test_4(self):
        """get_shortest_bfs_path - many valid paths"""
        start = "fool"
        target = "sage"
        actual = self.small_dictionary.get_shortest_bfs_path(start, target)
        expected = {
            ('fool', 'pool', 'poll', 'pall', 'pale', 'sale', 'sage'), 
            ('fool', 'pool', 'poll', 'pole', 'pale', 'page', 'sage'), 
            ('fool', 'pool', 'poll', 'pall', 'pale', 'page', 'sage'), 
            ('fool', 'pool', 'poll', 'pole', 'pale', 'sale', 'sage')
        }
        self.assertIn(actual, expected)
    
    def test_5(self):
        """get_shortest_bfs_path - no valid path (disconnected graph)"""
        start = "Finn"
        target = "Cate"
        actual = self.disconnected_graph.get_shortest_bfs_path(start, target)
        expected = tuple()
        self.assertEqual(actual, expected)
    
    def test_6(self):
        """get_all_shortest_bfs_paths - invalid words"""
        start = "Jake"
        target = "Cate"
        actual = self.disconnected_graph.get_all_shortest_bfs_paths(start, target)
        expected = set()
        self.assertEqual(actual, expected)
  
    def test_7(self):
        """get_all_shortest_bfs_paths - valid path"""
        start = "fool"
        target = "sage"
        actual = self.small_dictionary.get_all_shortest_bfs_paths(start, target)
        expected = {
            ('fool', 'pool', 'poll', 'pall', 'pale', 'sale', 'sage'), 
            ('fool', 'pool', 'poll', 'pole', 'pale', 'page', 'sage'), 
            ('fool', 'pool', 'poll', 'pall', 'pale', 'page', 'sage'), 
            ('fool', 'pool', 'poll', 'pole', 'pale', 'sale', 'sage')
        }
        self.assertEqual(actual, expected)

    def test_8(self):
        """get_all_shortest_bfs_paths - no valid path (disconnected graph)"""
        start = "Finn"
        target = "Cate"
        actual = self.disconnected_graph.get_all_shortest_bfs_paths(start, target)
        expected = set()
        self.assertEqual(actual, expected)

    def test_9(self):
        """get_all_shortest_bfs_paths - Exactly 1 valid bfs path"""
        start = "H"
        target = "C"
        actual = self.student_binary_tree_graph.get_all_shortest_bfs_paths(start, target)
        print(actual)
        expected = {('H', 'I', 'G', 'F', 'B', 'D', 'C')}
        self.assertEqual(actual, expected)
    
if __name__ == "__main__":
    unittest.main(verbosity=4)
                

