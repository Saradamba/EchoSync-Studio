import json
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import streamlit as st


ROOT_DIR = Path(__file__).resolve().parent
UPLOADS_DIR = ROOT_DIR / "uploads"
OUTPUTS_DIR = ROOT_DIR / "outputs"
MODEL_DIR = ROOT_DIR / "models" / "Wav2Lip"
CHECKPOINT_PATH = MODEL_DIR / "checkpoints" / "wav2lip.pth"
INFERENCE_SCRIPT = MODEL_DIR / "inference.py"
VIDEO_TYPES = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
AUDIO_TYPES = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg"}

UPLOADS_DIR.mkdir(exist_ok=True)
OUTPUTS_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="EchoSync Studio | AI LipSync",
    page_icon="🎬",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #080d1b, #11182b, #090d19);
        color: white;
    }
    h1, h2, h3 { color: #ffffff; }
    .hero {
        background: linear-gradient(120deg, #172554, #312e81, #581c87);
        padding: 32px;
        border-radius: 20px;
        text-align: center;
        border: 1px solid #6366f1;
        margin-bottom: 24px;
    }
    .hero h1 { font-size: 40px; margin-bottom: 4px; }
    .hero p { color: #dbeafe; font-size: 17px; margin: 4px 0; }
    .stButton button[kind="primary"] {
        background: linear-gradient(90deg, #6366f1, #9333ea);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: bold;
        min-height: 48px;
    }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("🎬 EchoSync")
    st.caption("AI VIDEO LIP-SYNC STUDIO")
    st.markdown("---")
    st.write("Upload or select media, choose how to handle duration differences, and generate a synchronized video.")
    st.markdown("---")
    st.caption("Capstone project · Powered by Wav2Lip")

st.markdown(
    """
    <div class="hero">
        <h1>✨ EchoSync Studio</h1>
        <p>Transform audio into synchronized lip movements</p>
        <p>Choose your media, then generate and download the result</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("🚀 Your AI Studio")
st.write(
    "Use the supplied sample files or upload your own video and audio. "
    "The Wav2Lip model runs locally through this app's Python backend."
)

video_samples = sorted(
    path for path in UPLOADS_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in VIDEO_TYPES
)
audio_samples = sorted(
    path for path in UPLOADS_DIR.iterdir()
    if path.is_file() and path.suffix.lower() in AUDIO_TYPES
)

stats = st.columns(3)
stats[0].metric("AI Engine", "Ready" if CHECKPOINT_PATH.is_file() else "Checkpoint missing")
stats[1].metric("Media Upload", "Ready")
stats[2].metric("FFmpeg", "Ready" if shutil.which("ffmpeg") else "Not installed")

st.markdown("---")
st.subheader("📂 Select Your Media")

video_col, audio_col = st.columns(2)
with video_col:
    st.markdown("### 🎥 Video")
    uploaded_video = st.file_uploader(
        "Upload a video",
        type=[suffix[1:] for suffix in sorted(VIDEO_TYPES)],
        key="video_upload",
    )
    selected_video_sample = None
    if video_samples:
        selected_video_sample = st.selectbox(
            "Or choose a video already in uploads/",
            video_samples,
            format_func=lambda path: path.name,
            key="video_sample",
        )
    video_source = uploaded_video if uploaded_video is not None else selected_video_sample
    if video_source is not None:
        st.video(video_source)
        if uploaded_video is None:
            st.caption(f"Using supplied file: {selected_video_sample.name}")

with audio_col:
    st.markdown("### 🎵 Audio")
    uploaded_audio = st.file_uploader(
        "Upload an audio track",
        type=[suffix[1:] for suffix in sorted(AUDIO_TYPES)],
        key="audio_upload",
    )
    selected_audio_sample = None
    if audio_samples:
        selected_audio_sample = st.selectbox(
            "Or choose audio already in uploads/",
            audio_samples,
            format_func=lambda path: path.name,
            key="audio_sample",
        )
    audio_source = uploaded_audio if uploaded_audio is not None else selected_audio_sample
    if audio_source is not None:
        st.audio(audio_source)
        if uploaded_audio is None:
            st.caption(f"Using supplied file: {selected_audio_sample.name}")

st.markdown("---")
st.subheader("🧠 Synchronization Controls")
duration_mode = st.radio(
    "If the audio is longer than the video",
    (
        "Trim audio to video length",
        "Repeat video to audio length",
    ),
    help=(
        "Trimming is selected by default so a short source video does not repeat for "
        "the full length of a long audio track."
    ),
    horizontal=True,
    key="duration_mode",
)
if (
    uploaded_video is None
    and uploaded_audio is None
    and selected_video_sample is not None
    and selected_audio_sample is not None
    and selected_video_sample.name == "WhatsApp Video 2026-11-27 at 01.15.00.mp4"
    and selected_audio_sample.name == "Audio_Twitter_Tweets.mp3"
):
    st.caption(
        "Your supplied video is about 5 seconds and audio about 4 minutes 30 seconds. "
        "Trim mode uses the first 5 seconds of the audio."
    )
else:
    st.caption(
        "Trim mode cuts the audio to the video duration. Repeat mode keeps the full "
        "audio and loops the source video when needed."
    )

can_generate = (
    video_source is not None
    and audio_source is not None
    and CHECKPOINT_PATH.is_file()
    and INFERENCE_SCRIPT.is_file()
)
generate_clicked = st.button(
    "✨ Generate Lip-Synced Video",
    type="primary",
    disabled=not can_generate,
    use_container_width=True,
)

if not CHECKPOINT_PATH.is_file():
    st.error(f"Wav2Lip checkpoint not found: {CHECKPOINT_PATH}")
if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
    st.error("FFmpeg and ffprobe are required. Install FFmpeg and restart the app.")
if video_source is None or audio_source is None:
    st.info("Select a video and an audio track to enable generation.")

if generate_clicked:
    st.session_state["generated_output"] = ""
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        st.error("Cannot start generation because FFmpeg or ffprobe is not installed.")
    else:
        result_path = OUTPUTS_DIR / f"synced_{uuid.uuid4().hex[:10]}.mp4"
        try:
            with tempfile.TemporaryDirectory(
                prefix="echosync_",
                dir=OUTPUTS_DIR,
            ) as job_dir_name:
                job_dir = Path(job_dir_name)

                if uploaded_video is not None:
                    video_path = job_dir / f"input_video{Path(uploaded_video.name).suffix.lower()}"
                    video_path.write_bytes(uploaded_video.getvalue())
                else:
                    video_path = selected_video_sample

                if uploaded_audio is not None:
                    audio_path = job_dir / f"input_audio{Path(uploaded_audio.name).suffix.lower()}"
                    audio_path.write_bytes(uploaded_audio.getvalue())
                else:
                    audio_path = selected_audio_sample

                inference_audio_path = audio_path
                if duration_mode == "Trim audio to video length":
                    probe = subprocess.run(
                        [
                            "ffprobe",
                            "-v",
                            "error",
                            "-show_entries",
                            "format=duration",
                            "-of",
                            "json",
                            str(video_path),
                        ],
                        check=True,
                        capture_output=True,
                        text=True,
                        timeout=30,
                    )
                    duration = float(json.loads(probe.stdout)["format"]["duration"])
                    if duration <= 0:
                        raise ValueError("The selected video has no valid duration.")
                    inference_audio_path = job_dir / "audio_trimmed.wav"
                    subprocess.run(
                        [
                            "ffmpeg",
                            "-y",
                            "-i",
                            str(audio_path),
                            "-t",
                            f"{duration:.3f}",
                            "-vn",
                            "-ac",
                            "1",
                            "-ar",
                            "16000",
                            "-c:a",
                            "pcm_s16le",
                            str(inference_audio_path),
                        ],
                        check=True,
                        capture_output=True,
                        text=True,
                        timeout=120,
                    )

                command = [
                    sys.executable,
                    str(INFERENCE_SCRIPT),
                    "--checkpoint_path",
                    str(CHECKPOINT_PATH),
                    "--face",
                    str(video_path),
                    "--audio",
                    str(inference_audio_path),
                    "--outfile",
                    str(result_path),
                    "--face_det_batch_size",
                    "4",
                    "--wav2lip_batch_size",
                    "32",
                ]
                with st.spinner("Running Wav2Lip inference. This may take a few minutes on CPU..."):
                    inference = subprocess.run(
                        command,
                        cwd=MODEL_DIR,
                        check=True,
                        capture_output=True,
                        text=True,
                        timeout=1800,
                    )
                output_probe = subprocess.run(
                    [
                        "ffprobe",
                        "-v",
                        "error",
                        "-show_entries",
                        "stream=codec_type,codec_name,sample_rate,channels",
                        "-of",
                        "json",
                        str(result_path),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                output_streams = json.loads(output_probe.stdout).get("streams", [])
                if not any(stream.get("codec_type") == "video" for stream in output_streams):
                    raise ValueError("The generated file does not contain a video stream.")
                if not any(stream.get("codec_type") == "audio" for stream in output_streams):
                    raise ValueError("The generated file does not contain an audio stream.")
            st.session_state["generated_output"] = str(result_path)
            st.success("Lip-synced video generated successfully.")
            if inference.stdout.strip():
                with st.expander("Inference details"):
                    st.code(inference.stdout[-6000:])
        except subprocess.CalledProcessError as error:
            result_path.unlink(missing_ok=True)
            detail = (error.stderr or error.stdout or str(error)).strip()
            st.error(f"Media processing failed:\n\n{detail[-4000:]}")
        except subprocess.TimeoutExpired:
            result_path.unlink(missing_ok=True)
            st.error("A media-processing step timed out. Try shorter media or retry.")
        except (OSError, ValueError, KeyError) as error:
            result_path.unlink(missing_ok=True)
            st.error(f"Could not prepare the selected media: {error}")

st.markdown("---")
st.subheader("🎬 Final Output")
generated_output = st.session_state.get("generated_output")
if generated_output is None:
    saved_outputs = sorted(
        OUTPUTS_DIR.glob("synced_*.mp4"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    generated_output = str(saved_outputs[0]) if saved_outputs else None
if generated_output and Path(generated_output).is_file():
    st.video(generated_output)
    with open(generated_output, "rb") as output_file:
        st.download_button(
            "⬇️ Download synchronized video",
            data=output_file,
            file_name=Path(generated_output).name,
            mime="video/mp4",
            use_container_width=True,
        )
else:
    st.info("Your synchronized video will appear here after generation.")

st.markdown("---")
st.markdown(
    "<center>Made with ❤️ | EchoSync Studio | AI Capstone Project</center>",
    unsafe_allow_html=True,
)
