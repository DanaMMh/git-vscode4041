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
