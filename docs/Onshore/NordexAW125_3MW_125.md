# NordexAW125_3MW_125

## Link to CSV File

The .csv file can be found online in the GitHub at [turbine_models/data/Onshore/NordexAW125_3MW_125.csv](https://github.com/NatLabRockies/turbine-models/tree/main/turbine_models/data/Onshore/NordexAW125_3MW_125.csv)

## Key Parameters

| Item               | Value                           | Units    |
|:-------------------|:--------------------------------|:---------|
| Name               | NordexAW125_3MW_125             | N/A      |
| Nickname           | Nordex_AW125-3000               | N/A      |
| Rated Power        | 3000                            | kW       |
| Rated Wind Speed   |                                 | m/s      |
| Cut-in Wind Speed  |                                 | m/s      |
| Cut-out Wind Speed |                                 | m/s      |
| Rotor Diameter     | 125                             | m        |
| Hub Height         | 87.5                            | m        |
| Drivetrain         |                                 | N/A      |
| Control            |                                 | N/A      |
| IEC Class          |                                 | N/A      |
| Group              | Onshore                         | N/A      |
| Power Curve File   | Onshore/NordexAW125_3MW_125.csv | N/A      |
| Manufacturer       | Nordex                          | N/A      |
| Origin             | commercially available          | N/A      |
| Power Curve Type   | theoretical                     | N/A      |
| Tip Speed Ratio    |                                 | Unitless |

## Source of the Power Curve

**This power curve is synthetic. It is not manufacturer or measured data.**

It is rescaled from the Nordex N100-2500 curve in the SAM turbine library [2], the entry of the same or a related manufacturer with the closest specific power among those with a peak power coefficient between 0.43 and 0.593. Both turbines are assumed to have the same power coefficient, so the curves differ only through specific power (rated power divided by rotor area):

| | Base turbine | This turbine |
|:--|:--|:--|
| Rated power | 2500 kW | 3000 kW |
| Rotor diameter | 100 m | 125 m |
| Specific power | 318 W/m² | 244 W/m² |

* Wind speeds are multiplied by 0.9158, the cube root of the specific power ratio.
* Power is multiplied by 1.2000, the ratio of rated powers.

No public source was found for the cut-in and cut-out wind speeds. The curve stops at 20 m/s, the cut-out of the base curve. Nordex lists the AW125/3000 as an Acciona Windpower design [3]. No Acciona curve is available in the SAM library, so the base curve comes from a different design line.

Rated power, rotor diameter and hub height come from the U.S. Wind Turbine Database [1]. The hub height is the most common one in ERCOT. This entry also covers these close variants: AW125/3150, 3.075 MW rating.

## Power Curve

![power curve](../images/Onshore/NordexAW125_3MW_125_power_curve_kw.png)

## Cp Curve

![Cp curve](../images/Onshore/NordexAW125_3MW_125_cp_curve.png)

## References

1. Hoen, B.D., Diffendorfer, J.E., Rand, J.T., Kramer, L.A., Garrity, C.P., and Hunt, H.E., 2018, *United States Wind Turbine Database* V9.1 (September 28, 2026): U.S. Geological Survey, American Clean Power Association, and Lawrence Berkeley National Laboratory data release, https://doi.org/10.5066/F7TX3DN0. Accessed December 28, 2026.
2. System Advisor Model (SAM), *Wind Turbines library*, entry "Nordex N100-2500". Copyright 2019 Alliance for Sustainable Energy, LLC, BSD 3-Clause License. https://github.com/NREL/SAM/blob/6784bdf1235354c1909e4ead8a5e5b9ad83728a9/deploy/libraries/Wind%20Turbines.csv. Accessed December 28, 2026.
3. Nordex SE. *Previous and actual turbine types*. https://www.nordex-online.com/wp-content/uploads/sites/2/2025/06/Previous-and-actual-turbine-types-1.pdf. Accessed December 28, 2026.
