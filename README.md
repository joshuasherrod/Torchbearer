# The Torchbearer

**Student Name:** Joshua Sherrod
**Student ID:** 
**Course:** CS 460 – Algorithms | Spring 2026

---

## Part 1: Problem Analysis

- **Why a single shortest-path run from S is not enough:**
  We aren't trying to find a single shortest path from S to the exit, we're trying to find the most fuel-efficient path between each chamber to the exit. This will require multiple shortest-path runs.

- **What decision remains after all inter-location costs are known:**
  After all inter-location costs are known, we must decide in which order to visit each chamber before going to the exit.

- **Why this requires a search over orders (one sentence):**
  A search over orders is required because the graph is directed and the cost to visit different relic chambers changes based on your current location, so different chamber orders must be computed in order to find an overall minimum cost. 
---

## Part 2: Precomputation Design

### Part 2a: Source Selection

| Source Node Type | Why it is a source |
|---|---|
| Spawn | We must find the most fuel-efficient path from spawn to the first relic chamber |
| Relic Chambers | Each relic chamber becomes a new starting point to the next chamber or the exit |

### Part 2b: Distance Storage

| Property | Your answer |
|---|---|
| Data structure name | Nested Dictionary |
| What the keys represent | Outer keys = source noted, inner keys = destination nodes |
| What the values represent | Minimum fuel cost to travel between the 2 locations |
| Lookup time complexity | O(1) |
| Why O(1) lookup is possible | Hash tables allow dictionaries to find keys instantly, nested hash tables search in constant time |

### Part 2c: Precomputation Complexity

- **Number of Dijkstra runs:** k + 1, k = # of relics
- **Cost per run:** O(mlogn)
- **Total complexity:** (k relics + 1 spawn) x O(mlogn per run) = O((k + 1)mlogn)
- **Justification (one line):** In order to find all possible travel paths, we must run a shortest-path search from spawn to each relic chamber and the exit.

---

## Part 3: Algorithm Correctness

### Part 3a: What the Invariant Means

- **For nodes already finalized (in S):**
  The recorded distance is the shortest possible path

- **For nodes not yet finalized (not in S):**
  The recorded distance is only the best so far, it will be
  updated if a new shortest path is found

### Part 3b: Why Each Phase Holds

- **Initialization : why the invariant holds before iteration 1:**
  The source starts at 0 while the rest are infinity, no edges have been traversed yet.

- **Maintenance : why finalizing the min-dist node is always correct:**
  With non-negative weights, the current shortest path will never become longer

- **Termination : what the invariant guarantees when the algorithm ends:**
  All reachable nodes have their absolute minimum costs assigned

### Part 3c: Why This Matters for the Route Planner

  If we guaranteed the minimum distances, the search algorithm can accurately pick each possible relic sequence without choosing inefficient routes that waste fuel.

---

## Part 4: Search Design

### Why Greedy Fails

- **The failure mode:** 
Greedy would prioritize the closest relic without considering the total fuel cost.
- **Counter-example setup:**
The spawnpoint is 6 units to the right of Relic1 and 5 units to the left of Relic2 but the Exit is 2 unit to the right of Relic2
- **What greedy picks:**
Spawn>Relic2 (5), Relic2>Relic1 (11), Relic1>Exit (13)
- **What optimal picks:**
Spawn>Relic1 (6), Relic1>Relic2 (11), Relic2>Exit (2)
- **Why greedy loses:**
Going to Relic2 to save 1 unit of fuel cost 10 units of unecessary fuel throughout the whole trip. Needing to visit all relics makes greedy inefficient. 

### What the Algorithm Must Explore

The algorithm must explore every possible order of relic chambers to visit

---

## Part 5: State and Search Space

### Part 5a: State Representation

| Component | Variable name in code | Data type | Description |
|---|---|---|---|
| Current location | current_loc | node | where the torchbearer is located at any given time |
| Relics already collected | relics_visited_order | list | An ordered list to track the path of relics that have been collected |
| Fuel cost so far | cost_so_far | float | Total overall fuel cost for the current trip |

### Part 5b: Data Structure for Visited Relics

| Property | Your answer |
|---|---|
| Data structure chosen | set(for relics_remaining) |
| Operation: check if relic already collected | Time complexity: O(1) |
| Operation: mark a relic as collected | Time complexity: O(1) |
| Operation: unmark a relic (backtrack) | Time complexity: O(1) |
| Why this structure fits | Sets allow for quick search and removal which is important when an algorithm is constantly checking for visited relics |

### Part 5c: Worst-Case Search Space

- **Worst-case number of orders considered:** 
k!, k is the number of relics
- **Why:** 
the algorithms would be incredibly slow with more relics. It checks every possible order starting at k, then k-1, etc.

---

## Part 6: Pruning

### Part 6a: Best-So-Far Tracking

- **What is tracked:**
The best route with the lowest fuel cost is tracked
- **When it is used:**
Each new completed path is checked against the current best path
- **What it allows the algorithm to skip:**
It allows the algorithm to skip any partial path that already 
exceeds the current best path

### Part 6b: Lower Bound Estimation

- **What information is available at the current state:** 
The cost_so_far is the fuel spent from the spawnpoint to the current node 
and the set of remaining relics
- **What the lower bound accounts for:** 
The lower bound accounts for the cost of fuel used to reach the current relic
- **Why it never overestimates:** 
Fuel costs are always positive so it can't decrease by traveling further

### Part 6c: Pruning Correctness

- A partial path that already exceeds the fuel cost of the current best path is guaranteed to require more fuel to complete so we never risk skipping the optimal
solution

---

## References

- Lecture notes