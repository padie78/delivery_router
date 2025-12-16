# File: delivery_router/tests/test_routing.py
import unittest
# Import functions from the created module
from src.routing_algorithm import greedy_nearest_neighbor_nx, build_graph

class TestDeliveryRouter(unittest.TestCase):
    
    # Define the test graph once for all tests
    def setUp(self):
        self.data_graph = {
            'Warehouse': {'House A': 2, 'House B': 10, 'House C': 6},
            'House A': {'Warehouse': 2, 'House B': 4, 'House C': 1},
            'House B': {'Warehouse': 10, 'House A': 4, 'House C': 3},
            'House C': {'Warehouse': 6, 'House A': 1, 'House B': 3}
        }
        self.graph_nx = build_graph(self.data_graph)
        self.start_node = 'Warehouse'

    def test_basic_route_and_cost(self):
        """Tests the shortest route with 2 orders and return."""
        
        # Expected result from our manual tracing: Warehouse -> C -> B -> Warehouse
        orders = ['House C', 'House B']
        expected_cost = 19  # (6 + 3 + 10)
        expected_route = ['Warehouse', 'House C', 'House B', 'Warehouse']

        cost, route = greedy_nearest_neighbor_nx(self.graph_nx, self.start_node, orders)
        print("cost: " , cost, 'route: ', route)

        self.assertEqual(cost, expected_cost, "The total cost does not match the expected value.")
        self.assertEqual(route, expected_route, "The calculated route does not match the expected order.")

    def test_single_order(self):
        """Tests with a single order and return."""
        orders = ['House A']
        # Expected: Warehouse -> A -> Warehouse (2 + 2)
        expected_cost = 4
        expected_route = ['Warehouse', 'House A', 'Warehouse']

        cost, route = greedy_nearest_neighbor_nx(self.graph_nx, self.start_node, orders)
        print("cost: " , cost, 'route: ', route)

        self.assertEqual(cost, expected_cost)
        self.assertEqual(route, expected_route)

    def test_no_orders(self):
        """Tests with an empty list of orders."""
        orders = []
        expected_cost = 0
        expected_route = ['Warehouse']

        cost, route = greedy_nearest_neighbor_nx(self.graph_nx, self.start_node, orders)
        print("cost: " , cost, 'route: ', route)

        self.assertEqual(cost, expected_cost)
        self.assertEqual(route, expected_route)

if __name__ == '__main__':
    unittest.main()