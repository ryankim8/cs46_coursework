# Risk Graph Algorithms

[![tests](https://github.com/ryankim8/risk_hw/actions/workflows/tests.yml/badge.svg)](https://github.com/ryankim8/risk_hw/actions/workflows/tests.yml)

Graph algorithms for analyzing the board game Risk. Each territory is a vertex, and two territories share an edge when they are adjacent on the board. (CS46 Hw)

## Functions

All functions are in `risk/board.py`.

- `is_valid_path`: Checks that each step goes to an adjacent territory and no territory repeats
- `is_valid_attack_path`: Checks that a valid path starts on one player's territory and passes only through enemy territories
- `cost_of_attack_path`: Total enemy armies along an attack path
- `shortest_path`: Shortest path between two territories (breadth-first search)
- `can_fortify`: Whether armies can move between two territories through territories owned by the same player (BFS)
- `cheapest_attack_path`: Attack path with the fewest enemy armies, or `None` if there is none (Dijkstra's algorithm)
- `can_attack`: Whether any valid attack path exists

