# JiggleWork Usage

## Overview
JiggleWork is a utility to prevent your computer from sleeping during work hours by simulating micro mouse movements and key presses.

## Features
- **Work Hours Only**: Active only during defined work hours (9:00-11:30, 13:00-18:00) on weekdays.
- **Smart Detection**: Checks if the screen is locked (Windows support) and stops jiggling to allow the system to rest/secure itself.
- **Activity Simulation**:
    - Moves mouse 1 pixel.
    - Presses 'Scroll Lock' key.
    - Moves mouse back.

## Requirements
- Python 3.11+
- Windows (for lock screen detection features)

## Installation
```bash
cd jigglework
pip install -e .
```

## Running
```bash
python main.py
```
