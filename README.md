# Programming Assignment 3 – Algorithms and Data Structures

## Overview

This project implements fundamental graph algorithms and sorting techniques as part of the Algorithms and Data Structures course (1dv018). It consists of four assignments covering hybrid sorting, graph representations, graph traversal algorithms, and shortest path finding.

## Project Contents

- **Assignment 1**: Hybrid Quicksort – Combines quicksort with heapsort to optimize performance by switching algorithms based on recursion depth.
- **Assignment 2**: Graph ADT – Implements both directed and undirected graphs using adjacency lists.
- **Assignment 3**: Graph Traversal – Implements Breadth-First Search (BFS) and Depth-First Search (DFS) to find paths between nodes.
- **Assignment 4**: Dijkstra's Algorithm – Finds shortest paths in weighted graphs.

## Getting Started

### Prerequisites

- Python 3.7 or higher
- (Optional) `matplotlib` and `networkx` for visualizations

### Installation

1. **Navigate to the project directory:**
    ```bash
    cd programmeringsuppgift3
    ```

2. **Create a virtual environment (first time only):**
    ```bash
    python3 -m venv .venv
    ```

3. **Activate the virtual environment:**
    - macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```
    - Windows:
      ```bash
      .venv\Scripts\activate
      ```

4. **Install dependencies (optional, for visualizations):**
    ```bash
    pip install matplotlib networkx
    ```

### Running the Programs

From the `programmeringsuppgift3` directory, run:

```bash
python3 uppgift1/main.py      # Hybrid Quicksort
python3 -m uppgift2.main      # Graph ADT
python3 uppgift3/main.py      # BFS and DFS
python3 uppgift4/main.py      # Dijkstra's Algorithm
```

## Project Structure

```
programmeringsuppgift3/
├── uppgift1/          # Hybrid sorting implementation
├── uppgift2/          # Graph data structures
├── uppgift3/          # Graph traversal (BFS/DFS)
├── uppgift4/          # Shortest path (Dijkstra)
└── README.md
```

## Key Features

- **Efficient Sorting**: Hybrid algorithm that adapts to input characteristics.
- **Graph Operations**: Add/remove edges, query node relationships.
- **Path Finding**: Multiple algorithms to find routes in graphs.
- **Weighted Graphs**: Support for edges with custom weights.
- **Iterator Support**: Traverse paths node by node.

## Author

Elsa Gas Wikström

October 27, 2025