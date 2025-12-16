# File: delivery_router/src/routing_algorithm.py
import networkx as nx

def build_graph(data_graph: dict) -> nx.Graph:
    """
    Builds a NetworkX Graph object from a dictionary structure.
    
    :param data_graph: Dictionary representing direct connections and weights.
    :return: A NetworkX Graph object.
    """
    G = nx.Graph()
    for source, neighbors in data_graph.items():
        for target, weight in neighbors.items():
            # Add edge with 'weight' attribute
            G.add_edge(source, target, weight=weight)
    print('Graph:', G.edges(data=True))
    return G

def greedy_nearest_neighbor_nx(graph_nx: nx.Graph, start_node: str, orders: list) -> tuple:
    """
    Calculates a heuristic route for the TSP (Traveling Salesman Problem)
    by visiting all orders and returning to the start node, using the 
    Nearest Neighbor approach on a NetworkX graph.

    :param graph_nx: The NetworkX Graph object with weighted edges.
    :param start_node: Starting node (e.g., 'Warehouse').
    :param orders: List of nodes to visit (e.g., ['House A', 'House C', ...])
    :return: A tuple (total_cost, route_list) or (None, Error Message)
    """

    # 1. Initialization
    optimal_route = [start_node]
    total_cost = 0
    # Use a set for efficient removal of visited orders
    pending_orders = set(orders)
    current_location = start_node

    # 2. Delivery Loop
    while pending_orders:

        next_order = None
        min_distance = float('inf')

        # Find the nearest neighbor among the pending orders
        for neighbor in pending_orders:
            
            # Use NetworkX to query the direct distance (edge weight)
            try:
                # Access the 'weight' attribute of the edge
                distance = graph_nx[current_location][neighbor]['weight']
                
                if distance < min_distance:
                    min_distance = distance
                    next_order = neighbor
                    
            except KeyError:
                # No direct edge found, skip to the next neighbor
                continue

        # 3. Move to the Found Neighbor
        if next_order is None:
            # Check if any order was reachable
            return None, f"Error: Cannot reach any pending order from {current_location}. Disconnected graph."

        # Update route and cost
        optimal_route.append(next_order)
        total_cost += min_distance

        # Update state
        current_location = next_order
        pending_orders.remove(next_order)

    # 4. Return to the Warehouse (Start Node)
    # Cost to return to the start node
    if graph_nx.has_edge(current_location, start_node):
        return_cost = graph_nx[current_location][start_node]['weight']
        total_cost += return_cost
        optimal_route.append(start_node)
    else:
        # Check if the final stop can return to the start node
        return None, f"Error: The final stop ({current_location}) cannot return to {start_node}."

    return total_cost, optimal_route