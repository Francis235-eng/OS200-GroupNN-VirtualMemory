# Author: Elisha Sedudzi Norvor | Index: 225CS0200017 | Unit Tests for Module 1

import unittest
from modules.module1_tlb import simulate_tlb_translation

class TestModule1TLB(unittest.TestCase):
    def test_hand_worked_tlb_example(self):
        page_table = {1: 5, 2: 8}
        addresses = [1024, 1050, 2048]

        res = simulate_tlb_translation(
            logical_addresses=addresses,
            page_size=1024,
            page_table=page_table,
            tlb_size=2,
            tlb_access_ns=10,
            memory_access_ns=100,
        )

        self.assertEqual(res["tlb_hits"], 1)
        self.assertEqual(res["tlb_misses"], 2)
        self.assertEqual(res["steps"][1]["Physical Address"], 5146)
        self.assertEqual(res["emat_ns"], 176.67)

if __name__ == "__main__":
    unittest.main()