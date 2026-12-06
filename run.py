
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def main():
    worker = None
    flask = None

    try:
        print("Starting Reelcraft-AI...")

        # Start the background reel-generation worker
        worker = subprocess.Popen(
            [sys.executable, str(BASE_DIR / "generate_process.py")],
            cwd=BASE_DIR
        )

        # Start the Flask application
        flask = subprocess.Popen(
            [sys.executable, str(BASE_DIR / "main.py")],
            cwd=BASE_DIR
        )

        print("Reelcraft-AI is running.")
        print("Open http://127.0.0.1:5000 in your browser.")
        print("Press Ctrl+C to stop both processes.")

        flask.wait()

    except KeyboardInterrupt:
        print("\nStopping Reelcraft-AI...")

    finally:
        for process in (flask, worker):
            if process and process.poll() is None:
                process.terminate()

        for process in (flask, worker):
            if process:
                process.wait()

        print("Application stopped.")


if __name__ == "__main__":
    main()
