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
        self.word_list = []

        for i in range(len(word_list)): #iterates through the word_list and filters using length
            if len(word_list[i]) == word_length: #if their lengths are the same, append
                self.word_list.append(word_list[i].lower())

        adj_list = self.build_adj_list(self.word_list) #build ur adj list from the word_list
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
        if len(w1) != len(w2):
            return -1

        distance = 0

        for i in range(len(w1)):
            if w1[i] != w2[i]:
                distance += 1

        return distance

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
        adj_list = {}

        for word in word_list: #iterates through the word_list
            if word not in adj_list: #if that word is not in the dictionary, create an empty set
                adj_list[word.lower()] = set()
            for word2 in word_list:
                if self.hamming_distance(word, word2) == 1: #checks to see if the adjacent words have a hamming dist of 1
                    adj_list[word.lower()].add(word2.lower()) #adds to the set

        return adj_list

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

        return word.lower() in self.build_adj_list(self.word_list) #returns if the word is in the adjacency list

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
        if len(ladder) < 2: #if there's less than two words in the ladder
            return False
        for i in range(len(ladder) - 1):
            if (ladder[i+1]).lower() not in self.get_neighbors(ladder[i].lower()): #if the next vertex is not a neighbor
                return False
        return True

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
        if self.is_valid_ladder(ladder): #if it's a ladder, the number of rungs is rungs - top and bottom rung
            return len(ladder) - 2
        return -1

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
        start = start.lower()
        target = target.lower()

        if start == target:
            return tuple()
        elif start in self.vertices and target in self.vertices: #if both start and target are a vertex, return shortest path = ladder
            return self.get_shortest_bfs_path(start, target)
        else:
            return tuple()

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
        start = start.lower()
        target = target.lower()

        if start == target: #if start and target is same, return empty set
            return set()
        if start not in self.vertices and target not in self.vertices: #if they're not a vertex, return empty set
            return set()
        elif start in self.vertices and target in self.vertices: #if they're both vertexes, append
            return self.get_all_shortest_bfs_paths(start, target)

        return set()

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
        start = start.lower() #make starting word and target lowercase
        target = target.lower()
        path_queue = [[start]] #list with single element which is start
        newer_path = set()
        shortest_path = self.get_shortest_bfs_path_length(start, target)

        while path_queue:
            old_path = path_queue.pop(0) #remove item at first index (0 index)
            last_node = old_path[-1]

            if len(old_path) - 1 > max_rungs:
                continue

            for neighbor in self.get_neighbors(last_node):
                if neighbor not in old_path:
                    new_path = old_path + [neighbor]
                    if neighbor == target:
                        if (len(new_path) - 2 <= max_rungs) and (len(new_path) - 2 <= shortest_path): #
                            newer_path.add(tuple(new_path))
                    else:
                        path_queue.append(new_path)
        return newer_path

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
