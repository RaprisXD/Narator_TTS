import sys
import narator_tts

if __name__ == "__main__":
    try:
        narator_tts.menu_utama()
    except KeyboardInterrupt:
        print("\nProgram dihentikan.")
        sys.exit()