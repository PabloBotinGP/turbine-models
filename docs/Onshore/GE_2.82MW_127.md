# GE_2.82MW_127

## Link to CSV File

The .csv file can be found online in the GitHub at [turbine_models/data/Onshore/GE_2.82MW_127.csv](https://github.com/NatLabRockies/turbine-models/tree/main/turbine_models/data/Onshore/GE_2.82MW_127.csv)

## Key Parameters

| Item               | Value                     | Units    |
|:-------------------|:--------------------------|:---------|
| Name               | GE_2.82MW_127             | N/A      |
| Nickname           | GE_2.82-127               | N/A      |
| Rated Power        | 2820                      | kW       |
| Rated Wind Speed   |                           | m/s      |
| Cut-in Wind Speed  | 3                         | m/s      |
| Cut-out Wind Speed | 30                        | m/s      |
| Rotor Diameter     | 127                       | m        |
| Hub Height         | 89                        | m        |
| Drivetrain         |                           | N/A      |
| Control            |                           | N/A      |
| IEC Class          | S                         | N/A      |
| Group              | Onshore                   | N/A      |
| Power Curve File   | Onshore/GE_2.82MW_127.csv | N/A      |
| Manufacturer       | GE Vernova                | N/A      |
| Origin             | commercially available    | N/A      |
| Power Curve Type   | theoretical               | N/A      |
| Tip Speed Ratio    |                           | Unitless |

## Source of the Power Curve

**This power curve is synthetic. It is not manufacturer or measured data.**

It is rescaled from the GE 1.5sle curve in the SAM turbine library [2], the entry of the same or a related manufacturer with the closest specific power among those with a peak power coefficient between 0.43 and 0.593. Both turbines are assumed to have the same power coefficient, so the curves differ only through specific power (rated power divided by rotor area):

| | Base turbine | This turbine |
|:--|:--|:--|
| Rated power | 1500 kW | 2820 kW |
| Rotor diameter | 77 m | 127 m |
| Specific power | 322 W/m² | 223 W/m² |

* Wind speeds are multiplied by 0.8841, the cube root of the specific power ratio.
* Power is multiplied by 1.8800, the ratio of rated powers.

The cut-in (3 m/s) and cut-out (30 m/s) wind speeds come from the manufacturer [3]. Rated power is held up to cut-out. The manufacturer lists this turbine as 2.8 MW-127m; the 2820 kW rating comes from the U.S. Wind Turbine Database [1].

Rated power, rotor diameter and hub height come from the U.S. Wind Turbine Database [1]. The hub height is the most common one in ERCOT. This entry also covers these close variants: 2.77-127, 2.8-127.

## Power Curve

![power curve](../images/Onshore/GE_2.82MW_127_power_curve_kw.png)

## Cp Curve

![Cp curve](../images/Onshore/GE_2.82MW_127_cp_curve.png)

## References

1. Hoen, B.D., Diffendorfer, J.E., Rand, J.T., Kramer, L.A., Garrity, C.P., and Hunt, H.E., 2018, *United States Wind Turbine Database* V9.1 (September 28, 2026): U.S. Geological Survey, American Clean Power Association, and Lawrence Berkeley National Laboratory data release, https://doi.org/10.5066/F7TX3DN0. Accessed December 28, 2026.
2. System Advisor Model (SAM), *Wind Turbines library*, entry "GE 1.5sle". Copyright 2019 Alliance for Sustainable Energy, LLC, BSD 3-Clause License. https://github.com/NREL/SAM/blob/6784bdf1235354c1909e4ead8a5e5b9ad83728a9/deploy/libraries/Wind%20Turbines.csv. Accessed December 28, 2026.
3. GE Vernova. *3 MW Onshore Wind Turbine*. https://www.gevernova.com/wind-power/wind-turbines/onshore-wind-turbines-3mw. Accessed December 28, 2026.
