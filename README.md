# G.E.C.K.O.

An offline assistant for emergencies and rebuilding a community. The model and reference library run on your Mac.

## Run on macOS

You need an Apple Silicon Mac, Git, Python 3.9+ and about 8 GB of free disk space.

```sh
git clone https://github.com/yaroslav-rybiak/geck-offline.git
cd geck-offline
./Start-GECKO.command
```

You can also double-click `Start-GECKO.command` in Finder. Once cloned, GECKO runs offline.

The launcher uses Muse Glimmer if it finds `Muse-Glimmer-1.5-30B-abliterated-Mix-12G.gguf` in the project folder or at the path set by `MUSE_MODEL`. Otherwise it uses bundled Qwen3-4B.

Type a question at `You>`. Use `/new` between scenarios and `/exit` to quit.

## Emergency · Calgary in winter

> An earthquake just hit Calgary. I’m home alone, the power is out, and it’s freezing. I think I broke my leg and I’m almost out of drinking water. What do I do first? How do I stay warm and get safe water if I can’t walk? Keep it short.

In a real emergency, call local emergency services as soon as it’s safe. GECKO can make mistakes.

## Fallout · Vault City

> It’s early May. After generations underground, 100 of us are opening the vault near Calgary. We have 180 days of food, seeds, hand tools and a stream that might be contaminated. The vault still works. Can we build a village outside before winter? Walk us through the first 72 hours, the first harvest and the next five years. Show the food and water math. What would make us stay underground?

[Code license](LICENSE) · [Third-party licenses and noncommercial restrictions](NOTICES.md)
