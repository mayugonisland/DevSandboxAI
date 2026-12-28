# test_devsandboxai.py
"""
Tests for DevSandboxAI module.
"""

import unittest
from devsandboxai import DevSandboxAI

class TestDevSandboxAI(unittest.TestCase):
    """Test cases for DevSandboxAI class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DevSandboxAI()
        self.assertIsInstance(instance, DevSandboxAI)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DevSandboxAI()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
