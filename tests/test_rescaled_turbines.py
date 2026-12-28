"""Checks on the synthetic curves of commercial onshore turbines."""
import numpy as np
import pytest

from turbine_models import Turbines
from turbine_models.supported_turbines import supported_turbines
from turbine_models.tools.interface_tools import get_pysam_turbine_specs

# nickname: (rated power [kW], rotor diameter [m]), from the US Wind Turbine Database
TURBINES = {
    "GE_2.82-127": (2820, 127),
    "GE_2.5-127": (2520, 127),
    "Nordex_AW125-3000": (3000, 125),
    "GE_1.85-87": (1850, 87),
    "Vestas_V120-2.2": (2200, 120),
    "GE_2.3-116": (2300, 116),
    "Vestas_V150-4.2": (4200, 150),
    "Nordex_N149-4.8": (4800, 149),
    "GE_1.6-91": (1600, 91),
    "SG_5.0-145": (5000, 145),
    "GE_2.5-116": (2500, 116),
    "Vestas_V136-3.6": (3600, 136),
    "Vestas_V163-4.5": (4500, 163),
    "GE_1.5-87": (1500, 87),
    "GE_3.4-140": (3400, 140),
    "GE_2.4-107": (2400, 107),
    "SG_3.465-132": (3550, 132),
    "GE_1.715-103": (1715, 103),
    "GE_2.0-116": (2000, 116),
    "GE_1.5-91": (1500, 91),
}


@pytest.fixture(params=TURBINES)
def turbine(request):
    return request.param, Turbines().specs(request.param)


def test_specs(turbine):
    nickname, specs = turbine
    assert (specs["rated_power"], specs["rotor_diameter"]) == TURBINES[nickname]
    assert specs["nickname"] == nickname
    assert specs["name"] == supported_turbines[nickname]
    assert specs["power_curve_file"] == f"Onshore/{specs['name']}.csv"
    assert specs["power_curve_type"] == "theoretical"
    assert "not manufacturer data" in specs["notes"]
    assert specs["reference_links"]
    assert specs["power_curve"].equals(Turbines().specs(specs["name"])["power_curve"])


def test_power_curve(turbine):
    _, specs = turbine
    wind_speed, power, cp = specs["power_curve"].to_numpy().T
    rated = specs["rated_power"]
    cut_in = specs["cut_in_wind_speed"] or 0
    cut_out = specs["cut_out_wind_speed"] or wind_speed[-2]

    assert np.all(np.diff(wind_speed) > 0)
    assert power.min() == 0 and power.max() == rated
    assert np.all(np.diff(power[wind_speed <= cut_out]) >= 0)
    assert np.all(power[(wind_speed < cut_in) | (wind_speed > cut_out)] == 0)
    assert power[wind_speed == cut_out] == rated

    # Cp column agrees with power, and stays below the Betz limit
    wind_power = 0.5 * 1.225 * np.pi * specs["rotor_diameter"] ** 2 / 4 * wind_speed**3 / 1000
    np.testing.assert_allclose(cp * wind_power, power, atol=1e-4 * wind_power.max())
    assert cp.max() < 0.593


def test_pysam_specs(turbine):
    nickname, specs = turbine
    pysam_specs = get_pysam_turbine_specs(nickname)
    assert pysam_specs["wind_turbine_rotor_diameter"] == specs["rotor_diameter"]
    assert max(pysam_specs["wind_turbine_powercurve_powerout"]) == specs["rated_power"]
