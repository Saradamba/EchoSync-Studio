# 🎬 EchoSync Studio – AI Lip-Sync Application

**An AI-powered application for synchronizing video lip movements with a supplied audio track using Deep Learning.**

## 📌 Project Overview

EchoSync Studio is an AI-based web application that automatically synchronizes a person's lip movements in a video with a given audio track. It uses the pre-trained **Wav2Lip deep learning model** to generate realistic mouth movements that correspond to the supplied speech.

The application is built using Python and Streamlit, providing a simple and interactive interface where users can upload their own video and audio files or select sample media files.

The entire processing workflow runs locally. Once the synchronization process is completed, users can preview and download the generated video in MP4 format.

## 🎯 Problem Statement

Synchronizing lip movements with audio is a common challenge in video editing, dubbing, and multimedia production. Manual synchronization requires considerable time, editing skills, and effort.

EchoSync Studio addresses this problem by using artificial intelligence to automatically generate lip movements that match an external audio recording, reducing the need for manual video editing.

## ✨ Key Features

- **AI-Powered Lip Synchronization:** Uses the Wav2Lip model to synchronize facial mouth movements with audio.
- **Video Upload:** Allows users to upload their own video files.
- **Audio Upload:** Supports uploading external audio recordings.
- **Sample Media:** Includes sample video and audio files for quick testing.
- **Duration Management:** Provides options to trim audio to video length or repeat the video to match the full audio duration.
- **Audio Normalization:** Converts the final audio into browser-compatible 48 kHz stereo AAC format.
- **Video Preview:** Displays the generated synchronized video directly in the application.
- **Download Output:** Allows users to download the final MP4 video.
- **Local Processing:** Runs AI inference locally using Python and the Wav2Lip model.
- **Output Validation:** Checks that the generated MP4 contains both audio and video streams before reporting success.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Web interface |
| Wav2Lip | AI lip synchronization |
| PyTorch | Deep learning framework |
| OpenCV | Video processing |
| FFmpeg | Audio and video conversion |
| FFprobe | Media stream validation |
| NumPy | Numerical processing |

## ⚙️ How It Works

EchoSync Studio follows a simple processing workflow:

1. **Input Selection:** The user uploads or selects a video and an audio file.
2. **Media Validation:** The application checks the input files and their compatibility.
3. **Preprocessing:** Audio and video are prepared for AI inference.
4. **Face Detection:** The face-detection component identifies the face in the video frames.
5. **Audio Processing:** The audio is converted into features required by the Wav2Lip model.
6. **AI Inference:** Wav2Lip generates mouth movements corresponding to the supplied speech.
7. **Video Generation:** The modified frames are combined to create a synchronized video.
8. **Audio Integration:** The processed audio is embedded into the final video using FFmpeg.
9. **Output Validation:** The application verifies that both audio and video streams are present.
10. **Preview and Download:** Users can preview and download the generated MP4.

## 🔄 Audio and Video Duration Handling

The application provides two options when the supplied audio is longer than the source video:

**1. Trim Audio to Video Length**
- Keeps the original video duration.
- Trims the audio to match the video length.
- Selected by default.

**2. Repeat Video to Audio Length**
- Keeps the complete audio.
- Repeats the source video until it covers the audio duration.

The included sample video is approximately 5 seconds long, while the sample audio is approximately 4 minutes and 30 seconds long. Therefore, trimming the audio is the practical option for the sample demonstration.

## 📂 Project Structure

```text
EchoSync-Studio/
│
├── app.py
├── requirements.txt
├── README.md
│
├── uploads/
│   ├── sample_video.mp4
│   └── sample_audio.wav
│
├── outputs/
│   └── generated_video.mp4
│
├── models/
│   └── Wav2Lip/
│       ├── checkpoints/
│       ├── face_detection/
│       └── inference.py
│
└── .venv/
```

**Main Components:**
- `app.py` – Main Streamlit application.
- `requirements.txt` – Required Python dependencies.
- `uploads/` – Contains sample and input media files.
- `outputs/` – Stores generated synchronized videos.
- `models/` – Contains the Wav2Lip model and face-detection files.
- `.venv/` – Python virtual environment.

## 💻 System Requirements

- Python 3.10 or newer.
- FFmpeg and FFprobe installed and available on PATH.
- Wav2Lip model checkpoint.
- Face-detection checkpoint.
- Minimum 8 GB RAM recommended.
- GPU recommended for faster inference; CPU processing is also supported.

## 🚀 Installation and Setup

**Step 1: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd EchoSync-Studio
```

**Step 2: Create a Virtual Environment**

```bash
python -m venv .venv
```

**Step 3: Activate the Environment**

For macOS/Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

**Step 4: Install Dependencies**

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Step 5: Install FFmpeg**

For macOS:

```bash
brew install ffmpeg
```

For Ubuntu/Linux:

```bash
sudo apt install ffmpeg
```

For Windows, install FFmpeg and add it to the system PATH.

Verify the installation:

```bash
ffmpeg -version
ffprobe -version
```

**Step 6: Configure Model Checkpoints**

Place the required Wav2Lip and face-detection checkpoint files in their respective directories inside `models/Wav2Lip/`.

## ▶️ Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 📽️ How to Use

1. Open the EchoSync Studio web application.
2. Select a sample video or upload your own video.
3. Select a sample audio or upload an audio file.
4. Choose the required audio and video duration option.
5. Start the lip synchronization process.
6. Wait for the Wav2Lip model to complete inference.
7. Preview the generated synchronized video.
8. Download the final MP4 output.

## 📁 Output

Generated videos are saved in the `outputs/` directory.

The final MP4 contains:
- Processed video frames with AI-generated lip movements.
- The selected audio track.
- Normalized 48 kHz stereo AAC audio.

The application validates the generated file to ensure that both audio and video streams are available.

## ⚠️ Limitations

- Inference can take several minutes on a CPU.
- A clearly visible face is recommended for better results.
- Multiple faces or obstructed faces may affect synchronization quality.
- Processing time depends on video length, resolution, and hardware.
- Correct model checkpoints and FFmpeg installation are required.
- The generated lip movements may not always be perfectly accurate.

## 🔮 Future Enhancements

- GPU acceleration for faster processing.
- Support for multiple face selection.
- Real-time lip synchronization.
- Improved user interface and processing progress indicators.
- Support for additional audio and video formats.
- Cloud-based processing and deployment.
- Generation history and output management.

## 🎓 Learning Outcomes

This project provides practical experience in:

- Artificial Intelligence and Deep Learning.
- Pre-trained model integration.
- Computer Vision and face detection.
- Audio and video processing.
- Python application development.
- Streamlit web development.
- FFmpeg media conversion.
- Frontend and backend integration.

## 🏁 Conclusion

EchoSync Studio demonstrates the practical application of artificial intelligence in multimedia processing. By integrating the Wav2Lip deep learning model with a Streamlit web interface, the application simplifies the process of synchronizing facial lip movements with an external audio track.

It provides an easy-to-use solution for uploading media, performing AI-based lip synchronization, previewing generated videos, and downloading the final output.

The project highlights how deep learning, computer vision, and web technologies can work together to develop useful real-world applications.

## 📚 References

- [Wav2Lip – GitHub Repository](https://github.com/Rudrabha/Wav2Lip)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

---

**Project Name:** EchoSync Studio  
**Project Type:** AI / Deep Learning / Computer Vision  
**Programming Language:** Python  
**Frontend:** Streamlit  
**AI Model:** Wav2Lip
