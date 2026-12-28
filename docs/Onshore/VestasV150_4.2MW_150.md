# VestasV150_4.2MW_150

## Link to CSV File

The .csv file can be found online in the GitHub at [turbine_models/data/Onshore/VestasV150_4.2MW_150.csv](https://github.com/NatLabRockies/turbine-models/tree/main/turbine_models/data/Onshore/VestasV150_4.2MW_150.csv)

## Key Parameters

| Item               | Value                            | Units    |
|:-------------------|:---------------------------------|:---------|
| Name               | VestasV150_4.2MW_150             | N/A      |
| Nickname           | Vestas_V150-4.2                  | N/A      |
| Rated Power        | 4200                             | kW       |
| Rated Wind Speed   |                                  | m/s      |
| Cut-in Wind Speed  | 3                                | m/s      |
| Cut-out Wind Speed | 22.5                             | m/s      |
| Rotor Diameter     | 150                              | m        |
| Hub Height         | 105                              | m        |
| Drivetrain         |                                  | N/A      |
| Control            |                                  | N/A      |
| IEC Class          | IIIB                             | N/A      |
| Group              | Onshore                          | N/A      |
| Power Curve File   | Onshore/VestasV150_4.2MW_150.csv | N/A      |
| Manufacturer       | Vestas                           | N/A      |
| Origin             | commercially available           | N/A      |
| Power Curve Type   | theoretical                      | N/A      |
| Tip Speed Ratio    |                                  | Unitless |

## Source of the Power Curve

**This power curve is synthetic. It is not manufacturer or measured data.**

It is rescaled from the Vestas V100-1.8 curve in the SAM turbine library [2], the entry of the same or a related manufacturer with the closest specific power among those with a peak power coefficient between 0.43 and 0.593. Both turbines are assumed to have the same power coefficient, so the curves differ only through specific power (rated power divided by rotor area):

| | Base turbine | This turbine |
|:--|:--|:--|
| Rated power | 1800 kW | 4200 kW |
| Rotor diameter | 100 m | 150 m |
| Specific power | 229 W/m² | 238 W/m² |

* Wind speeds are multiplied by 1.0122, the cube root of the specific power ratio.
* Power is multiplied by 2.3333, the ratio of rated powers.

The cut-in (3 m/s) and cut-out (22.5 m/s) wind speeds come from the manufacturer [3]. Rated power is held up to cut-out. The curve gives no power below 4 m/s, because the base curve starts later than this turbine.

Rated power, rotor diameter and hub height come from the U.S. Wind Turbine Database [1]. The hub height is the most common one in ERCOT. This entry also covers these close variants: V150-4.0, V150-4.3.

## Power Curve

![power curve](../images/Onshore/VestasV150_4.2MW_150_power_curve_kw.png)

## Cp Curve

![Cp curve](../images/Onshore/VestasV150_4.2MW_150_cp_curve.png)

## References

1. Hoen, B.D., Diffendorfer, J.E., Rand, J.T., Kramer, L.A., Garrity, C.P., and Hunt, H.E., 2018, *United States Wind Turbine Database* V9.1 (September 28, 2026): U.S. Geological Survey, American Clean Power Association, and Lawrence Berkeley National Laboratory data release, https://doi.org/10.5066/F7TX3DN0. Accessed December 28, 2026.
2. System Advisor Model (SAM), *Wind Turbines library*, entry "Vestas V100-1.8". Copyright 2019 Alliance for Sustainable Energy, LLC, BSD 3-Clause License. https://github.com/NREL/SAM/blob/6784bdf1235354c1909e4ead8a5e5b9ad83728a9/deploy/libraries/Wind%20Turbines.csv. Accessed December 28, 2026.
3. Vestas Wind Systems A/S. *V150-4.2 MW*. https://www.vestas.com/en/energy-solutions/onshore-wind-turbines/4-mw-platform/V150-4-2-MW. Accessed December 28, 2026.
