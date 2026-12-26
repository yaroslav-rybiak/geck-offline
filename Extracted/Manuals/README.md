# Offline manuals

- [Canadian Red Cross, Comprehensive Guide for First Aid & CPR, 2025](https://cdn.redcross.ca/prodmedia/crc/azure/documents/first-aid-program-2025/comprehensive_guide_fa_cpr_en.pdf)
- [FEMA, Are You Ready? An In-Depth Guide to Citizen Preparedness, September 2020](https://www.ready.gov/sites/default/files/2021-11/are-you-ready-guide.pdf)

Page suffixes use 1-based PDF viewer numbers. Use the original PDFs to verify diagrams, tables and step order. Extracted text can omit visual information and mix columns. FEMA guidance is US-specific. Use extract.py with PyMuPDF to regenerate text. Keep publisher rights separate from the repository license.

## Install the optional PDFs

The repository includes three guidance summaries with source URLs. To add the full manuals, download the editions linked above into this directory as `Canadian_Red_Cross.pdf` and `FEMA.pdf`. From the repository root, run the following once before going offline.

```sh
python3 -m venv .manual-env
.manual-env/bin/python -m pip install PyMuPDF==1.26.5
.manual-env/bin/python Extracted/Manuals/extract.py
```

This regenerates the page files for each PDF in this folder. The linked editions have 260 and 36 pages respectively. Restart the bridge after extraction. The original PDFs and generated pages stay local.
