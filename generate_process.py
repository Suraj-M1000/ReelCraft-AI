
import os
import time
import uuid
import subprocess
from pathlib import Path

from Text_to_audio import text_to_speech_file


# Project directories
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "user_uploads"
REELS_DIR = BASE_DIR / "static" / "reels"

DONE_FILE = BASE_DIR / "done.txt"
FAILED_FILE = BASE_DIR / "failed.txt"

POLL_INTERVAL = 4


def read_folder_ids(file_path):
    """Read processed folder IDs from a tracking file."""

    if not file_path.exists():
        return set()

    with open(file_path, "r", encoding="utf-8") as f:
        return {line.strip() for line in f if line.strip()}


def record_folder(file_path, folder_id):
    """Record a folder ID in a tracking file."""

    with open(file_path, "a", encoding="utf-8") as f:
        f.write(folder_id + "\n")


def text_to_audio(folder_path):
    """Read narration and generate its audio file."""

    desc_path = folder_path / "desc.txt"

    with open(desc_path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        raise ValueError("Narration text is empty.")

    text_to_speech_file(text, folder_path.name)


def create_reel(folder_path):
    """Combine uploaded images and narration into an MP4 reel."""

    input_file = folder_path / "input.txt"
    audio_file = folder_path / "audio.mp3"
    output_file = REELS_DIR / f"{folder_path.name}.mp4"

    if not input_file.exists():
        raise FileNotFoundError("input.txt not found.")

    if not audio_file.exists() or audio_file.stat().st_size == 0:
        raise FileNotFoundError("Generated audio file is missing or empty.")

    REELS_DIR.mkdir(parents=True, exist_ok=True)

    command = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "input.txt",
        "-i", str(audio_file),
        "-vf",
        "scale=1080:1920:force_original_aspect_ratio=decrease,"
        "pad=1080:1920:(1080-iw)/2:(1920-ih)/2:black",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "-r", "30",
        "-pix_fmt", "yuv420p",
        str(output_file)
    ]

    subprocess.run(
        command,
        cwd=folder_path,
        check=True
    )

    if not output_file.exists() or output_file.stat().st_size == 0:
        raise RuntimeError("FFmpeg did not produce a valid output file.")


def process_folder(folder_path):
    """Run the complete reel-generation process."""

    print(f"\nProcessing: {folder_path.name}")

    text_to_audio(folder_path)
    print("Audio generated successfully.")

    create_reel(folder_path)
    print("Reel generated successfully.")


def worker():
    """Continuously check for uploads ready to process."""

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    REELS_DIR.mkdir(parents=True, exist_ok=True)

    print("Reel generation worker started.")

    while True:
        done_folders = read_folder_ids(DONE_FILE)
        failed_folders = read_folder_ids(FAILED_FILE)

        for folder_path in UPLOAD_DIR.iterdir():

            if not folder_path.is_dir():
                continue

            folder_id = folder_path.name

            # Ignore folders that are not valid UUIDs.
            try:
                uuid.UUID(folder_id)
            except ValueError:
                continue

            # Process only completed uploads.
            if not (folder_path / "_ready").exists():
                continue

            # Skip already processed or failed uploads.
            if folder_id in done_folders or folder_id in failed_folders:
                continue

            try:
                process_folder(folder_path)

                record_folder(DONE_FILE, folder_id)
                done_folders.add(folder_id)

                print(f"Completed: {folder_id}")

            except Exception as error:

                print(f"Failed to process {folder_id}: {error}")

                record_folder(FAILED_FILE, folder_id)
                failed_folders.add(folder_id)

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    worker()
