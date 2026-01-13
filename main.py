import pyautogui
import time
import sys
import ctypes
from datetime import datetime


def is_workday():
    """Check if today is a workday (Monday-Friday)"""
    day_of_week = datetime.now().weekday()
    return day_of_week < 5  # Monday=0, Sunday=6


def is_work_hours():
    """Check if current time is within work hours (9am-11:30am or 1pm-6pm)"""
    now = datetime.now()
    current_time = now.time()

    # Morning session: 9:00 AM to 11:30 AM
    morning_start = datetime.strptime("09:00", "%H:%M").time()
    morning_end = datetime.strptime("11:30", "%H:%M").time()

    # Afternoon session: 1:00 PM to 6:00 PM
    afternoon_start = datetime.strptime("13:00", "%H:%M").time()
    afternoon_end = datetime.strptime("18:00", "%H:%M").time()

    in_morning = morning_start <= current_time <= morning_end
    in_afternoon = afternoon_start <= current_time <= afternoon_end

    return in_morning or in_afternoon


def is_screen_locked():
    """Check if the screen is locked (Windows only)"""
    if sys.platform == 'win32':
        try:
            user32 = ctypes.windll.User32
            # GetForegroundWindow returning 0 usually indicates a locked state or no active window
            return user32.GetForegroundWindow() == 0
        except Exception:
            return False
    return False


def should_jiggle():
    """Check if mouse should jiggle now"""
    return is_workday() and is_work_hours() and not is_screen_locked()


def jiggle_mouse():
    """Make a micro mouse movement and key press to prevent sleep"""
    # Move by 1 pixel
    pyautogui.moveRel(1, 0, duration=0.1)

    # Press Scroll Lock
    pyautogui.press('scrolllock')

    # Move back to original position
    time.sleep(0.1)
    pyautogui.moveRel(-1, 0, duration=0.1)


def main():
    print("JiggleWork started!")
    print("Work hours: 9:00 AM - 11:30 AM and 1:00 PM - 6:00 PM")
    print("Work days: Monday - Friday")
    print("Press Ctrl+C to stop\n")

    # Fail-safe: move mouse to top-left corner to abort
    pyautogui.FAILSAFE = True

    # Interval between jiggles (in seconds)
    jiggle_interval = 60

    try:
        while True:
            if should_jiggle():
                status = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Jiggling..."
                print(status)
                jiggle_mouse()
            else:
                status = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Outside work hours - sleeping..."
                print(status)

            time.sleep(jiggle_interval)
    except KeyboardInterrupt:
        print("\nJiggleWork stopped!")


if __name__ == "__main__":
    main()
