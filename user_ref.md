
## Purpose

The Movie Consensus Ranking System determines whether a group of users can agree on an ordering of movies based on partial preferences.

The program represents preferences as a directed graph and uses DFS-Based Topological Sorting with cycle detection to generate a consensus ranking.

## Input Format

Movie preferences are entered using the format:

("Movie A", "Movie B")

This means:

Movie A is preferred over Movie B.

Example:

("Dune", "Barbie")

creates the graph edge:

Dune → Barbie

## Running the Program

Run the program using:

python movie_graph.py

## Example Preferences

Red > Don

Red > Barbie

Don > Barbie

## Example Output

Consensus ranking:

['Red', 'Don', 'Barbie']

## Error Handling

If conflicting preferences create a cycle, the program displays:

No consensus ranking exists.

## Algorithm

The program uses:

- Directed Graph (Adjacency List)
- Depth-First Search (DFS)
- Topological Sort
- Cycle Detection