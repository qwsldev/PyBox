# PyBox

![Python](https://img.shields.io/badge/Python-3.10+-5E84C4?style=flat-square&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-2E8B8B?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)

A clean, lightweight desktop utility suite built with Python and CustomTkinter. Designed with a Nord-inspired color palette and full Light/Dark/System theme support.

## Screenshots

<img width="1499" height="577" alt="Password Generator and System Monitor in-app screenshot" src="https://github.com/user-attachments/assets/c8ff3be7-2e6e-4a0a-b93d-2163e3db25a2" />

<img width="1499" height="579" alt="QR Creator and Focus Timer in-app screenshot" src="https://github.com/user-attachments/assets/ddc2eb8e-4ec2-47c9-bd46-57d73c4b76a1" />

## Features

- **Password Generator** — Cryptographically secure password generation (`secrets`) with customizable length (1–24), digits, and full/basic symbol sets + one-click clipboard copy.
- **QR Creator** — Instant QR code generation with preset & custom colors, error correction levels (`L`, `M`, `Q`, `H`), border scaling, and PNG export.
- **Focus Timer** — Pomodoro-style countdown timer with presets (`25m`, `5m`, `15m`), custom duration input (up to 180 mins), progress bar, and sound alert.
- **System Monitor** — Multithreaded real-time hardware dashboard (`psutil`) featuring a live CPU load graph, RAM and disk usage, network speeds, uptime, and top RAM-consuming process.
- **System Tray & Settings** — Minimize to system tray on close (`pystray`), persistent `config.json`, `Light`/`Dark`/`System` themes, `Always On Top` pin mode, and one-click settings reset.

## Keyboard Shortcuts

- `1` – `5` — Switch between tools (Password Generator, QR Creator, Focus Timer, System Monitor, Settings)
- `Space` — Start or pause the Focus Timer
- `Enter` — Generate a new password or render a QR code

## Tech Stack & Highlights

- **UI & Styling:** CustomTkinter with bundled custom fonts (`Inter`, `JetBrains Mono`) and Nord-inspired Light/Dark/System themes.
- **Multithreading:** Non-blocking background daemon threads (`threading` + `psutil`) for real-time hardware polling without UI freezes.
- **System Integration:** Native Windows system tray support (`pystray` + programmatic icon rendering via `Pillow`) and persistent JSON configuration.
- **Standalone Ready:** PyInstaller-compatible resource resolution (`_MEIPASS`) for single-file `.exe` builds.

## Roadmap

- Desktop notifications when the Focus Timer finishes
- Quick actions from the system tray menu (e.g., instant password generation to clipboard)
- Minimize to tray on window minimize

## Download

Don't want to install Python? Download the standalone `PyBox.exe` from the [Releases](https://github.com/qwsldev/PyBox/releases) page.

## Installation & Run (from source)

1. Clone the repository:
   ```bash
   git clone https://github.com/qwsldev/PyBox.git
   cd PyBox
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   python pybox.py
   ```

If you find this project useful, consider giving it a ⭐!
