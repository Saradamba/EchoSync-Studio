# EchoSync Studio — AI Lip-Sync Capstone

EchoSync is a local web app for synchronizing a video face to a supplied audio
track with the bundled Wav2Lip model. The Streamlit page is the frontend; its
Python process prepares media, runs Wav2Lip inference, and serves the generated
video as the backend.

## Requirements

- Python 3.10 or newer
- FFmpeg, including `ffprobe`, available on `PATH`
- The Wav2Lip and face-detection checkpoints in `models/Wav2Lip/checkpoints/`
  and `models/Wav2Lip/face_detection/detection/sfd/`

Install the Python dependencies in a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate` instead.
Install FFmpeg separately using your operating system's package manager.

## Run

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit. The sample video and audio in `uploads/`
are selectable by default. You can also upload your own supported video and
audio files. Generated videos are saved in `outputs/` and can be previewed and
downloaded from the page.

The output embeds the selected audio as normalized, browser-compatible 48 kHz
stereo AAC. The app checks that the generated MP4 contains both video and audio
streams before reporting success.

When audio is longer than the video, **Trim audio to video length** is selected
by default. Choose **Repeat video to audio length** to keep the full audio and
loop the source video. The included sample video is about 5 seconds long and the
sample audio is 4 minutes 30 seconds long, so trimming is the practical demo
setting.

Inference runs locally and can take several minutes on CPU. Keep a single,
clearly visible face in the video for best results.