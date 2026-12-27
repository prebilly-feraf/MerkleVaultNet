# test_merklevaultnet.py
"""
Tests for MerkleVaultNet module.
"""

import unittest
from merklevaultnet import MerkleVaultNet

class TestMerkleVaultNet(unittest.TestCase):
    """Test cases for MerkleVaultNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MerkleVaultNet()
        self.assertIsInstance(instance, MerkleVaultNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MerkleVaultNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
