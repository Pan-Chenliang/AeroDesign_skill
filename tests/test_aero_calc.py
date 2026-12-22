"""Regression examples for the SI helpers. Run from the checkout root."""

import math
import unittest

from scripts.aero_calc import (
    G0, battery_mass_bounds, convert, isa, jet_range_m, polar_speeds, prop_range_m,
)


class Units(unittest.TestCase):
    def test_mechanical_horsepower(self):
        self.assertAlmostEqual(convert(1, "hp", "W"), 745.699872, places=6)
        self.assertAlmostEqual(convert(1, "hp/lbm", "kW/kg"), 1.643986806)
        self.assertAlmostEqual(convert(1, "hp/lbf", "W/N"), 167.64)

    def test_mass_and_weight(self):
        self.assertAlmostEqual(convert(1, "lbm", "kg"), 0.45359237)
        self.assertAlmostEqual(convert(1, "lbf", "N"), 4.448221615)
        self.assertAlmostEqual(convert(1, "slug", "kg"), 14.593903, places=6)
        self.assertAlmostEqual(convert(120, "lbf/ft2", "Pa"), 5745.631, places=3)

    def test_airspeed_and_volume(self):
        self.assertAlmostEqual(convert(1, "kt", "m/s") * 3600, 1852)
        self.assertAlmostEqual(convert(100, "ft/min", "m/s"), 0.508)
        self.assertAlmostEqual(convert(1, "USgal", "L"), 3.785411784)
        self.assertAlmostEqual(convert(1, "Impgal", "L"), 4.54609)

    def test_dynamic_pressure_in_two_unit_systems(self):
        speed = convert(125, "kt", "ft/s")
        rho = convert(1.225, "kg/m3", "slug/ft3")
        q_us = 0.5 * rho * speed**2
        self.assertAlmostEqual(convert(q_us, "lbf/ft2", "Pa"), 0.5 * 1.225 * (125 * 1.852 / 3.6)**2)

    def test_empty_fraction_uses_original_pound_fit(self):
        pounds = convert(1200, "kg", "lbm")
        fraction = 2.36 * pounds**-0.18
        self.assertAlmostEqual(fraction, 0.571293407)
        self.assertAlmostEqual(fraction, 2.04697169 * 1200**-0.18)
        self.assertAlmostEqual(1200 * (2.36 * 1200**-0.18 - fraction), 104.84, places=2)

    def test_reject_ambiguous_and_incompatible_units(self):
        for source, target in [("lb", "N"), ("lbm", "lbf"), ("kg", "N"), ("kg/m2", "Pa"),
                               ("hp/lbm", "W/N"), ("kg/kWh", "kg/(N*s)"), ("Mach", "kt")]:
            with self.subTest(source=source, target=target), self.assertRaises(ValueError):
                convert(1, source, target)
        with self.assertRaises(ValueError):
            convert(math.nan, "kg", "lbm")
        with self.assertRaises(ValueError):
            convert(1e308, "km", "m")


class Performance(unittest.TestCase):
    def test_atmosphere(self):
        for h, t, p, rho in [(0, 288.15, 101325, 1.225), (11000, 216.65, 22632.04, 0.363918),
                             (20000, 216.65, 5474.88, 0.088035)]:
            with self.subTest(height=h):
                air = isa(h)
                self.assertAlmostEqual(air.temperature_k, t)
                self.assertAlmostEqual(air.pressure_pa, p, places=2)
                self.assertAlmostEqual(air.density_kg_m3, rho, places=6)
        self.assertAlmostEqual(isa(0).sound_speed_m_s, 340.294, places=3)
        self.assertAlmostEqual(isa(11000.00001).pressure_pa, isa(10999.99999).pressure_pa, places=3)

    def test_speed_optima_against_neighboring_points(self):
        weight, area, rho, cd0, k = 12000, 16, 1.225, 0.025, 0.045
        speeds = polar_speeds(weight, area, rho, cd0, k)

        def drag(v):
            q_s = 0.5 * rho * v**2 * area
            return q_s * (cd0 + k * (weight / q_s)**2)

        for v, objective in [(speeds.minimum_drag_m_s, drag),
                             (speeds.minimum_power_m_s, lambda v: drag(v) * v),
                             (speeds.jet_range_m_s, lambda v: drag(v) / v)]:
            for scale in (0.999, 1.001):
                self.assertLess(objective(v), objective(v * scale))
        self.assertAlmostEqual(speeds.minimum_power_m_s / speeds.minimum_drag_m_s, 0.759836, places=6)

    def test_jet_range_matches_hourly_method(self):
        expected = (180 * 3600 / 0.5) * 15 * math.log(1.25)
        for tsfc, unit in [(0.5, "lbm/(lbf*h)"), (0.5 / G0, "kg/(N*h)"),
                           (0.5 / (G0 * 3600), "kg/(N*s)")]:
            self.assertAlmostEqual(jet_range_m(180, 15, 0.8, tsfc, unit), expected)

    def test_prop_range_matches_work_in_foot_pounds(self):
        expected = 0.8 * 12 * 550 * 3600 / 0.45 * math.log(1.25) * 0.3048
        for bsfc, unit in [(0.45, "lbm/(hp*h)"), (273.7248245, "g/kWh"), (0.2737248245, "kg/kWh")]:
            self.assertAlmostEqual(prop_range_m(0.8, 12, 0.8, bsfc, unit), expected, delta=0.01)

    def test_zero_burn_and_segment_composition(self):
        def distance(ratio):
            return jet_range_m(180, 15, ratio, 0.5, "lbm/(lbf*h)")

        self.assertEqual(distance(1), 0)
        self.assertAlmostEqual(distance(0.9) + distance(0.8), distance(0.72))

    def test_power_can_rule_out_an_energy_feasible_pack(self):
        segments = [(0.1, 45, 0.9, 1, 0.7), (0.4, 9, 0.9, 1, 0.3)]
        bounds = battery_mass_bounds(segments, 250, 0.8)
        self.assertAlmostEqual(bounds.energy_kg, 47.5)
        self.assertAlmostEqual(bounds.power_kg, 51 / 0.7)
        self.assertLess(bounds.energy_kg, 65)
        self.assertGreater(bounds.minimum_kg, 65)

    def test_power_limit_depends_on_duration(self):
        segments = [(0.1, 45, 0.9, 1, 1.0), (0.4, 9, 0.9, 1, 0.2)]
        self.assertAlmostEqual(battery_mass_bounds(segments, 250, 0.8).power_kg, 55)
        bounds = battery_mass_bounds([(0.5, 18, 0.9, 1, 1.0)], 250, 0.8)
        self.assertAlmostEqual(bounds.power_kg, 21)
        self.assertAlmostEqual(bounds.minimum_kg, 52.5)

    def test_missing_power_rating_is_not_a_pass(self):
        segments = [(0.1, 45, 0.9, 1, None), (0.4, 9, 0.9, 1, 0.3)]
        bounds = battery_mass_bounds(segments, 250, 0.8)
        self.assertAlmostEqual(bounds.energy_kg, 47.5)
        self.assertIsNone(bounds.power_kg)
        self.assertIsNone(bounds.minimum_kg)

    def test_out_of_domain(self):
        for h in (-1, 20001, math.nan):
            with self.assertRaises(ValueError):
                isa(h)
        for ratio in (0, -0.1, 1.01, math.nan):
            with self.assertRaises(ValueError):
                jet_range_m(180, 15, ratio, 0.5, "lbm/(lbf*h)")
        with self.assertRaises(ValueError):
            polar_speeds(12000, 16, 1.225, 0, 0.045)
        with self.assertRaises(ValueError):
            prop_range_m(1.1, 12, 0.8, 0.45, "lbm/(hp*h)")
        for segments in ([], [(0.5, 18, 0, 1, 0.3)], [(0.5, -1, 0.9, 0, 0.3)], [(0.5, 18, 0.9, 1, 0)]):
            with self.assertRaises(ValueError):
                battery_mass_bounds(segments, 250, 0.8)


if __name__ == "__main__":
    unittest.main()
