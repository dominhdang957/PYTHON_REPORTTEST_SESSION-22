
import unittest
from main import calculate_energy_financials


class TestEnergyFinancials(unittest.TestCase):

    def test_under_discount_threshold(self):
        devices = [
            {
                'id': 'M01',
                'location': 'A',
                'old_index': 1000,
                'new_index': 6000,
                'status': 'Normal'
            }
        ]

        result = calculate_energy_financials(devices)

        self.assertEqual(
            result,
            (5000, 0, 15000000)
        )

    def test_reach_discount_threshold(self):
        devices = [
            {
                'id': 'M01',
                'location': 'A',
                'old_index': 0,
                'new_index': 30000,
                'status': 'Normal'
            },
            {
                'id': 'M02',
                'location': 'B',
                'old_index': 0,
                'new_index': 25000,
                'status': 'Normal'
            }
        ]

        result = calculate_energy_financials(devices)

        self.assertEqual(
            result,
            (55000, 3, 160050000)
        )

    def test_empty_device_list(self):
        devices = []

        result = calculate_energy_financials(devices)

        self.assertEqual(
            result,
            (0, 0, 0)
        )


if __name__ == "__main__":
    unittest.main()

