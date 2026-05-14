"""
CS 460 – Algorithms: Final Programming Assignment
The Torchbearer

Student Name: Joshua Sherrod
Student ID:  

"""

import heapq

# =============================================================================
# PART 1
# =============================================================================

def explain_problem():
    """
    Returns
    -------
    str
        Your Part 1 README answers, written as a string.
        Must match what you wrote in README Part 1.

    """

    return ("- Why a single shortest-path run from S is not enough: "
            "We aren't trying to find a single shortest path from S to the exit, we're trying to find the most "
            "fuel-efficient path between each chamber to the exit. This will require multiple shortest-path runs.\n"

            "- What decision remains after all inter-location costs are known: "
            "After all inter-location costs are known, we must decide in which order to visit each chamber before going to the exit.\n"

            "- Why this requires a search over orders (one sentence): "
            "A search over orders is required because the graph is directed and the cost to visit different relic "
            "chambers changes based on your current location, so different chamber orders must be computed in order "
            "to find an overall minimum cost. ")

# =============================================================================
# PART 2
# =============================================================================

def select_sources(spawn, relics, exit_node):


    """
    Parameters
    ----------
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    list[node]
        No duplicates. Order does not matter.
    """

    # Set ensures no duplicates
    sources = [spawn]
    
    # Add each relic iff it's not already at spawn
    for relic in relics:
        if relic not in sources:
            sources.append(relic)

    return sources


def run_dijkstra(graph, source):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
        graph[u] = [(v, cost), ...]. All costs are nonnegative integers.
    source : node

    Returns
    -------
    dict[node, float]
        Minimum cost from source to every node in graph.
        Unreachable nodes map to float('inf').
    """
    
    # Initialize distances to infinity 
    distances = {node: float('inf') for node in graph}
    distances[source] = 0

    # Use priority queue to track visited nodes
    pq = [(0, source)]

    while pq:
        current_cost, current_node = heapq.heappop(pq)

        # Check for better path
        if current_cost > distances[current_node]:
            continue

        # Check neighbors of the current node
        for neighbor, edge_cost in graph.get(current_node, []):
            new_cost = current_cost + edge_cost

            # If the new path is shorter, update and add to the priority queue
            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                heapq.heappush(pq, (new_cost, neighbor))

    return distances


def precompute_distances(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    dict[node, dict[node, float]]
        Nested structure supporting dist_table[u][v] lookups
        for every source u your design requires.
    """
    
    # Fuel-cost list
    dist_table = {}

    # Get rooms we need to search from
    sources = select_sources(spawn, relics, exit_node)

    # Run Dijkstra for each source / room
    for source in sources:
        dist_table[source] = run_dijkstra(graph, source)

    return dist_table

# =============================================================================
# PART 3
# =============================================================================

def dijkstra_invariant_check():
    """
    Returns
    -------
    str
        Your Part 3 README answers, written as a string.
        Must match what you wrote in README Part 3.
    """

    return ("Part 3a: what the Invariant Means\n"
            "- For nodes already finalized (in S): The recorded distance is the shortest possible path.\n"
            "- For nodes not yet finalized (not in S): The recorded distance is the best known distance so far,"
            " it will be updated if a new shortest path is found.\n"
            "Part 3b: Why Each Phase Holds\n"
            "Initialization : why the invariant holds before iteration 1: "
            "The source starts at 0 while the rest are infinity, no edges have been traversed yet.\n"
            "Maintenance : why finalizing the min-dist node is always correct: With non-negative weights, "
            "the current shortest path will never become longer.\n"
            "Termination : what the invariant guarantees when the algorithm ends: All reachable "
            "nodes have their absolute minimum costs assigned.\n\n"
            "Part 3c: Why This Matters for the Route Planner\n"
            "If we guaranteed the minimum distances, the search algorithm can accurately pick each possible "
            "relic sequence without choosing inefficient routes that waste fuel.\n")

# =============================================================================
# PART 4
# =============================================================================

def explain_search():
    """
    Returns
    -------
    str
        Your Part 4 README answers, written as a string.
        Must match what you wrote in README Part 4.
    """

    return ("### Why Greedy Fails\n"
        "- **The failure mode:** \n"
        "Greedy would prioritize the closest relic without considering the total fuel cost.\n"
        "- **Counter-example setup:**\n"
        "The spawnpoint is 6 units to the right of Relic1 and 5 units to the left of Relic2 but the Exit is 2 unit to the right of Relic2\n"
        "- **What greedy picks:**\n"
        "Spawn>Relic2 (5), Relic2>Relic1 (11), Relic1>Exit (13)\n"
        "- **What optimal picks:**\n"
        "Spawn>Relic1 (6), Relic1>Relic2 (11), Relic2>Exit (2)\n"
        "- **Why greedy loses:**\n"
        "Going to Relic2 to save 1 unit of fuel cost 10 units of unecessary fuel throughout the whole trip. Needing to visit all relics makes greedy inefficient.\n")

# =============================================================================
# PARTS 5 + 6
# =============================================================================

def find_optimal_route(dist_table, spawn, relics, exit_node):
    """
    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
        Output of precompute_distances.
    spawn : node
    relics : list[node]
        Every node in this list must be visited at least once.
    exit_node : node
        The route must end here.

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.
    """
    
    # Initialize search for the most efficient route
    best = [float('inf'), []]
    
    # Beginning- start at spawn, all relics unvisited, cost = 0
    _explore(
        dist_table,
        spawn,
        set(relics),
        [],
        0,
        exit_node,
        best
    )
    return tuple(best)


def _explore(dist_table, current_loc, relics_remaining, relics_visited_order,
             cost_so_far, exit_node, best):
    """
    Recursive helper for find_optimal_route.

    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
    current_loc : node
    relics_remaining : collection
        Your chosen data structure from README Part 5b.
    relics_visited_order : list[node]
    cost_so_far : float
    exit_node : node
    best : list
        Mutable container for the best solution found so far.

    Returns
    -------
    None
        Updates best in place.

    Implement: base case, pruning, recursive case, backtracking.

    REQUIRED: Add a 1-2 sentence comment near your pruning condition
    explaining why it is safe (cannot skip the optimal solution).
    This comment is graded.
    """
    # Pruning condition: If the cost of the current route is already higher than the
    # best so far, stop exploring. Exceeding the current best is already worse.
    if cost_so_far >= best[0]:
        return
    
    # Base case: All relics chambers visited
    if not relics_remaining: 
        # calculate cost to the exit
        final_cost = dist_table[current_loc][exit_node]
        total_cost = cost_so_far + final_cost

        # Update best if this route is shorter
        if total_cost < best[0]:
            best[0] = total_cost
            best[1] = list(relics_visited_order)

    # Recursive case: Try visiting every remaining chamber
    for relic in list(relics_remaining):
        travel_cost = dist_table[current_loc][relic]

        # Update state of relic
        relics_remaining.remove(relic)
        relics_visited_order.append(relic)

        # Explore further down current route
        _explore(
            dist_table,
            relic,
            relics_remaining,
            relics_visited_order,
            cost_so_far + travel_cost,
            exit_node,
            best
        )

        # Backtrack: reset relic state for next iteration
        relics_visited_order.pop()
        relics_remaining.add(relic)

# =============================================================================
# PIPELINE
# =============================================================================

def solve(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.
    """
    
    # List of all "important" nodes that we need to find distances between
    important_nodes = [spawn] + relics

    # Distance table for minimum fuel cost between important nodes
    dist_table = {}

    for start_node in important_nodes:
        # Compute minimum fuel cost from start_node to other nodes
        distances = run_dijkstra(graph, start_node)
        dist_table[start_node] = distances

    # Call recursive search to find optimal route and cost
    result_cost, result_order = find_optimal_route(dist_table, spawn, relics, exit_node)

    # Check if the result is valid
    if result_cost == float('inf'):
        return (float('inf'), [])
    
    return (result_cost, result_order)

# =============================================================================
# PROVIDED TESTS (do not modify)
# Graders will run additional tests beyond these.
# =============================================================================

def _run_tests():
    print("Running provided tests...")

    # Test 1: Spec illustration. Optimal cost = 4.
    graph_1 = {
        'S': [('B', 1), ('C', 2), ('D', 2)],
        'B': [('D', 1), ('T', 1)],
        'C': [('B', 1), ('T', 1)],
        'D': [('B', 1), ('C', 1)],
        'T': []
    }
    cost, order = solve(graph_1, 'S', ['B', 'C', 'D'], 'T')
    assert cost == 4, f"Test 1 FAILED: expected 4, got {cost}"
    print(f"  Test 1 passed  cost={cost}  order={order}")

    # Test 2: Single relic. Optimal cost = 5.
    graph_2 = {
        'S': [('R', 3)],
        'R': [('T', 2)],
        'T': []
    }
    cost, order = solve(graph_2, 'S', ['R'], 'T')
    assert cost == 5, f"Test 2 FAILED: expected 5, got {cost}"
    print(f"  Test 2 passed  cost={cost}  order={order}")

    # Test 3: No valid path to exit. Must return (inf, []).
    graph_3 = {
        'S': [('R', 1)],
        'R': [],
        'T': []
    }
    cost, order = solve(graph_3, 'S', ['R'], 'T')
    assert cost == float('inf'), f"Test 3 FAILED: expected inf, got {cost}"
    print(f"  Test 3 passed  cost={cost}")

    # Test 4: Relics reachable only through intermediate rooms.
    # Optimal cost = 6.
    graph_4 = {
        'S': [('X', 1)],
        'X': [('R1', 2), ('R2', 5)],
        'R1': [('Y', 1)],
        'Y': [('R2', 1)],
        'R2': [('T', 1)],
        'T': []
    }
    cost, order = solve(graph_4, 'S', ['R1', 'R2'], 'T')
    assert cost == 6, f"Test 4 FAILED: expected 6, got {cost}"
    print(f"  Test 4 passed  cost={cost}  order={order}")

    # Test 5: Explanation functions must return non-placeholder strings.
    for fn in [explain_problem, dijkstra_invariant_check, explain_search]:
        result = fn()
        assert isinstance(result, str) and result != "TODO" and len(result) > 20, \
            f"Test 5 FAILED: {fn.__name__} returned placeholder or empty string"
    print("  Test 5 passed  explanation functions are non-empty")

    print("\nAll provided tests passed.")

if __name__ == "__main__":
    _run_tests()