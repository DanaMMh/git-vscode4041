1. Project Planning
A movie recommendation system based on partial preferences rather than numerical ratings.
The main idea is that preferences can be represented as a directed graph.
For example:
Red > Barbie
becomes:
Red → Barbie
I selected DFS-Based Topological Sorting because it can generate a consensus ordering while also detecting conflicting preferences.
