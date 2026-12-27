# G.E.C.K.O.

**General Emergency & Civilization Knowledge Offline**

*Survive. Sustain. Rebuild.*

G.E.C.K.O. is a terminal assistant for emergencies, self-reliance and community recovery. **Qwen3-4B ships with G.E.C.K.O.** The clone also includes the Apple Silicon inference server and a searchable reference library. After cloning, you can disconnect from the internet before the first launch.

## Start on an Apple Silicon Mac

Allow about 8 GB of free disk space for Git, the working copy and the assembled model. Use Git and Python 3.9+ with SQLite FTS5, available with Apple's Command Line Tools. No Python packages, separate model downloads or accounts are needed for chat.

```sh
git clone https://github.com/yaroslav-rybiak/geck-offline.git
cd geck-offline
./Start-GECKO.command
```

At `You>`, try **What is an aftershock?** Use `/paste` for longer questions, finish with `/end` on its own line, clear history with `/new` and quit with `/exit`. You can also double-click `Start-GECKO.command` in Finder.

The first launch joins 50 local parts into a 2.50 GB GGUF and verifies its SHA-256 before installing it. Later launches reuse the file. Run `./Start-GECKO.command --check` to prepare the model and check the library without starting chat. On other platforms a compatible local llama-server is required. Set `LLAMA_SERVER` to its executable path to override the default.

## Use another local model

The terminal launcher uses the bundled Qwen3-4B by default. You can use any local LLM served through an OpenAI-compatible chat completions API with G.E.C.K.O.’s retrieval bridge.

**Muse Glimmer 1.5 30B gave us the best results so far** in our local tests. We tested the Mix-12G GGUF, which weighs about 12 GB. Muse is available separately.

To use your own model, close the terminal launcher, serve the model at `http://127.0.0.1:8001/v1`, then run `python3 muse_bridge.py` in a second terminal. Point your chat client at `http://127.0.0.1:8002/v1` and select the model name your server exposes. The bridge searches the same offline library and adds relevant excerpts to each request.

## Included library

The default library contains 1,687 Markdown files. SQLite FTS5 rebuilds its in-memory index at startup. The terminal shows which files were retrieved. Search directly with `python3 muse_search.py 'How does effective rainfall affect irrigation demand?'`.

| Collection | Files | Coverage |
|---|---:|---|
| [Wikipedia](Extracted/Wikipedia) | 81 | Background science, disasters, energy and health |
| [Manuals](Extracted/Manuals) | 45 | Nine guidance summaries and 36 [FEMA pages](Library/Manuals/FEMA) |
| [Survival](Library/Survival/Field) | 45 | Shelter, fire, rescue, navigation, wildlife, water, food, first aid, sanitation and gear repair |
| [Practical](Library/Practical) | 7 | Food, hygiene, water shortages, communications, travel and outages |
| [Regional](Library/Regional) | 5 | Alberta hazards and Canadian winter storms |
| [Medical](Library/Medical) | 4 | Extreme cold, smoke, refrigerated medicines and accessibility |
| [Reference](Library/Reference) | 2 | Household and vehicle emergency kits |
| [Civilization](Library/Civilization) | 1,498 | Agriculture, groundwater, construction, energy budgeting, manufacturing, materials, environmental recovery, public health, demographics, economics and education |

**Check critical advice against the original source.** A retrieved file can be irrelevant, and the model can misquote or contradict it. Text extracts can lose diagrams, table alignment, equations and warnings. Page numbers refer to the PDF viewer. Older engineering references provide historical context. Check current local requirements. In an emergency, contact local emergency services when possible.

### Survival field guides

Try **How do I make a fire? I do not have matches or a lighter.** The [campfire guide](Library/Survival/Field/Campfire.md) covers site safety, fuel and extinguishing. [Ignition options](Library/Survival/Field/Fire_without_matches.md) depend on the kit you have. The [bow drill](Library/Survival/Field/Bow_drill.md) takes practice. Each field guide includes source links and can be read offline without starting the model.

To read the relevant excerpts immediately, run this from the repository directory.

```sh
python3 muse_search.py 'How do I make a fire without matches or a lighter?'
```

The guides cannot check current fire bans, weather, trail conditions or local rules. Search uses English keywords and phrases and can miss a relevant guide. Browse the [field guide directory](Library/Survival/Field) directly if the retrieved files do not address your situation.

| Topic | Offline guides |
|---|---|
| Fire and escape | [Campfire](Library/Survival/Field/Campfire.md) · [Fire without matches](Library/Survival/Field/Fire_without_matches.md) · [Bow drill](Library/Survival/Field/Bow_drill.md) · [Home fire escape](Library/Survival/Field/Home_fire_escape.md) · [Extinguisher use](Library/Survival/Field/Extinguisher_use.md) |
| Shelter and exposure | [Tarp shelter](Library/Survival/Field/Tarp_shelter.md) · [Debris shelter](Library/Survival/Field/Debris_shelter.md) · [Snow shelter](Library/Survival/Field/Snow_shelter.md) · [Cold exposure](Library/Survival/Field/Cold_exposure.md) · [Heat illness](Library/Survival/Field/Heat_illness.md) |
| Navigation and rescue | [Day hike kit](Library/Survival/Field/Day_hike_kit.md) · [Compass bearing](Library/Survival/Field/Compass_bearing.md) · [Terrain reading](Library/Survival/Field/Terrain_reading.md) · [Natural navigation](Library/Survival/Field/Natural_navigation.md) · [Lost and signalling](Library/Survival/Field/Lost_and_signalling.md) · [Personal locator beacon](Library/Survival/Field/Personal_locator_beacon.md) · [Wilderness evacuation](Library/Survival/Field/Wilderness_evacuation.md) |
| First aid | [Severe bleeding](Library/Survival/Field/Severe_bleeding.md) · [Wound care](Library/Survival/Field/Wound_care.md) · [Burn first aid](Library/Survival/Field/Burn_first_aid.md) · [Limb splint](Library/Survival/Field/Limb_splint.md) · [Wild food poisoning](Library/Survival/Field/Wild_food_poisoning.md) |
| Water and sanitation | [Dry country water](Library/Survival/Field/Dry_country_water.md) · [Rain collection](Library/Survival/Field/Rain_collection.md) · [Stream water](Library/Survival/Field/Stream_water.md) · [Emergency toilet](Library/Survival/Field/Emergency_toilet.md) · [Outdoor sanitation](Library/Survival/Field/Outdoor_sanitation.md) |
| Water hazards | [Ice self rescue](Library/Survival/Field/Ice_self_rescue.md) · [River crossing](Library/Survival/Field/River_crossing.md) · [Capsize](Library/Survival/Field/Capsize.md) · [Rip current](Library/Survival/Field/Rip_current.md) |
| Food and wildlife | [Shore fishing](Library/Survival/Field/Shore_fishing.md) · [Wild food](Library/Survival/Field/Wild_food.md) · [Bear encounter](Library/Survival/Field/Bear_encounter.md) · [Bear food storage](Library/Survival/Field/Bear_food_storage.md) · [Off grid cooking](Library/Survival/Field/Off_grid_cooking.md) · [Pantry storage](Library/Survival/Field/Pantry_storage.md) · [Fruit drying](Library/Survival/Field/Fruit_drying.md) |
| Tools and repairs | [Knife care](Library/Survival/Field/Knife_care.md) · [Plant cordage](Library/Survival/Field/Plant_cordage.md) · [Bowline](Library/Survival/Field/Bowline.md) · [Camp knots](Library/Survival/Field/Camp_knots.md) · [Gear repair](Library/Survival/Field/Gear_repair.md) · [Clothing care](Library/Survival/Field/Clothing_care.md) · [Boot care](Library/Survival/Field/Boot_care.md) |

### Civilization books and technical references

The clone includes 1,497 searchable Markdown page extracts from 11 publications and one original planning worksheet. Follow the links to browse the included text. Each extracted page identifies the source PDF and page number. The original PDFs are optional downloads.

| Publication | Edition or year | Files |
|---|---|---:|
| [USDA NRCS · Irrigation Guide](Library/Civilization/Agriculture/NRCS_Irrigation) | NEH 652, 1997 | 104 |
| [SARE · Building Soils for Better Crops](Library/Civilization/Agriculture/SARE_Soils) | 4th ed., 2021 | 359 |
| USDA · Wood Handbook ([Construction](Library/Civilization/Construction/USDA_Wood) and [Materials Science](Library/Civilization/Materials_Science/USDA_Wood)) | FPL-GTR-282, 2021 | 184 |
| [USGS · Sustainability of Ground-Water Resources](Library/Civilization/Water_Engineering/USGS_Groundwater) | Circular 1186, 1999 | 73 |
| [EPA · Protect Your Private Well](Library/Civilization/Public_Health/EPA_Well) | Posted 2018 | 1 |
| [EPA · Protective Action Guides and Planning Guidance for Radiological Incidents](Library/Civilization/Environmental_Recovery/EPA_PAG) | 2017 | 87 |
| [OpenStax · Anatomy and Physiology](Library/Civilization/Public_Health/OpenStax_Anatomy) | 2nd ed., 2022 | 109 |
| [OpenStax · Additive Manufacturing Essentials](Library/Civilization/Manufacturing/OpenStax_Additive) | 2025 | 155 |
| [OpenStax · Introductory Statistics](Library/Civilization/Education/OpenStax_Introductory) | 2nd ed., 2023 | 153 |
| [OpenStax · Principles of Economics](Library/Civilization/Economics/OpenStax_Principles) | 3rd ed., 2022 | 191 |
| [OpenStax · Introduction to Sociology](Library/Civilization/Demographics/OpenStax_Introduction) | 3rd ed., 2021 | 81 |
| [G.E.C.K.O. · Electricity Planning Worksheet](Library/Civilization/Energy/Planning/Electricity_Budget.md) | 2026 | 1 |
| **Total** | | **1,498** |

## Expand the library

1. Create `Extracted/Manuals/Personal/` and save a UTF-8 Markdown file there with a unique filename such as `Town_Water_Map.md`. Files in this folder stay outside Git.
2. Put the source, date and page number above a line containing only `---`. Write the searchable text below it. Plain Markdown without this header also works.
3. Restart G.E.C.K.O. and search for a distinctive phrase. Check the source path in the answer.

For example, save this fictional note and run `python3 muse_search.py 'Alder Creek inventory'`.

```text
Example field notebook · 2026 · page 4
---
The Alder Creek inventory lists two hand pumps in the tool shed.
```

For PDFs, follow the [manual extraction instructions](Extracted/Manuals/README.md). To add selected original technical publications for private study, review the [edition and rights manifest](Extracted/civilization.json). The following optional commands fetch a single publication and generate page files.

```sh
python3 -m venv .manual-env
.manual-env/bin/python -m pip install PyMuPDF==1.26.5
.manual-env/bin/python Extracted/civilization.py NRCS_Irrigation
```

Use `--offline` with the same IDs to rebuild from local PDFs. Generated pages with matching filenames take precedence over bundled extracts. Keep personal notes separate from regenerated files. To search a separate library exclusively, set `MUSE_LIBRARY` to a directory containing one subfolder per topic with Markdown files inside.

## Check a resource budget

Send a single message beginning with `calc:` followed by JSON at the chat prompt. It returns the calculation directly in streaming or ordinary chat mode without invoking the model. The same object works on the command line without the prefix.

```sh
echo '{"values":{"people":250,"domestic_l_person_day":20,"area_ha":51,"crop_mm_day":1,"effective_rain_mm_day":0,"efficiency":1,"supply_l_day":18750}}' | python3 resources.py
```

These illustrative assumptions imply 510,000 L/day for irrigation plus 5,000 for domestic use, leaving 496,250 L/day unmet. Only specified uses count. A missing sector can hide a deficit. The simplified irrigation balance excludes soil storage, groundwater contributions and auxiliary uses. Enter net usable harvest yields after seed and losses. Calorie balance alone cannot establish nutritional adequacy.

Combine complete groups under `values`. Use fractions from 0 to 1 for rates, capacity factors and efficiencies. Both efficiencies must be positive. Use a common starting date and matching units. Optional `sources` maps input names to citation strings supplied by the caller, for example `{"area_ha":"Field survey, plot 3"}`. The calculator separates these labels from assumptions and returns formulas, results and warnings. It cannot authenticate a label.

| Calculation | Fields |
|---|---|
| Growth required without migration | `people`, `target_people`, `years` |
| Annual projection with end-of-year migration | `people`, `years`, `birth_rate`, `death_rate`, `arrivals_year`, `departures_year` |
| Calories, land and reserves | `people`, `kcal_person_day`. Add `yield_kg_ha_year` and `kcal_kg` for land, `area_ha` for comparison or `reserve_kcal` for days |
| Harvest timing | `reserve_months`, `first_harvest_month` |
| Irrigation | `area_ha`, `crop_mm_day`, `effective_rain_mm_day`, `efficiency` |
| Seasonal irrigation | `irrigated_ha`, `net_mm_season`, `efficiency`. Add `season_days` for a mean daily estimate. Run separately from daily irrigation. Compare to total land with `area_ha` |
| Other water and supply | `people` and `domestic_l_person_day`, or `industrial_l_day`. Compare any water demand against `supply_l_day` |
| Daily electricity and storage | `generation_kw` and `capacity_factor` for supply. Use `average_kw` for demand, plus `storage_hours` and `storage_efficiency` for storage |
| Labor | `workers`, `hours_worker_day`, `assigned_hours_day` summed across jobs |
| Depletion and replacement | `stock` and `daily_use` in the same unit, or `service_years` and `replacement_year` |

The projection uses constant annual rates for up to 200 years. It omits age structure and genetic factors. Average electrical balance omits peaks, intermittency and reliability. In long planning prompts the bridge also checks simple, unambiguous integer patterns such as “300 people … 600 people within 20 years” and a single kW rating. Review the interpretation. Automatic checks do not validate all numbers in generated answers.

## Privacy and scope

Terminal chat starts one unauthenticated loopback listener on port 8001. The optional API bridge also listens on port 8002 and exposes the same library to all local clients. Keep these ports private. The terminal chat does not save transcripts, but terminal scrollback may retain messages and source paths.

## Licensing

The [MIT license](LICENSE) covers project code. **The complete bundle includes material restricted to noncommercial educational use.** Read [third-party notices](NOTICES.md) before redistributing. Publisher URLs in the files are for verification and are never fetched during chat.
