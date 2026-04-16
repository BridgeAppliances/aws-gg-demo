# IoT Fleet Management with AWS Greengrass

## Overview
This repository contains demo code and resources for the presentation:

**IoT Fleet Management with AWS Greengrass** - Managing a Raspberry Pi Fleet Using the AWS Ecosystem

- **Presented by:** Gabe Demanche
- **Event:** AWS Portsmouth User Group
- **Date:** April 16, 2026

The demo showcases how to manage a fleet of Raspberry Pi devices using AWS Greengrass and related AWS services. It includes both a backend API and a frontend UI, as well as build scripts and deployment recipes.

---

## Repository Structure

- `pi-demo-api/` — Python backend API for device management
  - `main.py` — Main API entry point
  - `requirements.txt` — Python dependencies
  - `build.sh`, `run_build.py` — Build scripts
  - `greengrass-build/` — Artifacts and recipes for AWS Greengrass deployment
- `pi-demo-ui/` — Frontend UI (Vite + React)
  - `src/` — React source code
  - `public/` — Static assets
  - `package.json` — Node.js dependencies
  - `build.sh` — Build script
  - `greengrass-build/` — Artifacts and recipes for AWS Greengrass deployment
- `notes.md` — Project notes

---

## Getting Started

Background into the topics covered can be found in the slide presentation. 

The commands used in the demos along with additional setup steps can be found in `notes.md`

---

## Slides

The slides for the presentation are included in this repository. [Add the file name and link here once added.]

---

## License

This project is for demonstration and educational purposes.

---

## Author

Gabe Demanche

---

