![spankpy logo](spankpy_logo.png)

# spankpy

A Python script that plays dynamic sound effects based on how fast you move (or "spank") your mouse across your screen! 
The harder and faster you move your mouse, the louder the sound that plays.

## Features
- **Velocity Tracking**: Tracks your mouse cursor speed in real-time. Casual movements are ignored (the threshold is set to an aggressive 8,000 pixels/sec). You really have to give it a slap to trigger it!
- **Dynamic Volume**: The volume scales linearly with your mouse speed. Reach 20,000 pixels/sec to get the maximum 100% volume.
- **Configurable Voices**: Load your own custom audio sets. You can easily select between reading from a `female_sounds` folder or a `male_sounds` folder using command line arguments.

## Setup Instructions

**Install Dependencies**
Make sure you have the required Python libraries installed. Open a terminal in this directory and run:
```cmd
pip install -r requirements.txt
```

## How to Run

By default, the script looks for audio in the `female_sounds` directory.
```cmd
python spankpy.py
```

If you want to use the audio from the `male_sounds` directory instead, pass the `--voice` argument:
```cmd
python spankpy.py --voice male
```

To stop the detector, simply return to your terminal and press `Ctrl + C`!
