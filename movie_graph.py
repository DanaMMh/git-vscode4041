from collections import defaultdict

class MoviePreferenceGraph:
    def __init__(self):
        graph = MoviePreferenceGraph()
        self.graph = defaultdict(list)
        self.movies = set()
    def add_preference(self, first, last):
        self.graph[first].append(last)
        self.movies.add(first)
        self.movies.add(last)
    def topological_sort(self):

        visited = set()
        recursion_stack = set()
        ordering = []

        def dfs(movie):

            # Cycle detected
            if movie in recursion_stack:
                return False

            # Already processed
            if movie in visited:
                return True

            visited.add(movie)
            recursion_stack.add(movie)

            for neighbor in self.graphif dfs(neighbor):
                    return False

            recursion_stack.remove(movie)

            ordering.append(movie)

            return True

        for movie in self.movies:
            if movie not in visited:
                if not dfs(movie):
                    return None

        ordering.reverse()

        return ordering

