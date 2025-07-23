import math
import os

try:
    from GraphHelper import GraphHelper
except ModuleNotFoundError:
    print("GraphHelper.py is not found.")
    pass

from valid_ladders_word_list import get_valid_word_list

class LadderGraph(GraphHelper):
    def __init__(self, word_length:int, word_list:list[str]):
        '''Filters only words with length word_length from word_list.
           Uses the smaller filtered list to create an adjacency_list dictionary
           to initialize __adjacency_list in the parent class (GraphHelper)
        '''
        self.word_list=[]  #TODO
        adj_list = {}  #TODO
        super().__init__(adj_list)

    def hamming_distance(self, w1:str, w2:str)-> int:
        '''Determines the hamming distance between two words
    
        Args:
            w1 (str): A word
            w2 (str): A word
            
        Returns:
            int: The number of characters that differ between w1 and w2
        
        Examples
        >>> ladder = LadderGraph(4, get_valid_word_list())
        >>> ladder.hamming_distance("cool", "pool")
        1
        '''        
        pass

    def build_adj_list(self, word_list: list[str])-> dict:
        '''Builds an adjacency list modeling a graph where nodes are all words
           with the same length, and edges connect words that differ by exactly 1 letter

        Args:
            word_list (list[str]): A list of words

        Returns:
            dict[str, set[str]]: An adjacency list representation of the graph
        
        Examples
        >>> words = ["foul","fool","cool","pool","poll"]
        >>> adj_list ={'foul':{'fool'}, "fool":{'foul', 'cool','pool'}, "cool":{'fool', 'pool'}, 'pool':{'fool','cool','poll'}, 'poll':{'pool'}}
        >>> myLadderGraph = LadderGraph(4, words)
        >>> myLadderGraph.build_adj_list(words) == adj_list
        True
        '''
        pass

    def is_valid_word(self, word:str) -> bool:
        '''Determines whether a word is present in the graph

        Args:
            word (str): A word

        Returns:
            bool: True if the word is in the graph, otherwise False
        
        Examples
        >>> words = ["foul","fool","cool","pool","poll"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> myLadderGraph.is_valid_word('fool')
        True
        >>> myLadderGraph.is_valid_word('foot')
        False
        '''
        pass

    def is_valid_ladder(self, ladder:tuple[str]) -> bool:
        ''' Determines whether a given ladder is a valid path on the graph

        Args:
            ladder : A list of path vertices

        Returns:
            bool - True if the given path is a valid path on the Graph, otherwise False
        
        Examples
        >>> words = ["foul","fool","cool","pool","poll"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> ladder1 = ('foul','fool','pool','poll')
        >>> myLadderGraph.is_valid_ladder(ladder1)
        True
        >>> ladder2 = ('foul','fool','cool','poll')
        >>> myLadderGraph.is_valid_ladder(ladder2)
        False
        '''
        pass

    def get_rung_length(self, ladder:tuple[str]) -> int:
        ''' Finds the number of rungs in the word ladder.

        Args:
        ladder (tuple[str]): a tuple of str representing a word ladder

        Returns:
        int - the number of rungs in a valid word ladder. Invalid word ladders return -1
        
        Examples
        >>> words = ["foul","fool","cool","pool","poll"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> ladder = ('foul','fool','pool','poll')
        >>> myLadderGraph.get_rung_length(ladder)
        2
        '''
        pass

    def get_shortest_ladder(self, start:str, target:str) -> tuple[str]:
        '''Finds a shortest ladder connecting the start word with the end word.

        Args:
        start (str): the starting word in the word ladder
        target (str): the last word in the paword ladder

        Returns:
        tuple[str] - a tuple representing a word ladder connecting start and target

        Examples
        >>> words = ["foul","fool","cool","pool","poll"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> myLadderGraph.get_shortest_ladder('foul', 'poll') ==  ('foul','fool','pool','poll')
        True
        '''
        pass

    def get_all_shortest_ladders(self, start:str, target:str) -> set[tuple[str]]:
        ''' Finds all of the shortest ladders connecting the start vertex with the target vertex.

        Args:
        start (str): the starting vertex in the path
        target (str): the last vertex in the path

        Returns:
        set - a set of the shortests paths from start to target

        Examples
        >>> words = ["foul","fool", "cool","pool","poll"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> myLadderGraph.get_all_shortest_ladders('foul', 'poll') ==  {('foul','fool','pool','poll')}
        True
        '''
        pass
    
    def get_all_ladders(self, start:str, target:str, max_rungs=math.inf) -> set[tuple[str]]:
        ''' Finds all of the paths connecting the start vertex with the target vertex that contain a number of rungs less than or equal to max_rungs.

          Args:
            start (str): the starting vertex in the path
            target (str): the last vertex in the path
            max_rungs (int): the maximum number of rungs to consider

          Returns:
            set[tuple[str]]] - a set of tuples representing word ladders conecting start and target

        Examples
        >>> words = ["foul", "fool", "foil", "coil", "full", "cool","pool", "poll", "pull"]
        >>> myLadderGraph = LadderGraph(4, words)
        >>> expected = {('foul', 'foil', 'fool', 'pool', 'poll'), ('foul', 'fool', 'pool', 'poll'), ('foul', 'fool', 'cool', 'pool', 'poll')}
        >>> myLadderGraph.get_all_ladders('foul', 'poll', 3) == expected
        True
        '''
        pass


if __name__ == "__main__":
  small_dictionary=["foul","fool","cool","pool","poll","pole","pope","pale","sale", "sage", "page", "pall", "fall", "fail", "foil"]
  myLadderGraph = LadderGraph(4, small_dictionary)

  #word_length = 4
  #myLadderGraph = LadderGraph(word_length, get_valid_word_list() )
  
  print("Vertices:", myLadderGraph.vertices)
  print("Edges:", myLadderGraph.edges)  
  print()

  valid_vertex = "foil"
  invalid_vertex = "ffff"
  print(f"Neighbers ({valid_vertex}):", myLadderGraph.get_neighbors(valid_vertex))
  print(f"Valid word ({valid_vertex}):", myLadderGraph.is_valid_word(valid_vertex))
  print(f"Invalid word ({invalid_vertex}):", myLadderGraph.is_valid_word(invalid_vertex))
  print()

  good_ladder=('fool', 'pool', 'poll', 'pall', 'pale', 'page', 'sage')
  bad_ladder=('fool', 'pool', 'pall', 'pale', 'page', 'sage')
  print(f"Valid Path {good_ladder}:", myLadderGraph.is_valid_ladder(good_ladder))
  print(f"Valid Path Rung Length {good_ladder}:", myLadderGraph.get_rung_length(good_ladder))
  print(f"Invalid Path {bad_ladder}:", myLadderGraph.is_valid_ladder(bad_ladder))
  print(f"Invalid Path Rung Length {bad_ladder}:", myLadderGraph.get_rung_length(bad_ladder))
  print()
  
  start = "foul"
  target= "sage"
  print(f"Shortest ladder from {start} to {target}", myLadderGraph.get_shortest_ladder(start, target))
  print()
  all_shortest_ladders = myLadderGraph.get_all_shortest_ladders(start, target)
  print(f"All {len(all_shortest_ladders)} Shortest Ladders from {start} to {target}", all_shortest_ladders)
  print()
  max_rung_length = 6
  all_ladders = myLadderGraph.get_all_ladders(start, target, max_rung_length )
  print(f"All {len(all_ladders)} Ladders with a max length of {max_rung_length} from {start} to {target}", all_ladders)
  
