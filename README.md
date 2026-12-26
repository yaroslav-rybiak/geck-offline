# Muse Wiki

Search a local collection of English Wikipedia articles from the terminal or an AnythingLLM chat. Ask naturally in chat. The offline bridge automatically adds relevant local passages and invites Muse to combine them with its training, reasoning and conversation history.

The project grew out of an offline emergency reference library for earthquakes and prolonged outages. The [bundled library](Extracted/Wikipedia) includes 81 articles across seven categories (about 6 MB). Browse the [topic list](topics.txt) or search immediately after cloning. Wikipedia and model answers can be incomplete or wrong. Keep independently verified guidance available.

The repository also includes three emergency guidance summaries. Follow the [offline manual setup](Extracted/Manuals/README.md) to add the Canadian Red Cross and FEMA manuals locally.

## Try it without a model

Use Python 3.9+ with SQLite FTS5. Search and chat use only the standard library. Run these commands from the repository root in a POSIX shell.

```sh
python3 -m unittest
python3 muse_search.py 'What is an aftershock?'
```

Look for `[Aftershock.md]` in the results. This search uses the bundled files and requires no model or ZIM archive.

## Article credits and license

The Markdown articles are adapted from English Wikipedia by Wikipedia contributors and distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) unless otherwise noted. Each file identifies the original article, revision, license and conversion changes. Images and navigation were omitted. Some captions refer to missing diagrams. The [manifest](Extracted/Wikipedia/manifest.json) records source revisions, file sizes and SHA-256 hashes.

## Bring your own articles

The bundled Wikipedia directory also loads local Markdown under `Extracted/Manuals/*/`, including when the launcher sets `MUSE_LIBRARY` explicitly. Other library paths stay isolated.

```sh
export MUSE_LIBRARY="/path/to/Extracted/Wikipedia"
python3 muse_search.py 'What is an aftershock?'
```

- Use UTF-8 Markdown with exactly one category directory below the library root, such as `General/Aftershock.md`. Choose unique filenames because citations omit directories.
- The indexer skips everything through the first standalone `---` line as attribution metadata. Omit the divider for plain text articles. Keep source, revision and license information with each article.
- To expand the library, supply your own exports. This version does not read ZIM archives or download articles. Use a curated subset that fits in memory.
- Restart the bridge after changing files. The index is rebuilt in memory at startup.

## Connect local chat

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

5. Look for `Library search` in the bridge terminal. Check citations against the files. The bridge asks Muse to cite supported claims inline with `[filename.md]`. It appends **Local sources retrieved** to ordinary text answers when it supplied excerpts. This lists all files sent to the model, including ones it may have ignored. AnythingLLM source cards reflect its own retrieval.

   Copy a source path into Finder with Shift+Command+G. Manuals use PDF viewer page numbers. Citations contain absolute filesystem paths, so review them before sharing transcripts.

Press Ctrl-C in each terminal to stop. Restore the client's previous provider settings to use it independently of the bridge.

## How retrieval works

The bridge forwards model listing and chat completion requests to `127.0.0.1:8001`. For the latest user text, SQLite FTS5 ranks passages with BM25. A small offline vocabulary in `muse_search.py` expands everyday phrases such as “clean water” and “lost power”. Search boosts matching article titles and passages covering multiple concepts, and limits expanded results to three passages per article. For Wikipedia exports it skips end matter beginning at See also, References or External links. Phrases outside the vocabulary still use keyword search. The search takes turns across clauses and question lines and supplies roughly 6,100 characters of excerpts. Muse can offer practical advice beyond the excerpts. The bridge asks it to cite filenames only for supported claims and explain important uncertainties.

Automatic search filters weak matches and keeps the client’s system prompt, context and chat history. The bridge has no persistent memory of its own. Muse can use only the history and memories the client sends. Use AnythingLLM chat mode and remove any workspace instruction that limits answers to documents if you want broader advice.

The optional `wiki:` prefix relaxes the match filter and replaces recognized AnythingLLM retrieval context with local excerpts. Muse can still use its own knowledge. With no matching passages, the bridge forwards the original request unchanged.

## Privacy and scope

Both listeners use loopback and have no authentication. Keep them private. Every client using the bridge can query the same library across workspaces. Only include files you intend to share with those clients. The bridge logs matching filenames. Review the chat client's own storage, network and embedding settings before relying on offline operation.

No model weights, ZIM archives, chat databases or personal settings are distributed here. The Git ignore rules allow only the reviewed project files. Update the allowlist deliberately when adding source files.
