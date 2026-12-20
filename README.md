# ECO346 Assignment 3 (FA24-BED-098)

## Question 1
Economies after removing aggregates: 217; with a 2023 value: 174
Map units with a value: ISO_A3 = 141, ISO_A3_EH = 143, ADM0_A3 = 142
Best key: ISO_A3_EH. Recoded unit: Kosovo (-99 to XKX). Final map units with a value: 144
Focus country: Jordan (JOR). 2023 value: 9.03. It has a map unit.
Why ISO_A3 misses two large countries, and why many map units still have no value:

ISO_A3 misses France and Norway because their codes are -99, so they cannot match World Bank country codes. Using ISO_A3_EH fixes this, but 33 map units still have no value. Some countries, such as Cuba, Iran, Afghanistan, Syria and Greenland, are in the World Bank file but have no 2023 value. Others, like Somaliland and Northern Cyprus, are not in the World Bank list at all, and Antarctica has no data.

## Question 2

Share of total area (Antarctica excluded), %:

| Continent | Web Mercator | Equal Earth |
|---|---|---|
| Africa | 10.2 | 22.2 |
| Asia | 14.4 | 23.1 |
| Europe | 31.1 | 17.1 |
| North America | 34.6 | 18.1 |
| Oceania | 3.3 | 6.3 |
| South America | 6.4 | 13.2 |

Which projection a choropleth should use and why 
A choropleth map should use the Equal Earth projection because it preserves the relative area of countries and continents. Web Mercator makes areas near the poles look much larger. In my numbers, Africa takes 10.2% of total area in Web Mercator but 22.2% in Equal Earth, while Europe takes 31.1% in Web Mercator but only 17.1% in Equal Earth. Since a choropleth's colour covers area, this distortion gives high-latitude countries too much visual weight. Equal Earth gives a fairer comparison, so it is better for showing statistics through colour.
## Question 3

Countries on the map with a change (2013 to 2023): 141

Countries showing a fall: 57

Largest rise: Nicaragua (+16.34 percentage points)

Largest fall: Armenia (-13.32 percentage points)

Focus country, Jordan: -5.08 percentage points

Why the midpoint must be zero (80 words max): 
The midpoint must be zero because zero means no change, so white should represent no change, with one colour for rises and another for falls. If the two sides of the scale are not equal in length, +5 and −5 would get colours of different darkness. This makes increases and decreases hard to compare fairly, so the map would be misleading and give a wrong impression.

## Bonus
Dorling cartogram: figures/fig4_dorling_bonus.svg

The cartogram sizes each country by population instead of land area, so India, Pakistan and Bangladesh appear large, while Russia and Canada, which dominate the Question 1 map, shrink. It also shows that China has a very light colour (0.1% of GDP), while Pakistan (7.9) and Bangladesh (5.0) are dark, so remittances matter more to these economies. However, small countries and islands remain tiny and hard to see.
