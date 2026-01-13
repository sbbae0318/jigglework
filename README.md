# JiggleWork

Prevents auto-sleep and screen turn-off during work hours by making micro mouse movements.

## Features

- Automatically jiggles mouse during work hours
- Work hours: 9:00 AM - 11:30 AM and 1:00 PM - 6:00 PM
- Work days: Monday - Friday (excludes weekends)
- Micro movements (1 pixel) that are barely noticeable
- Fail-safe enabled (move mouse to top-left corner to abort)

## Requirements

- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

1. Clone the repository:
```bash
git clone https://github.com/sbbae0318/jigglework.git
cd jigglework
```

2. Install dependencies using uv:
```bash
uv sync
```

## Usage

Run the program using uv:
```bash
uv run main.py
```

The program will:
- Check if it's a workday (Monday-Friday)
- Check if it's within work hours
- Jiggle the mouse every 60 seconds during work hours
- Sleep outside of work hours

To stop the program, press `Ctrl+C`.

### Emergency Stop

If you need to stop the program immediately, move your mouse to the top-left corner of your screen. This will trigger PyAutoGUI's fail-safe feature.

## Configuration

You can modify the following in `main.py`:

- `jiggle_interval`: Change the interval between mouse jiggles (default: 60 seconds)
- Work hours: Modify `is_work_hours()` function to adjust time ranges
- Movement distance: Adjust the pixel movement in `jiggle_mouse()` function

## How It Works

The program runs in a loop and:
1. Checks if it's a workday and within work hours
2. If yes, makes a 1-pixel horizontal mouse movement and moves back
3. Waits for the specified interval before repeating
4. If outside work hours, just sleeps and checks again

This keeps your computer awake during work hours without being disruptive.

## License

MIT
