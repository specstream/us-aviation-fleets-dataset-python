# US corporate aviation fleets, Python lookup

The 5,000 largest aircraft fleets registered to US companies, LLCs and non citizen corporations on the FAA Aircraft Registry of December 3, 2026, holding 56,082 aircraft with a valid registration. Every fleet in the file holds at least 3 aircraft, and 935 hold 10 or more. Each row gives the registered owner, its registrant type, city and state, its active aircraft counted by kind (jets, business jets, large transport jets, turboprops, helicopters, piston airplanes, drones and electric aircraft, seaplanes), its top manufacturers, up to five N numbers and the FAA inquiry link of the first.

Maintenance and parts shops, aviation insurers and brokers, charter and fractional sellers, lenders, avionics and software vendors use it to size a market by state, aircraft kind or manufacturer and to find the fleets they sell to.

## Run it

Python 3.9 or newer, standard library only:

```
git clone https://github.com/specstream/us-aviation-fleets-dataset-python
cd us-aviation-fleets-dataset-python
python3 fleet_lookup.py states
python3 fleet_lookup.py top --state TX --kind helicopters --min 5
python3 fleet_lookup.py top --kind business-jets --limit 10
python3 fleet_lookup.py make Gulfstream --state FL
python3 fleet_lookup.py search "air methods"
```

`states` counts fleets and aircraft by state. `top` lists the largest fleets of one aircraft kind, in one state or all. `make` lists the fleets whose top manufacturers include a maker. `search` finds owners by name.

The data file is `data/us_corporate_aviation_fleets_faa_2026.csv`; the same file is on [Hugging Face](https://huggingface.co/datasets/SpecStreamAI/us-corporate-aviation-fleets-faa-2026) and [Kaggle](https://www.kaggle.com/datasets/specstream/us-corporate-aviation-fleets-faa-2026).

## Files

| File | Rows | Format |
|:---|:---|:---|
| `data/us_corporate_aviation_fleets_faa_2026.csv` | 5,000 | UTF 8 CSV with a header row |

## Columns

| Column | What it holds |
|:---|:---|
| `registered_owner` | The owner's name as the FAA registry gives it, in title case |
| `registrant_type` | Corporation, LLC or Non citizen corporation |
| `city` | City of the owner's registered address |
| `state` | Two letter state code |
| `active_aircraft` | Aircraft with a valid registration in the owner's name in that state |
| `jets` | Turbofan and turbojet airplanes |
| `business_jets` | Jets with 4 to 30 seats (and Embraer Legacy and Lineage), not made by an airliner maker |
| `large_transport_jets` | Airliners and freighters: Boeing, Airbus and McDonnell Douglas jets over 20,000 pounds and other jets over 30 seats |
| `turboprops` | Turboprop airplanes |
| `helicopters` | Rotorcraft with a fuel engine |
| `piston_airplanes` | Airplanes with piston engines |
| `drones_and_electric_aircraft` | Electric aircraft and hybrid lift aircraft, most of them drones |
| `seaplanes_and_amphibians` | Aircraft certified for water or both |
| `top_manufacturers` | Up to three makers with the most aircraft in the fleet |
| `sample_n_numbers` | Up to five of the fleet's N numbers |
| `newest_certificate_date` | The newest registration certificate date in the fleet |
| `registry_date` | The date of the FAA registry release read |
| `faa_inquiry_url` | The FAA registry page of the first sample N number |

## Largest fleets

| Registered owner | City | Active aircraft |
|:---|:---|:---|
| Zipline International Inc | S San Fran, CA | 4,020 |
| United Airlines Inc | Chicago, IL | 1,204 |
| Delta Air Lines Inc | Atlanta, GA | 1,117 |
| American Airlines Inc | Fort Worth, TX | 1,000 |
| Amazon.com Services LLC | Seattle, WA | 834 |
| Federal Express Corp | Memphis, TN | 741 |
| Southwest Airlines Co | Dallas, TX | 732 |
| Hylio Inc | Richmond, TX | 675 |
| Pixis Drones LLC | Alexandria, VA | 646 |
| Skywest Airlines Inc | St George, UT | 554 |

## Aircraft by kind in this file

| Kind | Aircraft |
|:---|:---|
| Jets | 10,433 |
| Business jets | 2,260 |
| Large transport jets | 7,355 |
| Turboprops | 3,906 |
| Helicopters | 5,702 |
| Piston airplanes | 24,413 |
| Drones and electric aircraft | 9,731 |
| Seaplanes and amphibians | 328 |

## Top manufacturers by aircraft in this file

| Manufacturer | Aircraft |
|:---|:---|
| Cessna and Textron Aviation | 11,276 |
| Piper | 5,467 |
| Boeing | 3,944 |
| Beechcraft | 2,047 |
| Bell | 1,887 |
| Airbus | 1,538 |
| Bombardier | 1,399 |
| Embraer | 1,253 |
| Airbus Helicopters | 1,124 |
| Robinson | 1,034 |

## States with the most fleets

| State | Fleets |
|:---|:---|
| FL | 423 |
| CA | 383 |
| TX | 379 |
| DE | 344 |
| AK | 149 |
| AZ | 138 |
| IL | 136 |
| MI | 135 |
| MT | 134 |
| OH | 130 |

## How it was built

The source is the FAA's releasable aircraft database of December 3, 2026, one row per registered aircraft, joined to the FAA aircraft reference file for maker, seats and weight. Only aircraft with a valid registration that has not expired are read, and only those registered to a corporation, an LLC or a non citizen corporation. A fleet is the aircraft of one registered name in one state, so two companies with the same name in different states stay apart. Owner trustees (banks and trust companies holding title for another owner) and government bodies are left out, as are holdings of one aircraft and names that read as a person's name or a street address. The registry names the registered owner, which is not always the operator. The file holds no person, street address, ZIP code, phone number or email address.

## The full data on SpecStream

- [US corporate aircraft fleets](https://specstream.ai/data/us-aviation-fleets): every fleet of two or more aircraft, by size, aircraft kind, manufacturer and state, ready to download
- [SpecStream](https://specstream.ai): ask for any fleet list in plain words and get rows with a source link on each value

## Licence and source

The code is MIT licensed. The data file is published under CC BY 4.0 by SpecStream. Source: FAA Aircraft Registry, releasable aircraft database (US government work). Owner and maker names are those of their owners, who do not endorse this file. Cite it as: SpecStream (2026), US Corporate Aviation Fleets 2026 (FAA Registry).
