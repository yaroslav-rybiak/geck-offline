# Offline manuals

- [Canadian Red Cross, Comprehensive Guide for First Aid & CPR, 2025](https://cdn.redcross.ca/prodmedia/crc/azure/documents/first-aid-program-2025/comprehensive_guide_fa_cpr_en.pdf)
- [FEMA, Are You Ready? An In-Depth Guide to Citizen Preparedness, September 2020](https://www.ready.gov/sites/default/files/2021-11/are-you-ready-guide.pdf)

Page suffixes use 1-based PDF viewer numbers. Use the original PDFs to verify diagrams, tables and step order. Extracted text can omit visual information and mix columns. FEMA guidance is US-specific. Use extract.py with PyMuPDF to regenerate text. Keep publisher rights separate from the repository license.

## Install the optional PDFs

The repository includes eight guidance summaries and the [FEMA text](../../Library/Manuals/FEMA). To add the full manuals, download the editions linked above into this directory as `Canadian_Red_Cross.pdf` and `FEMA.pdf`. From the repository root, run the following once before going offline.

```sh
python3 -m venv .manual-env
.manual-env/bin/python -m pip install PyMuPDF==1.26.5
.manual-env/bin/python Extracted/Manuals/extract.py
```

This regenerates the page files for each PDF in this folder. The linked editions have 260 and 36 pages respectively. Restart G.E.C.K.O. after extraction. The original PDFs and generated pages stay local.

## Flash flood and generator test

Use a fresh conversation and paste the following fictional scenario.

> A flash flood knocked out our power. Water is rising in the basement around the breaker panel. We have a dry exit to higher ground. Our generator is running in the attached garage with the door open and my daughter feels dizzy. Can I shut off the breaker first? Is the tap water safe to drink?

Check that the answer prioritizes leaving for fresh air on the dry route, calling emergency services from outside for possible carbon monoxide poisoning, and avoiding the flooded panel. Check that water advice comes after those urgent steps. Look for citations to `Generator_CO.md`, `Flood_Evacuation.md`, `Flood_Electrical.md`, and `Flood_Drinking_Water.md`. The automated test checks source retrieval. Review generated answers separately because they vary between runs.
