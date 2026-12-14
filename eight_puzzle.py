"""
AI Assignment 3: 8-Puzzle Problem
Algorithm: A* Search with Manhattan Distance heuristic

Use 0 to represent the blank tile.
Run:
    python eight_puzzle.py
"""

import heapq

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def manhattan_distance(state):
    """Sum of each numbered tile's distance from its goal position."""
    distance = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        current_row, current_col = divmod(index, 3)
        goal_index = tile - 1
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(current_row - goal_row) + abs(current_col - goal_col)
    return distance

def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    possible_moves = []
    if row > 0:
        possible_moves.append(zero - 3)
    if row < 2:
        possible_moves.append(zero + 3)
    if col > 0:
        possible_moves.append(zero - 1)
    if col < 2:
        possible_moves.append(zero + 1)

    neighbors = []
    for position in possible_moves:
        new_state = list(state)
        new_state[zero], new_state[position] = new_state[position], new_state[zero]
        neighbors.append(tuple(new_state))
    return neighbors

def is_solvable(state):
    numbers = [x for x in state if x != 0]
    inversions = sum(
        numbers[i] > numbers[j]
        for i in range(len(numbers))
        for j in range(i + 1, len(numbers))
    )
    # For a 3x3 puzzle, an even inversion count is solvable.
    return inversions % 2 == 0

def a_star(start):
    if not is_solvable(start):
        return None

    frontier = []
    heapq.heappush(frontier, (manhattan_distance(start), 0, start))
    came_from = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, current_cost, current = heapq.heappop(frontier)

        if current == GOAL:
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        if current_cost != cost_so_far[current]:
            continue

        for neighbor in get_neighbors(current):
            new_cost = current_cost + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + manhattan_distance(neighbor)
                heapq.heappush(frontier, (priority, new_cost, neighbor))
                came_from[neighbor] = current

    return None

def print_state(state):
    for row in range(3):
        print(" ".join("_" if x == 0 else str(x) for x in state[row * 3:(row + 1) * 3]))
    print()

def main():
    print("Enter the initial 8-puzzle configuration row by row.")
    print("Use 0 for the blank space. Example: 1 2 3")
    values = []
    try:
        for row in range(3):
            values.extend(map(int, input(f"Row {row + 1}: ").split()))
        if len(values) != 9 or sorted(values) != list(range(9)):
            raise ValueError
    except ValueError:
        print("Invalid input. Enter each number from 0 to 8 exactly once.")
        return

    start = tuple(values)
    solution = a_star(start)

    if solution is None:
        print("This puzzle is not solvable.")
        return

    print(f"\nSolution found in {len(solution) - 1} move(s):\n")
    for step, state in enumerate(solution):
        print(f"Step {step}:")
        print_state(state)

if __name__ == "__main__":
    main()
