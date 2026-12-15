# TICKLY (Time it, Check it, Happily!): A Pomodoro and Study Tracker App for College Students

A tiny desktop app for studying with the Pomodoro technique while tracking your progress through a **daily heatmap** and a **streak**. Built with Python and PySide6 (Qt).

## UI Apps

| Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
| :---: | :---: | :---: | :---: | :---: |
| <img src="./screenshots/Screenshot 2026-12-15 181720.png" width="150" alt="Theme 1" /> | <img src="./screenshots/Screenshot 2026-12-15 181908.png" width="150" alt="Theme 2" /> | <img src="./screenshots/Screenshot 2026-12-15 181925.png" width="150" alt="Theme 3" /> | <img src="./screenshots/Screenshot 2026-12-15 181950.png" width="150" alt="Widget 1" /> | <img src="./screenshots/Screenshot 2026-12-15 181959.png" width="150" alt="Widget 2" /> |
| <img src="./screenshots/Screenshot 2026-12-15 182008.png" width="150" alt="Widget 3" /> | <img src="./screenshots/Screenshot 2026-12-15 182015.png" width="150" alt="Widget 4" /> | <img src="./screenshots/Screenshot 2026-12-15 182023.png" width="150" alt="Widget 5" /> | <img src="./screenshots/Screenshot 2026-12-15 182552.png" width="150" alt="Theme 4" /> | <img src="./screenshots/Screenshot 2026-12-15 182602.png" width="150" alt="Theme 5" /> |
| <img src="./screenshots/Screenshot 2026-12-15 182612.png" width="150" alt="Theme 6" /> | <img src="./screenshots/Screenshot 2026-12-15 182619.png" width="150" alt="Theme 7" /> | <img src="./screenshots/Screenshot 2026-12-15 182638.png" width="150" alt="Theme 8" /> | <img src="./screenshots/Screenshot 2026-12-15 182646.png" width="150" alt="Theme 9" /> | <img src="./screenshots/Screenshot 2026-12-15 182703.png" width="150" alt="Theme 10" /> |

## Features

- **Automatic study & break timer**: set your own study duration (default 20 minutes). Break time is calculated automatically as **1/5 of the study duration** (25 minutes of study → 5 minutes of break).
- **Log your topic & goals**: enter today's topic and add goals as a checklist.
- **Monthly progress heatmap**: each day is colored by your total study minutes, with month-to-month navigation.
- **Daily details**: click a date on the heatmap to open a popup showing the topics, duration, and goals you completed.
- **Study streak**: counts how many days in a row you have studied.
- **5 color themes** that change together with the background: Midnight Dream, Twilight, Candy, Lemon, and Mono.
- **Mini timer**: shrink the app into a small timer widget so it doesn't get in your way while studying.
- **Local data storage** in a JSON file, with no account and no internet required.

## Tech Stack

- Python 3.10 or newer
- [PySide6](https://doc.qt.io/qtforpython-6/) (Qt for Python)

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/<username>/TICKLY.git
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
TOMODORO/
├── main.py            # the entire application code
├── backgrounds/       # background image for each theme (PNG)
│   ├── 1_navy.png
│   ├── 2_Navy.png
│   ├── 3_Pink.png
│   ├── 4_Green.png
│   └── 5_white.png
├── study_logs.json    # created automatically, stores study history (ignored by git)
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

Made by **<Ryan Teja A., Prayoga Aliffiant F. A., Lidenia A. N. Paulina F. D. S.>**.
