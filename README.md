# TICKLY (Time it, Check it, Happily!): A Pomodoro and Study Tracker App for College Students

A tiny desktop app for studying with the Pomodoro technique while tracking your progress through a **daily heatmap** and a **streak**. Built with Python and PySide6 (Qt).

<img width="270" height="110" alt="Screenshot 2026-12-15 182023" src="https://github.com/user-attachments/assets/056711a8-0619-4ff8-b89e-d2f43d541925" />
<img width="270" height="110" alt="Screenshot 2026-12-15 182015" src="https://github.com/user-attachments/assets/4a1bd32c-c4c8-4694-b606-675d1224bf6d" />
<img width="270" height="110" alt="Screenshot 2026-12-15 182008" src="https://github.com/user-attachments/assets/8b197bc2-d286-42d8-8488-3e601d5e288d" />
<img width="270" height="110" alt="Screenshot 2026-12-15 181959" src="https://github.com/user-attachments/assets/be053cd3-ed49-4030-91eb-16edaafe0439" />
<img width="270" height="110" alt="Screenshot 2026-12-15 181950" src="https://github.com/user-attachments/assets/5fdabdb2-d483-4a37-b1a9-9a27cbdc1983" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181943" src="https://github.com/user-attachments/assets/94dcfd63-70dd-4214-a833-4f28378b5156" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181939" src="https://github.com/user-attachments/assets/85b8a19e-db85-45ea-a676-c6cd20c72b7c" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181935" src="https://github.com/user-attachments/assets/12b5d90c-b82d-413d-961e-32a031e17113" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181931" src="https://github.com/user-attachments/assets/7a140052-12a2-4922-9708-45f88b41459f" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181925" src="https://github.com/user-attachments/assets/f1c5efac-c273-4592-9dbd-af1b6b2a8b7c" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181917" src="https://github.com/user-attachments/assets/aa0780c6-f162-4258-8120-1d8b46e70567" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181913" src="https://github.com/user-attachments/assets/4fb0c2e3-af56-4da3-af91-937fb66bfa75" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181908" src="https://github.com/user-attachments/assets/ad9233bc-07d8-481b-a1dd-20c69a089e49" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181851" src="https://github.com/user-attachments/assets/30830c9c-c959-42db-a435-d813c4f9a654" />
<img width="287" height="539" alt="Screenshot 2026-12-15 181720" src="https://github.com/user-attachments/assets/6fee6861-8305-4705-a8fc-6f839c231c6f" />
---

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
