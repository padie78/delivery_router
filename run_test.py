# File: delivery_router/run_test.py
import unittest

if __name__ == '__main__':
    # Discover and run tests within the 'tests' folder
    test_loader = unittest.TestLoader()
    test_suite = test_loader.discover('tests')
    
    # Run the test suite with detailed output
    test_runner = unittest.TextTestRunner(verbosity=2)
    test_runner.run(test_suite)