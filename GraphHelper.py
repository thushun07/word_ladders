'''
An unweighted, undirected Graph class based on an adjacency list model.
'''
class GraphHelper:
    def __init__(self, adjacency_list:dict[str, set[str]]):
        '''The Graph class constructor.
          Inititalizes the following data attributes:
            - self.__adjacency_list (dict[str, st[str]]): An adjacency list model of our Graph
            - self.__vertices (set[str]): A set of all the vertices/nodes in the graph
            - self.__edges (set[tuple[str, str]]]): A set of sorted tuples representing all the edges in the graph

            Args:
              adjacency_list (dict[str, set[str]]): An adjacency list model of our Graph
        '''
        self.__adjacency_list = adjacency_list
        self.__vertices = set(self.adjacency_list.keys())
        set_of_edges = set()

        for key in self.adjacency_list:
            for i in self.adjacency_list[key]:
                tuple_nodes = [key, i]
                set_of_edges.add(tuple(sorted(tuple_nodes)))

        self.__edges = set_of_edges


    @property
    def adjacency_list(self):
      return self.__adjacency_list

    @property
    def vertices(self):
      return self.__vertices

    @property
    def edges(self):
      return self.__edges

    def is_vertex(self, vertex:str) -> bool:
        """Checks if a given vertex exists in the graph.

        Args:
            vertex (str): The vertex to check for existence in the graph.

        Returns:
            bool: True if the vertex exists in the graph, False otherwise.

        Examples:
        >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
        >>> graph_helper = GraphHelper(graph)
        >>> graph_helper.is_vertex('A')
        True

        >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
        >>> graph_helper = GraphHelper(graph)
        >>> graph_helper.is_vertex('C')
        False
        """
        return vertex in self.vertices

    def get_neighbors(self, vertex:str) -> set[str]:
        '''Accessor method for the neighbors of an edge

            Args:
              vertex (str): The given vertex

            Returns:
              set[str] : A set of strings representing all the neighbors of the vertex
                         Returns an empty set if the given vertex doesn't exist

            Examples:
            >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
            >>> graph_helper = GraphHelper(graph)
            >>> graph_helper.get_neighbors('B') == {'A', 'E'}
            True

            >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
            >>> graph_helper = GraphHelper(graph)
            >>> graph_helper.get_neighbors('C') == set()
            True
        '''
        if vertex not in self.vertices:
            return set()
        return set(self.adjacency_list[vertex])

    def get_isolated_nodes(self) -> set[str]:
        '''Accessor method for finding isolated nodes in a graph

            Returns:
              set[str] : A set of strings representing all the neighbors of the vertex

            Examples:
            >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
            >>> graph_helper = GraphHelper(graph)
            >>> graph_helper.get_isolated_nodes() == set()
            True

            >>> graph = {'A':[],'B':['A', 'E'],'E':['B']}
            >>> graph_helper = GraphHelper(graph)
            >>> graph_helper.get_isolated_nodes() == {'A'}
            True
        '''
        set_of_isolated_nodes = set()

        for key in self.adjacency_list:
            if len(self.adjacency_list[key]) == 0:
                set_of_isolated_nodes.add(key)
        return set_of_isolated_nodes

    def get_connected_nodes(self) -> set[str]:
        '''Accessor method for finding nodes that have at least one edge in a graph

            Returns:
              set[str] : A set of strings representing all the neighbors of the vertex

            Examples:
            >>> graph = {'A':['B'],'B':['A', 'E'],'E':['B']}
            >>> graph_helper = GraphHelper(graph)
            >>> graph_helper.get_connected_nodes() == {'A', 'E', 'B'}
            True
        '''
        everyone = self.vertices
        isolated = self.get_isolated_nodes()
        return everyone - isolated

    def is_valid_path(self, path:tuple[str]) -> bool:
        ''' Determines whether a given path is a valid path on the graph

            Args:
              path (tuple[str]): A list of path vertices

            Returns:
              bool - True if the given path is a valid path on the graph, otherwise False
        '''
        if len(path) < 2:
            return False

        for i in range(len(path) - 1):
            cur = path[i]
            next_vertex = path[i+1]
            if cur not in self.__vertices:
                return False
            if next_vertex not in self.get_neighbors(cur):
                return False
        return True

    def get_shortest_bfs_path(self, start:str, target:str) -> tuple[str]:
        ''' Finds a shortest paths connecting the start vertex with the target vertex.

          Args:
            start: the starting vertex in the path
            target: the last vertex in the path

          Returns:
           tuple[str] - a tuple of str vertivces representing a shortest path from start node to target node
        '''
        path_queue = [[start]]

        while path_queue: #ie. len(path_queue) > 1
            #take the first path from the path_queue
            old_path = path_queue.pop(0)
            #start from the last node in that path
            last_node = old_path[-1]

            #consider each neighbor of the last node in the path being considered
            for neighbor in self.get_neighbors(last_node):
                #if the neighbor hasn't been considered yet
                if neighbor not in old_path:
                    #add a new path to the list of paths to consider
                    new_path = old_path.copy()
                    new_path.append(neighbor)
                    path_queue.append(new_path)

                # first time you find the target gives you "a" shortest path
                if neighbor == target:
                    return tuple(new_path)

        return tuple() #no path exists

    def get_shortest_bfs_path_length(self, start:str, target:str) -> int:
        ''' Finds the number of edges in the shortest path generated by bfs connecting
            the start vertex with the target vertex.

          Args:
            start: the starting vertex in the path
            target: the last vertex in the path

          Returns:
            int - the number of edges traversed to get from source to target in the shortest bfs path
                  invalid paths result in a path length of 0
        '''
        if not self.is_valid_path(self.get_shortest_bfs_path(start, target)):
            return 0
        return len(self.get_shortest_bfs_path(start, target)) - 1

    def get_all_shortest_bfs_paths(self, start:str, target:str) -> set[tuple[str]]:
        ''' Finds all of the shortests paths connecting the start vertex with the target vertex.

          Args:
            start: the starting vertex in the path
            target: the last vertex in the path

          Returns:
            set[tuple[str]] - a set of tuples of str vertivces representing all of the shortest paths
                             from start node to target node
        '''
        path_queue = [[start]]
        shortest_path = set()
        len_shortest = int(self.get_shortest_bfs_path_length(start, target)) + 1

        while path_queue: #iterate through the paths from path_q
            old_path = path_queue.pop(0) #old_path = first path
            last_node = old_path[-1] #instantiate last

            for neighbor in self.get_neighbors(last_node):
                if neighbor not in old_path: #if neighbor is not considered, add new path
                    new_path = old_path.copy()
                    new_path.append(neighbor)
                    path_queue.append(new_path)

                if neighbor == target:
                    if len(new_path) <= len_shortest: #if new path is smaller than current shortest path
                        shortest_path.add(tuple(new_path))

                if len(new_path) > len_shortest: #if the shortest path is the shortest path so far
                    return shortest_path

        return shortest_path

if __name__ == "__main__":
  binary_tree_graph ={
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
  graph_helper = GraphHelper(binary_tree_graph)
  print(f"Edges: {graph_helper.edges}")
  print(f"Vertices: {graph_helper.vertices}")
  node='F'
  print(f"Is {node} in the graph?: {graph_helper.is_vertex(node)}")
  print(f"{node} neighbors: {graph_helper.get_neighbors(node)}")
  node='Sasha'
  print(f"Is {node} in the graph?: {graph_helper.is_vertex(node)}")
  print(f"{node} neighbors: {graph_helper.get_neighbors(node)}")
  print(f"Isolated Nodes: {graph_helper.get_isolated_nodes()}")
  print(f"Connected Nodes: {graph_helper.get_connected_nodes()}")
  good_path=["F", "B", "D", "C"]
  bad_path=["F", "B", "D", "I"]
  print(f"Valid Path {good_path}:", graph_helper.is_valid_path(good_path))
  print(f"Invalid Path {bad_path}:", graph_helper.is_valid_path(bad_path))
  start = "H"
  target= "C"
  print(f"Shortest Path from {start} to {target}", graph_helper.get_shortest_bfs_path(start, target))
  print(f"Shortest Path Length from {start} to {target}", graph_helper.get_shortest_bfs_path_length(start, target))

  print("--------------------------")
  small_dictionary={
       "foul":{"fool", "foil"},
       "fool":{"foul", "foil", "cool", "pool"},
       "cool":{"fool", "pool"},
       "pool":{"fool", "poll", "cool"},
       "poll":{"pool", "pall", "pole"},
       "pole":{"poll", "pale", "pope"},
       "pope":{"pole"},
       "pale":{"pole","pall","page","sale"},
       "sale":{"pale","sage"},
       "sage":{"sale","page"},
       "page":{"pale", "sage"},
       "pall":{"poll", "pale", "fall"},
       "fall":{"fail","pall"},
       "fail":{"fall","foil"},
       "foil":{"foul", "fail"}
  }
  graph_helper = GraphHelper(small_dictionary)
  print(f"Edges: {graph_helper.edges}")
  print(f"Vertices: {graph_helper.vertices}")
  node="foil"
  print(f"Is {node} in the graph?: {graph_helper.is_vertex(node)}")
  print(f"{node} neighbors: {graph_helper.get_neighbors(node)}")
  node='Sasha'
  print(f"Is {node} in the graph?: {graph_helper.is_vertex(node)}")
  print(f"{node} neighbors: {graph_helper.get_neighbors(node)}")
  print(f"Isolated Nodes: {graph_helper.get_isolated_nodes()}")
  print(f"Connected Nodes: {graph_helper.get_connected_nodes()}")
  good_path=["pope", "pole", "pale", "page"]
  bad_path=["F", "B", "D", "I"]
  print(f"Valid Path {good_path}:", graph_helper.is_valid_path(good_path))
  print(f"Invalid Path {bad_path}:", graph_helper.is_valid_path(bad_path))
  start = "fool"
  target= "sage"
  print(f"Shortest Path from {start} to {target}", graph_helper.get_shortest_bfs_path(start, target))
  print(f"Shortest Path Length from {start} to {target}", graph_helper.get_shortest_bfs_path_length(start, target))
  print(f"All four shortest paths from {start} to {target}", graph_helper.get_all_shortest_bfs_paths(start, target))
