# 🎵 Video Background Music API

A REST API built with **Python** and **FastAPI** that allows users to upload an **MP4 video** and a **custom MP3 background music** file, then automatically merges them into a new video.

Instead of using online websites that add watermarks or require subscriptions, this project provides a simple and customizable backend solution for video audio processing.

---

## 🚀 Features

- 🎥 Upload MP4 videos
- 🎵 Upload custom MP3 background music
- 🔊 Merge background music with video
- ⚡ FastAPI REST API
- 📁 Automatic file upload handling
- 📥 Download processed video
- 📖 Interactive Swagger documentation

---

# 🛠️ Tech Stack

- Python 3.11+
- FastAPI
- MoviePy
- FFmpeg
- Uvicorn
- Python Multipart

---

# 📂 Project Structure

```
video-background-music-api/
│
├── app/
│
│   ├── api/
│   │      └── video.py
│   │
│   ├── services/
│   │      └── video_service.py
│   │
│   ├── utils/
│   │      └── file_utils.py
│   │
│   ├── static/
│   │      ├── uploads/
│   │      ├── music/
│   │      └── output/
│   │
│   ├── config.py
│   └── main.py
│
├── run.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/video-background-music-api.git

cd video-background-music-api
```

---

## Create Virtual Environment

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Server

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

---

# API Documentation

Swagger

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoint

## Add Background Music

```
POST /add-background-music
```

### Request

**Form Data**

| Field | Type | Required |
|------|------|----------|
| video | MP4 | ✅ |
| music | MP3 | ✅ |

---

## Response

Returns the processed MP4 video with the selected background music.

---

# Workflow

```
Upload MP4 Video
        │
        ▼
Upload MP3 Music
        │
        ▼
FastAPI
        │
        ▼
MoviePy
        │
        ▼
Merge Audio & Video
        │
        ▼
Generate Output MP4
        │
        ▼
Return Processed Video
```

---

# Example Use Cases

- Social Media Videos
- YouTube Shorts
- Instagram Reels
- Product Videos
- Marketing Videos
- Event Highlights
- Personal Projects

---

# Future Improvements

- Preserve original video audio while mixing background music
- Adjustable audio volume controls
- Fade-in and fade-out effects
- Automatic music looping
- Multiple background tracks
- Background task processing
- Progress tracking
- Docker support
- Cloud deployment
- PostgreSQL job history
- JWT Authentication

---

# Learning Outcomes

This project helped me gain hands-on experience with:

- FastAPI
- REST API Development
- File Upload Handling
- MoviePy
- FFmpeg
- Video Processing
- Audio Processing
- Python Backend Development

---

# Demo

Upload an MP4 video and a custom MP3 background music file through the API, and it returns a processed video with the new background music—without relying on third-party websites or adding watermarks.

---

# Author

## Bipin Yadav

**Python Backend Developer | FastAPI | AI Enthusiast**

If you found this project useful, feel free to ⭐ star the repository and connect with me on LinkedIn.