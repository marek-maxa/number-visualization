import math
import unittest

from number_visualization.core import ExpressionError, generate_points, parse_expression


class ExpressionTests(unittest.TestCase):
    def test_parses_common_math_expression(self) -> None:
        self.assertAlmostEqual(parse_expression("1/pi"), 1 / math.pi)
        self.assertAlmostEqual(parse_expression("(1+sqrt(5))/2"), (1 + math.sqrt(5)) / 2)

    def test_rejects_unsafe_or_unusable_expression(self) -> None:
        for expression in ("__import__('os').system('echo unsafe')", "10**400", "1/0"):
            with self.assertRaises(ExpressionError):
                parse_expression(expression)


class PointGenerationTests(unittest.TestCase):
    def test_generates_requested_number_of_points(self) -> None:
        points = list(
            generate_points(
                0,
                0,
                initial_radius=10,
                turn_ratio=0.25,
                radius_step=2,
                count=8,
            )
        )

        self.assertEqual(len(points), 8)

    def test_radius_grows_after_completed_turn(self) -> None:
        points = list(
            generate_points(
                0,
                0,
                initial_radius=10,
                turn_ratio=1 / 10,
                radius_step=2,
                count=11,
            )
        )
        first_radius = math.hypot(*points[0])
        last_radius = math.hypot(*points[-1])

        self.assertAlmostEqual(first_radius, 10)
        self.assertAlmostEqual(last_radius, 12)


if __name__ == "__main__":
    unittest.main()
