# Development Log – The Torchbearer

**Student Name:** Joshua Sherrod
**Student ID:** 

---

## Entry 1 – [May 8, 2026]: Initial Plan

I will begin by implementing Dijkstra's algorithm to determine the shortest distance / cheapest fuel cost between the entrance, relic chambers, and the exit. This way, I can call Dijkstra's algorithm multiple times to figure out the best order to visit all of the relic chambers. I expect the search logic to be the most challenging since it will be difficult to make sure I visit each chamber before going to the exit while minimizing my fuel cost.

---

## Entry 2 – [May 9, 2026]: [Design Change]

When I first drafted my _explore function, I was passing the relics_visited_order
list to the next recursive call by itself. I later noticed that this was wrong because lists are mutable so adding a relic to the path in one branch was actually adding it to all of the other branches as well, skewing the path history.

To fix this, I made it pass a new copy of the list for each branch. This makes sure each path is isolated and the backtracking returns the state to its original form before going to the next relic.

---

## Entry 3 – [May 12, 2026]: [Fixing Mistakes]

I encountered a bug where my relics list was getting messed up because the list was
being shared with the search. After switching to backtracking, the code adds a relic to the path, checks it, then removes it before trying the next relic. This improves
my search as well as cleans memory.

---

## Entry 4 – [May 14, 2026]: Post-Implementation Reflection

If I had more time, I would try to improve the pruning portion of the project. I think ending once a partial path exceeds the current minimum fuel cost is good, but
it could be even better if it were able to estimate the remaining fuel cost which
would make it skip bad paths even sooner. Overall, this project really pushed me
out of my comfort zone and I'm happy with how it turned out. 

---

## Final Entry – [May 14, 2026]: Time Estimate

| Part | Estimated Hours |
|---|---|
| Part 1: Problem Analysis | 30 min |
| Part 2: Precomputation Design | 4 hrs |
| Part 3: Algorithm Correctness | 1 hr |
| Part 4: Search Design | 2 hrs |
| Part 5: State and Search Space | 1 hr |
| Part 6: Pruning | 1 hr |
| Part 7: Implementation | 3 hrs |
| README and DEVLOG writing | 2 hrs |
| **Total** | 14.5 hrs |