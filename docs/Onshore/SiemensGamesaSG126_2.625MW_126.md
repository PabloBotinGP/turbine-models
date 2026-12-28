# SiemensGamesaSG126_2.625MW_126

## Link to CSV File

The .csv file can be found online in the GitHub at [turbine_models/data/Onshore/SiemensGamesaSG126_2.625MW_126.csv](https://github.com/NatLabRockies/turbine-models/tree/main/turbine_models/data/Onshore/SiemensGamesaSG126_2.625MW_126.csv)

## Key Parameters

| Item               | Value                                      | Units    |
|:-------------------|:-------------------------------------------|:---------|
| Name               | SiemensGamesaSG126_2.625MW_126             | N/A      |
| Nickname           | SG_2.625-126                               | N/A      |
| Rated Power        | 2625                                       | kW       |
| Rated Wind Speed   |                                            | m/s      |
| Cut-in Wind Speed  |                                            | m/s      |
| Cut-out Wind Speed |                                            | m/s      |
| Rotor Diameter     | 126                                        | m        |
| Hub Height         | 84                                         | m        |
| Drivetrain         |                                            | N/A      |
| Control            |                                            | N/A      |
| IEC Class          |                                            | N/A      |
| Group              | Onshore                                    | N/A      |
| Power Curve File   | Onshore/SiemensGamesaSG126_2.625MW_126.csv | N/A      |
| Manufacturer       | Siemens Gamesa                             | N/A      |
| Origin             | commercially available                     | N/A      |
| Power Curve Type   | theoretical                                | N/A      |
| Tip Speed Ratio    |                                            | Unitless |

## Source of the Power Curve

**This power curve is synthetic. It is not manufacturer or measured data.**

It is rescaled from the Gamesa G114 2.0 MW curve in the SAM turbine library [2], the entry of the same or a related manufacturer with the closest specific power among those with a peak power coefficient between 0.43 and 0.593. Both turbines are assumed to have the same power coefficient, so the curves differ only through specific power (rated power divided by rotor area):

| | Base turbine | This turbine |
|:--|:--|:--|
| Rated power | 2000 kW | 2625 kW |
| Rotor diameter | 114 m | 126 m |
| Specific power | 196 W/m² | 211 W/m² |

* Wind speeds are multiplied by 1.0242, the cube root of the specific power ratio.
* Power is multiplied by 1.3125, the ratio of rated powers.

No public source was found for the cut-in and cut-out wind speeds. The curve stops at 25 m/s, the cut-out of the base curve. Siemens Gamesa lists the earlier Siemens and Gamesa turbines, including the base turbine, among its own products [3].

Rated power, rotor diameter and hub height come from the U.S. Wind Turbine Database [1]. The hub height is the most common one in ERCOT.

## Power Curve

![power curve](../images/Onshore/SiemensGamesaSG126_2.625MW_126_power_curve_kw.png)

## Cp Curve

![Cp curve](../images/Onshore/SiemensGamesaSG126_2.625MW_126_cp_curve.png)

## References

1. Hoen, B.D., Diffendorfer, J.E., Rand, J.T., Kramer, L.A., Garrity, C.P., and Hunt, H.E., 2018, *United States Wind Turbine Database* V9.1 (September 28, 2026): U.S. Geological Survey, American Clean Power Association, and Lawrence Berkeley National Laboratory data release, https://doi.org/10.5066/F7TX3DN0. Accessed December 28, 2026.
2. System Advisor Model (SAM), *Wind Turbines library*, entry "Gamesa G114 2.0 MW". Copyright 2019 Alliance for Sustainable Energy, LLC, BSD 3-Clause License. https://github.com/NREL/SAM/blob/6784bdf1235354c1909e4ead8a5e5b9ad83728a9/deploy/libraries/Wind%20Turbines.csv. Accessed December 28, 2026.
3. Siemens Gamesa Renewable Energy. *Onshore aftermarket product catalogue*. https://assets.siemens-energy.com/dam/468e4bf3-2c20-435d-a838-b36f00aa86c0/siemens-gamesa-on-aftermarket-product-catalogue-pdf_Original%20file.pdf. Accessed December 28, 2026.
