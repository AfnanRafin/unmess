import unittest

from examples import shipping_after, shipping_before


class ShippingExampleTest(unittest.TestCase):
    def test_both_entry_points_keep_the_shipping_rule(self):
        cases = [(0, True, 0), (49.99, False, 5), (50, False, 0), (51, False, 0)]
        for module in (shipping_before, shipping_after):
            for entry_point in (module.web_shipping, module.phone_shipping):
                for subtotal, member, expected in cases:
                    with self.subTest(example=module.__name__, entry=entry_point.__name__,
                                      subtotal=subtotal, member=member):
                        self.assertEqual(entry_point(subtotal, member), expected)
