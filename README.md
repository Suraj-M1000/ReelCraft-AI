# ReelCraft AI 🎬

**Turn your images and written stories into engaging vertical video reels with AI-generated voice narration.**

ReelCraft AI is a Flask-based web application that allows users to upload multiple images, provide narration text, and automatically generate a vertical slideshow video with AI-generated speech.

The application uses **ElevenLabs** for text-to-speech generation and **FFmpeg** for video creation and audio-video merging.

---

## ✨ Features

- **Multiple Image Uploads:** Upload multiple images to create a slideshow.
- **AI Voice Narration:** Convert written narration into speech using the ElevenLabs API.
- **Automatic Reel Generation:** Combine images and generated narration into a vertical MP4 video.
- **Background Processing:** Process reel-generation jobs separately from Flask request handling.
- **Reel Gallery:** View and play previously generated reels.
- **Responsive Interface:** Dark, modern creator-focused interface.
- **About & Contact Pages:** Additional project information and creator contact navigation.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application and routing |
| HTML5 | Page structure |
| CSS3 | Responsive frontend styling |
| JavaScript | Dynamic image inputs and client-side validation |
| Jinja2 | HTML templating |
| ElevenLabs API | Text-to-speech generation |
| FFmpeg | Slideshow video generation and audio integration |

## ⚙️ How It Works

The application follows a simple image-to-reel workflow:

1. **Upload Images:** The user selects multiple images through the Create Reel page.
2. **Enter Narration:** The user provides the complete narration text.
3. **Save Upload:** Flask creates a unique upload directory and saves the submitted files.
4. **Background Processing:** Once the upload is complete, a readiness marker signals the background worker.
5. **Generate Audio:** ElevenLabs converts the narration text into an MP3 audio file.
6. **Generate Video:** FFmpeg combines the uploaded images into a vertical slideshow and merges the generated narration.
7. **Save Reel:** The final MP4 is stored in `static/reels/`.
8. **View Gallery:** The generated reel becomes available in the Gallery.

**Important:** Each reel uses one continuous narration audio track over the image slideshow. The application does not perform sentence-to-image matching or generate separate audio clips for individual images.

## 📁 Project Structure

```text
Reelcraft_AI/
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── home.css
│   │   ├── create.css
│   │   ├── gallery.css
│   │   └── info.css
│   │
│   ├── js/
│   │   └── create.js
│   │
│   ├── images/
│   └── reels/
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── create.html
│   ├── gallery.html
│   ├── about.html
│   └── contact.html
│
├── user_uploads/
│
├── config.py
├── main.py
├── Text_to_audio.py
├── generate_process.py
├── run.py
│
├── requirements.txt
├── .env.example
├── .gitignore
│
├── done.txt
├── failed.txt
├── ffmpeg_command.txt
├── sample_input_ffmpeg.txt
│
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Suraj-M1000/ReelCraft-AI.git
cd Reelcraft_AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Install FFmpeg

Install FFmpeg separately and make sure it is accessible through your system PATH.

Verify the installation:

```bash
ffmpeg -version
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

```dotenv
ELEVENLABS_API_KEY=your_elevenlabs_api_key
FLASK_SECRET_KEY=your_flask_secret_key
```

- Obtain an API key from [ElevenLabs](https://elevenlabs.io/).
- Replace the Flask secret with a private random value.
- Never commit your actual `.env` file or API credentials.

### 6. Run the Application

Start the application using the launcher:

```bash
python run.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

The launcher starts both the Flask application and the background reel-generation worker. You only need one terminal.

Press `Ctrl + C` to stop the application and worker.

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `ELEVENLABS_API_KEY` | API key used for text-to-speech generation |
| `FLASK_SECRET_KEY` | Secret key used by Flask |

The ElevenLabs voice configuration is maintained in the TTS module rather than configured through the `.env` file.

## 🖥️ Application Pages

| Page | Description |
|---|---|
| Home | Project introduction and featured examples |
| Create Reel | Image upload and narration submission |
| Gallery | Generated video collection and playback |
| About | Project overview, workflow and technologies |
| Contact | Creator contact information |

## 🧪 Verification

The application has been tested through an end-to-end workflow:

- Homepage navigation and page loading.
- Multiple valid image uploads.
- Narration submission.
- Background worker processing.
- ElevenLabs audio generation.
- FFmpeg video generation.
- Generated MP4 availability in the gallery.
- Video playback with audible narration.
- About and Contact page navigation.
- Availability of previously generated reels.

## ⚠️ Notes and Limitations

- An active ElevenLabs API key is required for narration generation.
- FFmpeg must be installed separately on the system.
- Video generation happens through a background worker.
- The current worker uses file-based job tracking through `done.txt` and `failed.txt`.
- This project is intended as a learning and portfolio application, not a production-scale video-processing service.

## 👨‍💻 Author

**Suraj Main**

- GitHub: https://github.com/Suraj-M1000

---

*ReelCraft AI — From images and stories to narrated reels.*
