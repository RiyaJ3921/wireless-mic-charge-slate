
# Wireless Mic Charge Slate

## 1. Project Overview

Wireless Mic Charge Slate is a Python Tkinter desktop application designed to manage and monitor the battery levels of wireless microphones used in theatre and live stage productions.

The application allows users to manually enter microphone battery percentages, monitor charge levels, identify microphones requiring charging, and manage microphone records.

## 2. Project Objectives

- Monitor wireless microphone battery levels.
- Display battery percentage visually.
- Identify microphones with low battery.
- Add new microphones.
- Update battery percentages.
- Remove microphone records.
- Reset the dashboard.

## 3. Technologies Used

- Python 3
- Tkinter
- ttk (Themed Tkinter Widgets)

## 4. Features

### Microphone Management
- Add microphones with unique names.
- Update battery percentages.
- Remove microphones.
- Reset all microphone records.

### Battery Monitoring
- Display battery percentage.
- Show visual battery progress bars.
- Identify battery status.

### Battery Categories

| Battery Level | Status |
|---|---|
| 70–100% | Good |
| 30–69% | Medium |
| 0–29% | Low - Charge Required |

### Dashboard
- Total microphones.
- Good battery count.
- Medium battery count.
- Low battery count.

## 5. Project Structure

WIRELESS_MIC_CHARGE_SLATE/
- main.py
- README.md
- requirements.txt

## 6. Installation

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

### Step 2: Open the project folder

Open the folder in Visual Studio Code.

### Step 3: Open the terminal

Use:

Ctrl + `

### Step 4: Run the application

Execute:

python main.py

Alternatively, on Windows:

py main.py

## 7. Requirements

Python 3.9 or later is recommended.

Tkinter and ttk are included with most standard Python installations.

No external Python packages are required.

## 8. How to Use

1. Launch the application.
2. View the sample microphones.
3. Click ADD MICROPHONE to add a microphone.
4. Enter its name and battery percentage.
5. Click UPDATE BATTERY to change its charge level.
6. Click REMOVE MICROPHONE to delete a record.
7. Check the dashboard for low-battery microphones.
8. Click RESET ALL to restore the original sample records.

## 9. Expected Output

The application displays a professional theatre-style dashboard containing:

- Microphone cards.
- Battery progress bars.
- Battery percentage.
- Good, Medium and Low status.
- Summary statistics.
- Microphone management controls.

## 10. Limitations

- Battery levels are entered manually.
- The application does not connect to physical wireless microphones.
- Microphone information is stored in memory and is not saved after closing the application.
- Reset restores the original sample records.

## 11. Future Enhancements

- SQLite database integration.
- Save microphone records permanently.
- Automatic low-battery alerts.
- Search and filter microphones.
- Export battery reports.
- Connect to compatible wireless microphone monitoring systems.

## 12. Conclusion

Wireless Mic Charge Slate provides a simple and user-friendly solution for monitoring wireless microphone battery levels in theatre and live production environments.

The project demonstrates Python GUI development, event handling, data management, and visual status monitoring.
