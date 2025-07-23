import unittest
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.join(current_dir, '..')
sys.path.append(parent_dir)
GraphHelper = None
if not GraphHelper:
    from GraphHelper import GraphHelper as GraphHelper 

class Test_GraphHelper_is_valid_path(unittest.TestCase):
    def setUp(self):
      self.binary_tree_graph ={
       'A':['B'],
       'B':['F','A','D'],
       'C':['D'],
       'D':['B','C','E'],
       'E':['D'],
       'F':['B', 'G'],
       'G':['F','I'],
       'H':['I'],
       'I':['G', 'H']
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

    def test_0(self):
        """is_valid_path- Data Types"""
        path = tuple()
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertIsInstance(actual, bool, "An empty path should return a boolean value")
        path = tuple(["C", "D", "B", "F", "G", "I"])
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertIsInstance(actual, bool, "A valid path should return a boolean value")
        path = tuple(["C", "X", "B", "F", "G", "I"])
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertIsInstance(actual, bool, "An invalid path should return a boolean value")

    def test_1(self):
        """is_valid_path-- The empties """
        path = tuple([])
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertFalse(actual, "A valid path needs at least two nodes")
        path = tuple([])
        actual = self.empty_graph.is_valid_path(path)
        self.assertFalse(actual, "An empty graph has no valid paths")
        path = tuple(["A", "B"])
        actual = self.empty_graph.is_valid_path(path)
        self.assertFalse(actual, "An empty graph has no valid paths")
    
    def test_2(self):
        """is_valid_path-- Valid Path"""
        path = tuple(["C", "D", "B", "F", "G", "I"])
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertTrue(actual, "A valid path should return True")

    def test_3(self):
        """is_valid_path-- Valid Path 2"""
        path = tuple(['fool', 'pool', 'poll', 'pall', 'pale', 'sale', 'sage'])
        actual = self.small_dictionary.is_valid_path(path)
        self.assertTrue(actual, "A valid path should return True")

    def test_4(self):
        """is_valid_path-- invalid Path"""
        path = tuple(["C", "D", "B", "Z", "G", "I"])
        actual = self.student_binary_tree_graph.is_valid_path(path)
        self.assertFalse(actual, "An invalid path should return False")
    
    def test_5(self):
        """is_valid_path-- invalid Path 2"""
        path = tuple(['fool', 'pool', 'foil', 'pall', 'pale', 'sale', 'sage'])
        actual = self.small_dictionary.is_valid_path(path)
        self.assertFalse(actual, "A valid path should only include valid edges")
        path = tuple(['fool', 'pool', 'poll', 'pall', 'pale', 'sale', 'hale'])
        actual = self.small_dictionary.is_valid_path(path)
        self.assertFalse(actual, "A valid path should only include valid vertices")

if __name__ == "__main__":
    unittest.main()