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

A fresh clone includes **81 Wikipedia articles and seven emergency summaries**. The optional downloads add full manuals and practical guides. The tested installation indexed **807 Markdown files** across seven collections. That count includes individual PDF pages and can change as publishers update their material.

| Collection | Coverage | Installation |
|---|---|---|
| [Wikipedia](Extracted/Wikipedia) | Background on disasters, water, energy, health and other [topics](topics.txt) | Included |
| [Manuals](Extracted/Manuals/README.md) | First aid, CPR, disaster preparedness and immediate hazards | Seven summaries included. Canadian Red Cross and FEMA PDFs optional |
| Practical | Food safety, home canning, sanitation, hygiene, communications and outages | Guide download |
| Regional | Alberta evacuation, wildfire and power outage guidance, Canadian winter storms | Guide download |
| Medical | Extreme cold, wildfire smoke, refrigerated medicines and accessibility | Guide download |
| Reference | Canadian household and vehicle emergency checklists | Guide download |
| Humanitarian | Sphere Handbook (2018) on community water, sanitation, shelter, nutrition and health | Guide download |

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

## Use a separate library

The macOS launcher sets `MUSE_LIBRARY` to the project's `Extracted` directory. That directory and its Wikipedia folder both select all seven collections. To isolate a different library, set the variable in the terminal used to start the bridge manually.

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

5. Look for `Library search` in the bridge terminal. Check citations against the files. The bridge asks the model to cite supported claims inline with `[filename.md]`. It appends **Local sources retrieved** to ordinary text answers when it supplied excerpts. This lists all files sent to the model, including ones it may have ignored. AnythingLLM source cards reflect its own retrieval.

   Copy a source path into Finder with Shift+Command+G. Manuals use PDF viewer page numbers. Citations contain absolute filesystem paths, so review them before sharing transcripts.

Press Ctrl-C in each terminal to stop. Restore the client's previous provider settings to use it independently of the bridge.

## How retrieval works

The bridge forwards model listing and chat completion requests to `127.0.0.1:8001`. For the latest user text, SQLite FTS5 ranks passages with BM25. A small offline vocabulary in `muse_search.py` expands everyday phrases such as “clean water” and “lost power”. Search boosts matching article titles and passages covering multiple concepts, and limits expanded results to three passages per article. For Wikipedia exports it skips end matter beginning at See also, References or External links. Phrases outside the vocabulary still use keyword search. The search takes turns across clauses and question lines and supplies roughly 6,100 characters of excerpts. The model can offer practical advice beyond the excerpts. The bridge asks it to cite filenames only for supported claims and explain important uncertainties.

Automatic search filters weak matches and keeps the client’s system prompt, context and chat history. The bridge has no persistent memory of its own. The model can use only the history and memories the client sends. Use AnythingLLM chat mode and remove any workspace instruction that limits answers to documents if you want broader advice.

The optional `wiki:` prefix relaxes the match filter and replaces recognized AnythingLLM retrieval context with local excerpts. The model can still use its own knowledge. With no matching passages, the bridge forwards the original request unchanged.

## Privacy and scope

Both listeners use loopback and have no authentication. Keep them private. Every client using the bridge can query the same library across workspaces. Only include files you intend to share with those clients. The bridge logs matching filenames. Review the chat client's own storage, network and embedding settings before relying on offline operation.

No model weights, ZIM archives, chat databases or personal settings are distributed here. The Git ignore rules allow only the reviewed project files. Update the allowlist deliberately when adding source files.

## Sources and licensing

The Markdown articles are adapted from English Wikipedia by Wikipedia contributors and distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) unless otherwise noted. Each file identifies the original article, revision, license and conversion changes. Images and navigation were omitted. Some captions refer to missing diagrams. The [manifest](Extracted/Wikipedia/manifest.json) records source revisions, file sizes and SHA-256 hashes.

The [guide manifest](Extracted/sources.json) and [manual instructions](Extracted/Manuals/README.md) link to publisher copies. Downloaded publications and their extracted text remain local and subject to their original terms. The Sphere Handbook, fourth edition, is © Sphere Association, 2018. Check the copyright page before sharing copies.
