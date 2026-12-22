"""Explicit unit conversions and screening calculations for AeroDesign.

Run as a converter, or import the SI helpers. See aero-knowledge/07-design-formulas.md.
"""

import argparse
import math
from typing import NamedTuple, Optional


G0 = 9.80665
LBM = 0.45359237
LBF = LBM * G0
FT = 0.3048
HP = 550 * FT * LBF
SLUG = LBF / FT
HOUR = 3600

# Values are multipliers to the group's SI base. Never infer gravity from "lb".
UNITS = {
    "mass": {"kg": 1, "lbm": LBM, "slug": SLUG},
    "force": {"N": 1, "kN": 1000, "lbf": LBF, "kgf": G0},
    "length": {"m": 1, "ft": FT, "in": FT / 12, "km": 1000, "nmi": 1852, "mi": 5280 * FT},
    "area": {"m2": 1, "ft2": FT**2, "in2": (FT / 12)**2},
    "volume": {"m3": 1, "L": 0.001, "ft3": FT**3, "USgal": 0.003785411784, "Impgal": 0.00454609},
    "speed": {"m/s": 1, "ft/s": FT, "kt": 1852 / HOUR, "km/h": 1 / 3.6, "ft/min": FT / 60},
    "time": {"s": 1, "min": 60, "h": HOUR},
    "density": {"kg/m3": 1, "slug/ft3": SLUG / FT**3, "lbm/ft3": LBM / FT**3, "kg/L": 1000},
    "pressure": {"Pa": 1, "N/m2": 1, "kPa": 1000, "lbf/ft2": LBF / FT**2, "psi": LBF / (FT / 12)**2},
    "mass/area": {"kg/m2": 1, "lbm/ft2": LBM / FT**2},
    "power": {"W": 1, "kW": 1000, "hp": HP},
    "power/mass": {"W/kg": 1, "kW/kg": 1000, "hp/lbm": HP / LBM},
    "power/weight": {"W/N": 1, "hp/lbf": HP / LBF},
    "energy": {"J": 1, "Wh": HOUR, "kWh": 1000 * HOUR},
    "specific energy": {"J/kg": 1, "Wh/kg": HOUR, "kWh/kg": 1000 * HOUR},
    "TSFC": {"kg/(N*s)": 1, "kg/(N*h)": 1 / HOUR, "lbm/(lbf*h)": LBM / (LBF * HOUR)},
    "BSFC": {"kg/J": 1, "kg/kWh": 1 / 3.6e6, "g/kWh": 1 / 3.6e9, "lbm/(hp*h)": LBM / (HP * HOUR)},
}


def convert(value, source, target):
    """Convert within a group only. TSFC and BSFC are mass-based here."""
    if not math.isfinite(value):
        raise ValueError("value must be finite")
    for group in UNITS.values():
        if source in group and target in group:
            result = value * (group[source] / group[target])
            if not math.isfinite(result):
                raise ValueError("converted value is out of range")
            return result
    raise ValueError(f"unknown or incompatible units: {source} -> {target}. "
                     "Use lbm for mass, lbf for force. See --help for allowed pairs.")


def _positive(**values):
    for name, value in values.items():
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be positive and finite")


class Atmosphere(NamedTuple):
    temperature_k: float
    pressure_pa: float
    density_kg_m3: float
    sound_speed_m_s: float


def isa(height_m):
    """Dry standard atmosphere, geopotential height in [0, 20000] m."""
    if not 0 <= height_m <= 20000:
        raise ValueError("geopotential height must be in [0, 20000] m")
    gas_r = 287.05287
    temp = 288.15 - 0.0065 * min(height_m, 11000)
    pressure = 101325 * (temp / 288.15) ** (G0 / (gas_r * 0.0065))
    if height_m > 11000:
        pressure *= math.exp(-G0 * (height_m - 11000) / (gas_r * temp))
    return Atmosphere(temp, pressure, pressure / (gas_r * temp), math.sqrt(1.4 * gas_r * temp))


class PolarSpeeds(NamedTuple):
    minimum_drag_m_s: float
    minimum_power_m_s: float
    jet_range_m_s: float


def polar_speeds(weight_n, area_m2, density_kg_m3, cd0, k):
    """Unconstrained TAS optima for a parabolic polar at one weight and altitude."""
    _positive(weight=weight_n, area=area_m2, density=density_kg_m3, cd0=cd0, k=k)
    v = math.sqrt(2 * weight_n / (density_kg_m3 * area_m2)) * (k / cd0) ** 0.25
    return PolarSpeeds(v, v / 3**0.25, v * 3**0.25)


def _segment_factor(ld, end_fraction):
    _positive(lift_to_drag=ld)
    if not 0 < end_fraction <= 1:
        raise ValueError("end/start weight ratio must be in (0, 1]")
    return -ld * math.log(end_fraction)


def jet_range_m(tas_m_s, ld, end_fraction, tsfc, unit):
    """Still air, constant TAS, L/D and fuel mass flow per unit thrust."""
    _positive(tas=tas_m_s, tsfc=tsfc)
    c_t = G0 * convert(tsfc, unit, "kg/(N*s)")
    return tas_m_s * _segment_factor(ld, end_fraction) / c_t


def prop_range_m(eta_prop, ld, end_fraction, bsfc, unit):
    """Still air, constant efficiency, L/D and fuel mass flow per shaft power."""
    _positive(bsfc=bsfc)
    if not 0 < eta_prop <= 1:
        raise ValueError("propeller efficiency must be in (0, 1]")
    c_p = G0 * convert(bsfc, unit, "kg/J")
    return eta_prop * _segment_factor(ld, end_fraction) / c_p


class BatteryBounds(NamedTuple):
    energy_kg: float
    power_kg: Optional[float]

    @property
    def minimum_kg(self):
        if self.power_kg is None:
            return None
        return max(self.energy_kg, self.power_kg)


def battery_mass_bounds(segments, pack_wh_kg, usable_fraction):
    """Pack mass bounds for a sequence of constant-power segments.

    Each segment is (hours, shaft kW, pack-to-shaft eta, pack-side auxiliary kW,
    allowable pack kW/kg for that duration and condition). Use None for an
    unknown power rating. A missing rating leaves the power check unresolved.
    """
    _positive(pack_specific_energy=pack_wh_kg)
    if not 0 < usable_fraction <= 1:
        raise ValueError("usable pack fraction must be in (0, 1]")
    energy_wh = 0.0
    power_kg = 0.0
    for hours, shaft_kw, eta, aux_kw, allowable_kw_kg in segments:
        _positive(duration=hours)
        if not 0 < eta <= 1:
            raise ValueError("pack-to-shaft efficiency must be in (0, 1]")
        if not all(math.isfinite(p) and p >= 0 for p in (shaft_kw, aux_kw)):
            raise ValueError("power must be finite and nonnegative")
        pack_kw = shaft_kw / eta + aux_kw
        energy_wh += 1000 * hours * pack_kw
        if allowable_kw_kg is None:
            power_kg = None
        else:
            _positive(allowable_pack_power=allowable_kw_kg)
            if power_kg is not None:
                power_kg = max(power_kg, pack_kw / allowable_kw_kg)
    _positive(required_energy=energy_wh)
    return BatteryBounds(energy_wh / (pack_wh_kg * usable_fraction), power_kg)


def main():
    parser = argparse.ArgumentParser(
        description="Convert units within a single group. Quote names containing parentheses.",
        epilog="\n".join(f"{kind}: {', '.join(group)}" for kind, group in UNITS.items()),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("value", type=float)
    parser.add_argument("source")
    parser.add_argument("target")
    args = parser.parse_args()
    try:
        result = convert(args.value, args.source, args.target)
    except ValueError as error:
        parser.error(str(error))
    print(f"{result:.12g} {args.target}")


if __name__ == "__main__":
    main()
