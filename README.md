# G.E.C.K.O.

**General Emergency & Civilization Knowledge Offline**

*Survive. Sustain. Rebuild.*

What knowledge would you want on your laptop if the internet went down for a month?

G.E.C.K.O. is an offline reference library and AI assistant for emergencies, self-reliance and community recovery. Search the documents directly from a terminal or ask a local language model in AnythingLLM. Once you have the files and software you need, both work offline.

[Try a search](#try-it-without-a-model) · [Download more guides](#expand-the-library-before-going-offline) · [Set up local chat](#connect-local-chat)

## From the first hour to long-term recovery

| Goal | Questions to explore | Where to look |
|---|---|---|
| **Survive** | A flood has reached the breaker panel. How do we get out safely? | Emergency summaries, Canadian Red Cross and FEMA manuals |
| **Sustain** | An ice storm has cut heat, water and cell service in Alberta. How do we keep four people warm and food safe? | Alberta outage guides, Health Canada and household checklists |
| **Rebuild** | A displaced community needs a temporary settlement. How should we plan water supply, sanitation and shelter? | Sphere Handbook and practical sanitation guides |

The chat bridge searches across collections, sends relevant passages to your model and lists the local files so you can check the answer. For the full range of examples, download the optional guides and manuals before going offline.

**Check critical advice against the original sources.** The model can make mistakes, misapply a citation or take minutes to respond. In immediate danger, seek emergency help without waiting for a generated answer.

## What's in the library

A fresh clone includes **81 Wikipedia articles and seven emergency summaries**. The optional downloads add full manuals and practical guides. The tested installation indexed **2,358 Markdown files** including 1,551 Civilization pages. That count includes individual PDF pages and can change as publishers update their material.

| Collection | Coverage | Installation |
|---|---|---|
| [Wikipedia](Extracted/Wikipedia) | Background on disasters, water, energy, health and other [topics](topics.txt) | Included |
| [Manuals](Extracted/Manuals/README.md) | First aid, CPR, disaster preparedness and immediate hazards | Seven summaries included. Canadian Red Cross and FEMA PDFs optional |
| Practical | Food safety, home canning, sanitation, hygiene, communications and outages | Guide download |
| Regional | Alberta evacuation, wildfire and power outage guidance, Canadian winter storms | Guide download |
| Medical | Extreme cold, wildfire smoke, refrigerated medicines and accessibility | Guide download |
| Reference | Canadian household and vehicle emergency checklists | Guide download |
| Humanitarian | Sphere Handbook (2018) on community water, sanitation, shelter, nutrition and health | Guide download |
| Civilization | Agriculture, water, construction, energy, manufacturing, materials, environment, health, population, economics and education | [Civilization installer](#civilization-references) |

## Try it without a model

Use Python 3.9+ with SQLite FTS5 and a POSIX shell. Terminal search and the chat bridge use the Python standard library. If you already have a local copy, start in the repository root and skip the clone step.

```sh
git clone https://github.com/yaroslav-rybiak/geck-offline.git
cd geck-offline
```

```sh
python3 -m unittest
python3 muse_search.py 'What is an aftershock?'
```

The results show filenames and excerpts. No model, embeddings or ZIM archive are required for terminal search.

## Expand the library before going offline

### Practical guides and the Sphere Handbook

With internet access and `curl` installed, run these commands to download the [20 listed sources](Extracted/sources.json) and extract searchable text.

```sh
python3 -m venv .manual-env
.manual-env/bin/python -m pip install PyMuPDF==1.26.5 beautifulsoup4
python3 Extracted/download.py
.manual-env/bin/python Extracted/extract_guides.py
```

The downloader skips existing files. The extractor reads the saved originals and regenerates local Markdown. It skips Sphere front matter, very short pages, contents pages and the back index. Keep the originals for diagrams, tables and warnings that may be lost during extraction.

Try a household question and a community planning question. The search treats Sphere standards separately from household guidance.

```sh
python3 muse_search.py 'How do we stay warm during an Alberta ice storm with no heat and a camping stove?'
python3 muse_search.py 'What does the Sphere Handbook say about water supply in a settlement?'
```

### Canadian Red Cross and FEMA manuals

Follow the [manual download and extraction instructions](Extracted/Manuals/README.md). These two PDFs are separate from the guide download. If you already created the environment above, reuse it for the manual extractor.

Restart the bridge after adding or changing files. The index is rebuilt locally in memory at startup. No workspace uploads are needed.

### Civilization references

The [Civilization manifest](Extracted/civilization.json) lists 13 PDF editions, SHA-256 hashes, selected PDF page ranges and rights notes. The complete installation takes about 770 MiB locally. Use these downloads for private, noncommercial study and check the terms for each source before other uses. The PDFs and generated Markdown stay outside Git.

With the Python environment from the guide installation, run the following from the project root. The first command installs all 13 publications. To choose a subset, append publication IDs such as `Sandia_Microgrid NRCS_Irrigation` to that command.

```sh
.manual-env/bin/python Extracted/civilization.py
python3 muse_search.py 'How do effective rainfall and irrigation efficiency affect a crop water budget?'
python3 muse_search.py 'Plan groundwater, sanitation, seed storage and microgrid loads for a settlement'
```

For a standalone install, first run `python3 -m venv .manual-env` and `.manual-env/bin/python -m pip install PyMuPDF==1.26.5`. Rebuild extracts from existing PDFs with `.manual-env/bin/python Extracted/civilization.py --offline` and the same IDs if you selected a subset. Rebuilding replaces generated pages. Keep personal annotations elsewhere. A checksum mismatch stops installation without replacing the original. Review changed editions, terms, page ranges and layout before updating any pin. Restart the bridge to pick up changes.

| Subject | Selected material |
|---|---|
| Agriculture | USDA irrigation design and water needs, SARE soil management, Utah State seed storage |
| Water engineering and public health | USGS groundwater budgets, EPA private wells, OpenStax immunity, nutrition and fluid balance |
| Energy and environmental recovery | Sandia microgrid design and US EPA radiological incident planning |
| Construction and materials science | USDA Wood Handbook chapters on structures, fasteners, moisture, degradation and strength |
| Manufacturing | OpenStax additive manufacturing processes, materials and equipment requirements |
| Demographics, education and economics | OpenStax sociology, statistics, production, scarcity and trade |

Page headers include attribution, edition, publisher URL and a relative link to the original. Use PDF viewer page numbers. Text extraction preserves many row boundaries and includes checked transcriptions of the NRCS water equations on PDF pages 75–76. Complex tables, figures, superscripts, equations, multi-column text and warnings can still lose information. Verify them on the original page and adjacent pages. The 1990s engineering references provide historical background. Check applicable current standards and local conditions before acting. US planning guidance does not establish that a site is safe.

[OpenStax licensing](https://help.openstax.org/s/article/Openstax-textbook-licensing-and-customization) and the downloaded copyright pages identify noncommercial share-alike terms for these editions. The [remaining OpenStax candidates](Extracted/openstax_candidates.json) record publisher metadata and available PDF links for future review. They are excluded from installation. Broad science and math texts require more equation and diagram checks, and the microbiology text is outside this selection. SARE permits [attributed noncommercial educational use](https://www.sare.org/about/sare-outreach/publishing-with-sare-outreach/recommended-attribution-format/). No general redistribution permission is assumed for other publications.

## Use a separate library

The macOS launcher sets `MUSE_LIBRARY` to the project's `Extracted` directory. That directory and its Wikipedia folder both select all installed collections. To isolate a different library, set the variable in the terminal used to start the bridge manually.

```sh
export MUSE_LIBRARY="/path/to/Extracted/Wikipedia"
python3 muse_search.py 'What is an aftershock?'
```

- Use UTF-8 Markdown with exactly one category directory below the library root, such as `General/Aftershock.md`. Choose unique filenames because citations omit directories.
- The indexer skips everything through the first standalone `---` line as attribution metadata. Omit the divider for plain text articles. Keep source, revision and license information with each article.
- To expand the library, supply your own exports. This version does not read ZIM archives or download articles. Use a curated subset that fits in memory.
- Restart the bridge after changing files. The index is rebuilt in memory at startup.

## Connect local chat

The tested macOS setup uses Muse Glimmer. The launcher, Python scripts and settings still use the Muse name. To run G.E.C.K.O. with another compatible GGUF model, follow the [manual setup](#manual-setup-and-anythingllm-settings).

### macOS launcher for the tested setup

[Start-Muse-Offline.command](Start-Muse-Offline.command) expects Ollama with its bundled `llama-server`, the `ollama` CLI and AnythingLLM in the standard macOS installation locations. Place `Muse-Glimmer-1.5-30B-abliterated-Mix-12G.gguf` in the project root. The launcher also needs `nomic-embed-text-v1.5.Q4_K_M.gguf` there unless Ollama already has `nomic-embed-local`.

```sh
./Start-Muse-Offline.command --check
./Start-Muse-Offline.command
```

The first command checks the main prerequisites and prints library counts. The second starts the model and bridge and opens AnythingLLM. It stops a running Ollama model named `muse-12g` to free memory. Keep the terminal open and continue with step 3 below. Press Ctrl-C to stop the bridge and model.

### Manual setup and AnythingLLM settings

You need a compatible GGUF chat model, a local llama-server executable and a chat client such as AnythingLLM. Obtain the software and model separately under their respective licenses.

1. Start the model in one terminal. Set `LLAMA_SERVER` to the executable path if it is outside your PATH.

   ```sh
   ./start-model.sh "/path/to/chat-model.gguf"
   ```

   The launcher requests a 16,384-token context and one slot. Adjust these options for the model and available memory.

2. In another terminal, set `MUSE_LIBRARY` if needed and start the bridge.

   ```sh
   python3 muse_bridge.py
   ```

3. In AnythingLLM, record your existing provider settings before changing them. Select Generic OpenAI, enter `http://127.0.0.1:8002/v1` as the base URL, use model `muse-fast` and set the context to 16384. The bridge does not require a secret. Use a placeholder if the client requires a key. Leave your embedding configuration unchanged.

4. Send a text message in chat mode. Put each question on its own line.

   ```text
   What is an amateur radio station?
   What is an uninterruptible power supply?
   ```

5. Look for `Library search` in the bridge terminal. Check citations against the files. The bridge asks the model to cite supported claims inline with `[filename.md]`. It appends **Local sources retrieved** to ordinary text answers when it supplied excerpts. This lists all files sent to the model, including ones it may have ignored. The bridge flags unrecognized bracketed filenames and common underscore tags. It cannot verify whether a cited passage actually supports a claim. AnythingLLM source cards reflect its own retrieval.

   Copy a source path into Finder with Shift+Command+G. Manuals use PDF viewer page numbers. Citations contain absolute filesystem paths, so review them before sharing transcripts.

Press Ctrl-C in each terminal to stop. Restore the client's previous provider settings to use it independently of the bridge.

## How retrieval works

The bridge forwards model listing and chat completion requests to `127.0.0.1:8001`. For the latest user text, SQLite FTS5 ranks passages with BM25. A small offline vocabulary in `muse_search.py` expands everyday phrases such as “clean water” and “lost power”. Search boosts matching article titles and passages covering multiple concepts, and limits expanded results to three passages per article. For Wikipedia exports it skips end matter beginning at See also, References or External links. Phrases outside the vocabulary still use keyword search. The emergency path takes turns across clauses and question lines within roughly 6,100 characters. A separate planning path matches subjects across the entire request, ranks technical excerpts within each subject and mixes in relevant humanitarian material. It takes one passage per group before a second round, caps each book at two pages and allows up to 15,500 characters for three or more groups. Long client histories reduce this allowance. Character limits are approximate token safeguards. The in-memory index rebuilds at startup. Both paths use one model call. The model can offer practical advice beyond the excerpts. The bridge asks it to cite filenames only for supported claims and explain important uncertainties.

Automatic search filters weak matches and keeps the client’s system prompt, context and chat history. The bridge has no persistent memory of its own. The model can use only the history and memories the client sends. Use AnythingLLM chat mode and remove any workspace instruction that limits answers to documents if you want broader advice.

The optional `wiki:` prefix relaxes the match filter and replaces recognized AnythingLLM retrieval context with local excerpts. The model can still use its own knowledge. With no matching passages, the bridge forwards the original request unchanged.

## Check a resource budget

Send a single message beginning with `calc:` followed by JSON in the bridge. It returns the calculation directly in streaming or ordinary chat mode without invoking the model. The same object works on the command line without the prefix.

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

Both listeners use loopback and have no authentication. Keep them private. Every client using the bridge can query the same library across workspaces. Only include files you intend to share with those clients. The bridge logs matching filenames. Review the chat client's own storage, network and embedding settings before relying on offline operation.

No model weights, ZIM archives, chat databases or personal settings are distributed here. The Git ignore rules allow only the reviewed project files. Update the allowlist deliberately when adding source files.

## Sources and licensing

The Markdown articles are adapted from English Wikipedia by Wikipedia contributors and distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) unless otherwise noted. Each file identifies the original article, revision, license and conversion changes. Images and navigation were omitted. Some captions refer to missing diagrams. The [manifest](Extracted/Wikipedia/manifest.json) records source revisions, file sizes and SHA-256 hashes.

The [guide manifest](Extracted/sources.json) and [manual instructions](Extracted/Manuals/README.md) link to publisher copies. Downloaded publications and their extracted text remain local and subject to their original terms. The Sphere Handbook, fourth edition, is © Sphere Association, 2018. Check the copyright page before sharing copies.
