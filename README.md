## Explore Raw JSON:

### 1. How many records per year? How many are .. (missing)?  

| year    |     2020      |     2021      |     2022      |     2023      |     2024      |     2025      |
| --------|---------------|---------------|---------------|---------------|---------------|--------------:|
| records | 87438         | 87438         | 87438         | 87438         | 699504        | 87438         |
| missing | 67366 (77.0%) | 67366 (77.0%) | 67366 (77.0%) | 67366 (77.0%) | 538928 (77.0%)| 67366 (77.0%) |


### 2. Is there an "Annual" or "Average" period besides the 12 months?
There's an Annual period

```['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December', 'Annual']```

### 3. How are regions and provinces told apart? In many PSA tables, provinces are indented with leading dots (for example ..Ilocos Norte ) and listed right after their region. 
Provinces and regions are indented with leading dots. Regions are listed first, followed by their provinces. Regions has 2 leading dots, while provinces have 4 leading dots.

```
Preview:  
'PHILIPPINES'  
'..National Capital Region (NCR)'  
'..Cordillera Administrative Region (CAR)'  
'....Abra'  
'....Apayao'  
'....Benguet'  
'....Ifugao'  
'....Kalinga'  
'....Mountain Province'  
'....City of Baguio'  
'..REGION I (ILOCOS REGION)'  
'....Ilocos Norte'  
'....Ilocos Sur'  
'....La Union'  
'....Pangasinan'  
'..REGION II (CAGAYAN VALLEY)'  
'....Batanes'  
'....Cagayan'  
'....Isabela'  
'....Nueva Vizcaya'  
'....Quirino'  
'..REGION III (CENTRAL LUZON)'  
'....Aurora'  
'....Bataan'  
'....Bulacan'  
...  
'....Albay'  
'....Camarines Norte'  
'....Camarines Sur'  
'....Catanduanes'  
```

### 4. Are all prices per kilogram, or are some per piece (eggs, for example)? 
Data used are for fish and all prices are per kilogram.

```
Preview:  
dict_keys(['title', 'variables'])  
'FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG'  
'FRESH FISH, DALAG, MEDIUM, 1 KG'  
'FRESH FISH, GUTOB, MEDIUM, 1 KG'  
'FRESH FISH, LAGAO, MEDIUM, 1 KG'  
'FRESH FISH, TILAPIA, MEDIUM, 1 KG'  
'FRESH FISH, ALOY/TULINGAN, MEDIUM, 1 KG'  
'FRESH FISH, BARILIS, MEDIUM, 1 KG'  
'FRESH FISH, BARILISION, MEDIUM, 1 KG'  
'FRESH FISH, OCEANIC BONITO, TULINGANG PUTI, MEDIUM, 1 KG'  
'FRESH FISH, SKIPJACK (GULYASAN), MEDIUM, 1 KG'  
'FRESH FISH, TULINGAN (FRIGATE TUNA), MEDIUM, 1 KG'  
'FRESH FISH, TUNA, YELLOW-FIN (TAMBAKOL), MEDIUM, 1 KG'  
'FRESH FISH, BIG-EYED SCAD, MATAMBAKA, MEDIUM, 1 KG'  
'FRESH FISH, BUDBURON, MEDIUM, 1 KG'  
'FRESH FISH, BUDBURON, SMALL, 1 KG'  
'FRESH FISH, BURAW/BORAO, MEDIUM, 1 KG'  
'FRESH FISH, BUROT, MEDIUM, 1 KG'  
'FRESH FISH, BUSLOGAN, 1 KG'  
'FRESH FISH, DILIS (ANCHOVIES), 1 KG'  
'FRESH FISH, FLYING FISH (BANGSI), MEDIUM, 1 KG'  
'FRESH FISH, FLYING FISH (BARUNGOY), MEDIUM, 1 KG'  
'FRESH FISH, MACKEREL, ANDUHAU, MEDIUM, 1 KG'  
'FRESH FISH, MACKEREL, HASA-HASA, MEDIUM, 1 KG'  
'FRESH FISH, MACKEREL, MANGKO, MEDIUM, 1 KG'  
'FRESH FISH, MACKEREL, TANIGUE, 1 KG'  
'FRESH FISH, MILKFISH, BANGUS, MEDIUM, 1 KG'  
'FRESH FISH, NEMIMTERID, BISUGO, MEDIUM, 1 KG'  
'FRESH FISH, ROUND SCAD, GALUNGGONG, MEDIUM, 1 KG'  
'FRESH FISH, SARDINE, TAMBAN, MEDIUM, 1 KG'  
'FRESH FISH, SHORT MACKEREL (HASA HASA/KABAYAS/KABALYAS), MEDIUM, 1 KG'  
'FRESH FISH, SINAGID (DANGIT), MEDIUM, 1 KG'  
'FRESH FISH, TAMARONG, 1 KG'  
'FRESH FISH, TULOY, MEDIUM, 1 KG'  
'FRESH FISH, CAESIO, DALAGANG-BUKID, MEDIUM, 1 KG'  
'FRESH FISH, GROUPER, LAPU-LAPU, MEDIUM, 1 KG'  
'FRESH FISH, PARROT FISH (MULMOL), MEDIUM, 1 KG'  
'FRESH FISH, PIRIT, MEDIUM, 1 KG'  
'FRESH FISH, SLIPMOUTH, SAPSAP, MEDIUM, 1 KG'  
'FRESH FISH, SNAPPER, MAYA-MAYA, MEDIUM, 1 KG'  
'FRESH FISH, TALAKITOK (MAMSA), MEDIUM, 1 KG'  
'FRESH SHRIMP, ACETES, MEDIUM, 1 KG'  
'FRESH SHRIMP, PASAYAN, MEDIUM, 1 KG'  
'FRESH SHRIMP, PUTI, MEDIUM, 1 KG'  
'FRESH SHRIMP, SUAJE (DARK GREEN), MEDIUM, 1 KG'  
'FRESH SHRIMP, SUAJE, 1 KG'  
'FRESH SHRIMP, SUAJE, MEDIUM, 1 KG'  
'FRESH SHRIMP, SUGPO, MEDIUM, 1 KG'  
'FRESH SHRIMP, WHITE, MEDIUM, 1 KG'  
'FRESH CRABS, ALIMANGO, MEDIUM, 1 KG'  
'FRESH CRABS, ALIMASAG, MEDIUM, 1 KG'  
'FRESH SHELLS, CLAMS, 1 KG'  
'FRESH SHELLS, TAHONG, 1 KG'  
'FRESH SQUID, LOKOS, MEDIUM, 1 KG'  
'FRESH SQUID, MEDIUM, 1 KG'  
'FRESH SEA SNAILS, 1 KG'  
'FRESH SEAWEEDS, GULAMAN DAGAT, 1 KG'  
'FRESH SEAWEEDS, LATO, 1 KG'  
```


## Sample insights

Data: PSA OpenSTAT retail prices, January 2020 – December 2025.

### 1. Where is CATFISH (Hito) most expensive right now?
In December 2025, Catfish or Hito cost the most in **Region XII (PHP 213.71/kg)**,
about 39.62% above the cheapest region (Region III). Query: [`q1_latest_regional_prices.sql`](sql/analysis/q1_latest_regional_prices.sql)

|                   region                    |                commodity                | price_php |
|---------------------------------------------|-----------------------------------------|----------:|
| REGION XII (SOCCSKSARGEN)                   | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 213.71    |
| REGION VI (WESTERN VISAYAS)                 | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 208.13    |
| AUTONOMOUS REGION IN MUSLIM MINDANAO (ARMM) | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 181.25    |
| REGION II (CAGAYAN VALLEY)                  | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 179.06    |
| Cordillera Administrative Region (CAR)      | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 178.43    |
| REGION III (CENTRAL LUZON)                  | FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG | 153.06    |

### 2. Which commodities rose fastest month over month?
**Fresh Seaweeds (Lato)** recorded the sharpest single-month price surges in both the earliest year (2020) and the latest year (2025) of the dataset. In **February 2020**, Lato posted the highest overall month-over-month increase at **206.8%** (reaching ₱109.51/kg). In **August 2025**, it led all commodities in the final year of records with a **161.0%** surge (reaching ₱153.33/kg). Query: [`q2_national_mom_changes.sql`](sql/analysis/q2_national_mom_change.sql)

|                     commodity                     |     price_month     | price_php | mom_pct |
|---------------------------------------------------|---------------------|----------:|--------:|
| FRESH SEAWEEDS, LATO, 1 KG                        | 2020-02-01 00:00:00 | 109.51    | 206.8   |
| FRESH FISH, CATFISH, HITO, MEDIUM, 1 KG           | 2020-07-01 00:00:00 | 161.65    | 163.4   |
| FRESH FISH, BUSLOGAN, 1 KG                        | 2024-03-01 00:00:00 | 217.5     | 162.8   |
| FRESH SEAWEEDS, LATO, 1 KG                        | 2025-08-01 00:00:00 | 153.33    | 161.0   |
| FRESH SQUID, LOKOS, MEDIUM, 1 KG                  | 2024-02-01 00:00:00 | 273.28    | 160.3   |
| FRESH FISH, SKIPJACK (GULYASAN), MEDIUM, 1 KG     | 2023-01-01 00:00:00 | 192.5     | 156.7   |
| FRESH FISH, TULINGAN (FRIGATE TUNA), MEDIUM, 1 KG | 2023-11-01 00:00:00 | 209.9     | 146.6   |
| FRESH SQUID, LOKOS, MEDIUM, 1 KG                  | 2024-04-01 00:00:00 | 282.19    | 140.2   |
| FRESH SQUID, LOKOS, MEDIUM, 1 KG                  | 2024-05-01 00:00:00 | 280.94    | 139.1   |
| FRESH FISH, MACKEREL, MANGKO, MEDIUM, 1 KG        | 2025-04-01 00:00:00 | 214.17    | 138.0   |

### 3. Which regions are consistently more expensive than the national average, and by how much?
Over the last 12 months, **National Capital Region (NCR)** paid about **26.5%** above the **national average** across fish commodities, while **AUTONOMOUS REGION IN MUSLIM MINDANAO (ARMM)** was **25.4%** below. Query: [`q3_regional_premium.sql`](sql/analysis/q3_regional_premium.sql)

|                   region                    | avg_region_php | avg_national_php | avg_premium_pct |
|---------------------------------------------|--------------:|-----------------:|----------------:|
| National Capital Region (NCR)               | 391.9         | 305.4            | 26.5            |
| REGION IV-A (CALABARZON)                    | 347.2         | 286.4            | 17.9            |
| REGION III (CENTRAL LUZON)                  | 352.0         | 301.7            | 15.3            |
| Cordillera Administrative Region (CAR)      | 322.1         | 299.7            | 12.5            |
| REGION II (CAGAYAN VALLEY)                  | 316.4         | 293.0            | 9.8             |
| REGION I (ILOCOS REGION)                    | 317.0         | 299.5            | 5.1             |
| REGION VI (WESTERN VISAYAS)                 | 275.9         | 265.2            | 4.8             |
| REGION VII (CENTRAL VISAYAS)                | 270.2         | 268.6            | 4.1             |
| REGION XII (SOCCSKSARGEN)                   | 254.5         | 260.5            | -0.1            |
| REGION XI (DAVAO REGION)                    | 248.5         | 252.6            | -0.5            |
| REGION VIII (EASTERN VISAYAS)               | 245.1         | 259.4            | -2.9            |
| REGION X (NORTHERN MINDANAO)                | 249.4         | 266.6            | -3.8            |
| REGION XIII (Caraga)                        | 246.2         | 260.7            | -6.0            |
| REGION V (BICOL REGION)                     | 273.4         | 291.1            | -6.3            |
| MIMAROPA REGION                             | 251.0         | 280.6            | -8.7            |
| REGION IX (ZAMBOANGA PENINSULA)             | 215.9         | 267.9            | -19.9           |
| AUTONOMOUS REGION IN MUSLIM MINDANAO (ARMM) | 202.3         | 273.0            | -25.4           |