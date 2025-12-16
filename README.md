# 🚚 Delivery Route Optimization using Nearest Neighbor Heuristic

## 🌟 Project Overview

This project addresses a fundamental challenge in logistics: **finding an efficient route for a delivery truck to visit multiple customer locations and return to the starting warehouse.**

Since finding the absolute optimal path (known as the Traveling Salesman Problem or TSP) is computationally intensive for large data sets, this solution implements the **Nearest Neighbor Greedy Heuristic**.

This heuristic provides a fast and highly effective solution by selecting the closest unvisited location at every step, ensuring all orders are processed efficiently.

## 🛠️ Technology Stack

| Component | Role |
| :--- | :--- |
| **Python** | Core programming language. |
| **NetworkX** | Used as the robust **Graph data structure** to model the roads and distances between delivery addresses. |
| **Heuristic Algorithm** | **Nearest Neighbor** (a greedy algorithm) is implemented to calculate the delivery sequence. |
| **unittest** | Python's standard library for module testing and verification. |

## 🧠 Core Algorithm Logic

The `greedy_nearest_neighbor_nx` function works as follows:

1.  **Start:** Begins at the defined `start_node` (Warehouse).
2.  **Iteration:** In a loop, it checks all pending orders.
3.  **Decision:** It selects the order that has the minimum direct **cost/distance (weight)** from the `current_location`.
4.  **Move:** The route and total cost are updated, and the truck moves to the new location.
5.  **Return:** Once all orders are delivered, the truck calculates and includes the cost of returning to the `start_node`. 

## 🚀 Getting Started

Follow these steps to set up and run the project:

### Prerequisites

You need Python 3.x installed.

### Installation

1.  Clone the repository:
    ```bash
    git clone [YOUR_REPO_URL]
    cd delivery_router
    ```

2.  Install required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Run Tests

Execute the unit tests to verify the routing logic:

```bash
python run_test.py  