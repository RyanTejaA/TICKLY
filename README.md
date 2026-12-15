# TICKLY (Time it, Check it, Happily!): A Pomodoro and Study Tracker App for College Students

A tiny desktop app for studying with the Pomodoro technique while tracking your progress through a **daily heatmap** and a **streak**. Built with Python and PySide6 (Qt).

## UI Application Themes & Views

|  | Midnight Dream | Twilight | Lemon | Candy | Mono |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Task** | <img src="assets/theme1-task.png" alt="Dark Navy & Olive Task" width="160" /> | <img src="assets/theme2-task.png" alt="Navy & Warm Cream Task" width="160" /> | <img src="assets/theme3-task.png" alt="Mint & Yellow Task" width="160" /> | <img src="assets/theme4-task.png" alt="Lavender & Purple Task" width="160" /> | <img src="assets/theme5-task.png" alt="Monochrome Tribal Task" width="160" /> |
| **Progress** | <img src="assets/theme1-progress.png" alt="Dark Navy & Olive Progress" width="160" /> | <img src="assets/theme2-progress.png" alt="Navy & Warm Cream Progress" width="160" /> | <img src="assets/theme3-progress.png" alt="Mint & Yellow Progress" width="160" /> | <img src="assets/theme4-progress.png" alt="Lavender & Purple Progress" width="160" /> | <img src="assets/theme5-progress.png" alt="Monochrome Tribal Progress" width="160" /> |
| **Mini Timer** | <img src="assets/theme1-mini.png" alt="Dark Navy & Olive Mini Timer" width="160" /> | <img src="assets/theme2-mini.png" alt="Navy & Warm Cream Mini Timer" width="160" /> | <img src="assets/theme3-mini.png" alt="Mint & Yellow Mini Timer" width="160" /> | <img src="assets/theme4-mini.png" alt="Lavender & Purple Mini Timer" width="160" /> | <img src="assets/theme5-mini.png" alt="Monochrome Tribal Mini Timer" width="160" /> |

## Features

- **Automatic study & break timer**: set your own study duration (default 20 minutes). Break time is calculated automatically as **1/5 of the study duration** (25 minutes of study → 5 minutes of break).
- **Log your topic & goals**: enter today's topic and add goals as a checklist.
- **Monthly progress heatmap**: each day is colored by your total study minutes, with month-to-month navigation.
- **Daily details**: click a date on the heatmap to open a popup showing the topics, duration, and goals you completed.
- **Study streak**: counts how many days in a row you have studied.
- **5 color themes** that change together with the background: Midnight Dream, Twilight, Lemon, Candy, and Mono.
- **Mini timer**: shrink the app into a small timer widget so it doesn't get in your way while studying.
- **Local data storage** in a JSON file, with no account and no internet required.

## Tech Stack

- Python 3.10 or newer
- [PySide6](https://doc.qt.io/qtforpython-6/) (Qt for Python)

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/RyanTejaA/TICKLY.git
   cd TICKLY
   ```

2. **(Optional) Create a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install PySide6
   ```

4. **Run the app** (from the project folder, so the `backgrounds/` folder can be found)

   ```bash
   python main.py
   ```

## How to Use

1. **Set the duration**: click the minutes number in the middle of the screen, then type the study duration you want.
2. **Enter a topic & goals**: write your study topic, then type a goal and press `Enter` to add it to the checklist.
3. **Start**: press the ▶ button in the middle. Press it again to pause. The **RESET** button restores the timer.
4. **When the session ends**: once the timer runs out, your session is logged automatically (topic, minutes, and the goals you checked), and the timer moves to the break phase.
5. **View your progress**: flip the switch at the top of the card to go to the **Tickly Progress** page (the heatmap).
6. **Change the theme**: the ◀ ▶ triangle buttons next to the play button switch the theme and background.
7. **Mini timer**: the `−` button in the top corner shrinks the app into a mini timer; press `+` to go back.

### Heatmap color scale

| Total study minutes per day | Color level |
| --- | --- |
| 0 | Lightest (empty) |
| 1 – 24 | Level 1 |
| 25 – 49 | Level 2 |
| 50 – 89 | Level 3 |
| 90 and above | Level 4 (darkest) |

### How the streak is calculated

The streak counts backwards from today for as long as each day has at least 1 minute of study. If you haven't studied yet today, the streak is still counted from yesterday, so it doesn't break right away.

## Project Structure

```
TICKLY/
├── main.py              # the entire application code
├── backgrounds/         # background image for each theme (PNG)
│   ├── 1_Midnight_dream.png
│   ├── 2_Twilight.png
│   ├── 3_Candy.png
│   ├── 4_Lemon.png
│   └── 5_Mono.png
├── assets/              # README screenshots (and optional popup icons)
├── study_logs.json      # created automatically, stores study history (ignored by git)
└── .gitignore
```

An optional `assets/` folder is created automatically when the app runs. Put a PNG image in it if you want a small icon in the daily detail popup.

## Data Format

Study history is stored in `study_logs.json` in this format:

```json
{
  "2026-12-15": [
    {
      "activity": "Linear Algebra & Matrices",
      "goals": ["Understand the concepts", "Note the key points"],
      "minutes": 25
    }
  ]
}
```

Delete this file if you want to start your progress over from scratch.

## Roadmap

- [ ] Notification or sound when the timer finishes
- [ ] Custom break ratio setting
- [ ] Export study history
- [ ] Installer package (`.exe`) via PyInstaller

## Author

Made by:
- Rakryan Teja Abhimata (145)
- Prayoga Aliffiant Farista Ananto (120)
- Lidenia A. N. Paulina Filipe Da Silva (187)
