import os
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs import VoiceSettings
from elevenlabs.client import ElevenLabs
from config import ELEVENLABS_API_KEY

# Project directory
BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "user_uploads"

VOICE_ID = "bIHbv24MWmeRgasZH58o"

elevenlabs = ElevenLabs(              # This create an ElevenLabs SDK client.
    api_key=ELEVENLABS_API_KEY,       # Take the Eleven labs api
)

def text_to_speech_file(text: str, folder: str) -> str:    # As we know that with the help of text_to_audio the text_to_speech_file get the desc and folder
    text = text.strip()
    if not text:
        raise ValueError("Narration text cannot be empty.")

    # Create the output directory.
    output_dir = UPLOAD_DIR / folder
    output_dir.mkdir(parents=True, exist_ok=True)    # Create folder if not exist

    file_path = output_dir / "audio.mp3"

    try:
        response = elevenlabs.text_to_speech.convert(
            voice_id=VOICE_ID,
            output_format="mp3_22050_32",
            text=text,
            model_id="eleven_turbo_v2",
            voice_settings=VoiceSettings(
                stability=0.0,
                similarity_boost=1.0,
                style=0.0,
                use_speaker_boost=True,
                speed=1.0,
            ),
        )

        # Write the generated audio to disk.
        with open(file_path, "wb") as f:
            for chunk in response:
                if chunk:
                    f.write(chunk)

        # Verify that audio was actually generated.
        if not file_path.exists() or file_path.stat().st_size == 0:
            raise RuntimeError("ElevenLabs returned an empty audio file.")

        return str(file_path)

    except Exception:
        # Remove incomplete audio if generation or writing fails.
        if file_path.exists():
            file_path.unlink()

        raise

if __name__ == "__main__":
    # test_path = text_to_speech_file(
    #     "Hey, this is a test of the Reelcraft AI narration system.",
    #     "test_audio"
    # )

    print(f"Audio generated successfully: {test_path}")
