import time
import os
import winsound

def play_sound(file_path):
    winsound.PlaySound(file_path, winsound.SND_ASYNC)

def main():
    duration = 30  
    sound_file = "explosion.wav"  

    print("Your device will blow up in 30 seconds!")
    play_sound(sound_file)

    for i in range(duration, 0, -1):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"Your device will blow up in {i} seconds!")
        time.sleep(1)

    os.system('cls' if os.name == 'nt' else 'clear')
    print("BOOM! Your device has blown up!")
    play_sound(sound_file)

if __name__ == "__main__":
    main()
