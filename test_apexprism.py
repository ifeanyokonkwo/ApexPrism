# test_apexprism.py
"""
Tests for ApexPrism module.
"""

import unittest
from apexprism import ApexPrism

class TestApexPrism(unittest.TestCase):
    """Test cases for ApexPrism class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ApexPrism()
        self.assertIsInstance(instance, ApexPrism)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ApexPrism()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
