import argparse
import math
import os
import random
import time
import pygame
from pynput import mouse

# Initialize pygame mixer for audio
pygame.mixer.init()

def load_sounds(sound_dir):
    """Load all supported sound files from the specified directory."""
    loaded_sounds = []
    if os.path.exists(sound_dir):
        for filename in os.listdir(sound_dir):
            if filename.lower().endswith((".wav", ".ogg", ".mp3", ".flac")):
                try:
                    sound = pygame.mixer.Sound(os.path.join(sound_dir, filename))
                    loaded_sounds.append(sound)
                    print(f"Loaded: {filename}")
                except pygame.error as e:
                    print(f"Failed to load {filename}: {e}")
    return loaded_sounds

class SpankDetector:
    def __init__(self, sounds):
        self.sounds = sounds
        self.last_pos = None
        self.last_time = time.time()
        
        # Tuning parameters
        self.velocity_threshold = 8000  # pixels per second to trigger (adjust as needed)
        self.max_velocity = 20000       # velocity for maximum volume (1.0)
        self.cooldown = 0.5             # seconds between spanks
        
        self.last_trigger_time = 0

    def on_move(self, x, y):
        current_time = time.time()
        
        if self.last_pos is not None:
            dt = current_time - self.last_time
            if dt > 0:
                dx = x - self.last_pos[0]
                dy = y - self.last_pos[1]
                distance = math.hypot(dx, dy)
                
                velocity = distance / dt
                
                # Check if it's a fast movement
                if velocity > self.velocity_threshold and (current_time - self.last_trigger_time) > self.cooldown:
                    print(f"Spank detected! Velocity: {velocity:.2f} px/s")
                    self.play_sound(velocity)
                    self.last_trigger_time = current_time
                    
        self.last_pos = (x, y)
        self.last_time = current_time
        
    def play_sound(self, velocity):
        if not self.sounds:
            return
            
        # Map velocity to volume (0.1 to 1.0)
        volume = (velocity - self.velocity_threshold) / (self.max_velocity - self.velocity_threshold)
        volume = max(0.1, min(1.0, volume))
        
        # Pick a random sound
        sound = random.choice(self.sounds)
        sound.set_volume(volume)
        sound.play()
        print(f"Played sound at volume {volume*100:.0f}%\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mouse Spank Detector")
    parser.add_argument("--voice", choices=["male", "female"], default="female", help="Which sounds to use")
    args = parser.parse_args()
    
    sound_dir = f"{args.voice}_sounds"

    # Ensure sounds directory exists
    if not os.path.exists(sound_dir):
        os.makedirs(sound_dir)
        print(f"Created directory: '{sound_dir}'.")
        
    sounds_list = load_sounds(sound_dir)
    
    if not sounds_list:
        print(f"\n[!] WARNING: No valid sound files found in the '{sound_dir}' directory.")
        print("[!] The script will detect spanks but won't be able to play any sounds.\n")
    else:
        print(f"Successfully loaded {len(sounds_list)} sound(s) from '{sound_dir}'.\n")
        
    detector = SpankDetector(sounds_list)
    
    print("================================")
    print("  Mouse Spank Detector Active!  ")
    print("================================")
    print("- Move your mouse aggressively to trigger!")
    print("- Press Ctrl+C in this terminal to stop.")
    
    # Start the mouse listener
    with mouse.Listener(on_move=detector.on_move) as listener:
        try:
            listener.join()
        except KeyboardInterrupt:
            print("\nExiting...")
