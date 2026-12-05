# EchoSync Studio – AI-Powered Lip-Sync Application

## 1. Project Title

**EchoSync Studio – AI-Powered Lip-Sync Application**

## 2. Project Description

EchoSync Studio is an AI-powered web application that synchronizes the lip movements of a person in a video with a given audio track. It uses the pre-trained **Wav2Lip deep learning model** to generate realistic lip-synchronized videos.

The application provides a simple and user-friendly interface built using Streamlit. Users can upload their own video and audio files or select sample files to test the application. After processing, they can preview and download the generated video.

The main goal of this project is to make AI-based lip synchronization easier and more accessible through a web interface.

## 3. Problem Statement

Creating videos in which a person's lip movements accurately match an audio track can be difficult and time-consuming when performed manually.

Traditional video editing requires technical skills, detailed editing, and significant effort to synchronize speech with facial movements.

This project addresses the problem by using artificial intelligence and deep learning to automate the lip-sync process. It reduces manual editing effort and provides a simple way to generate synchronized videos.

## 4. Objectives

The main objectives of EchoSync Studio are:

- To develop an AI-based lip synchronization application.
- To integrate the pre-trained Wav2Lip model.
- To provide an easy-to-use interface for uploading audio and video files.
- To automatically synchronize facial lip movements with the supplied audio.
- To handle differences between audio and video durations.
- To generate an MP4 output that contains both audio and video.
- To allow users to preview and download the final video.

## 5. Project Features

- **AI-Based Lip Synchronization:** Automatically adjusts lip movements according to the supplied audio.
- **Video Upload:** Allows users to upload their own video files.
- **Audio Upload:** Allows users to provide an audio track for synchronization.
- **Sample Media:** Provides sample video and audio files for testing.
- **Audio Trimming:** Trims audio to match the video duration when selected.
- **Video Repetition:** Repeats the video when the audio is longer, helping retain the full audio.
- **Automatic Processing:** Uses the Wav2Lip model to generate synchronized video.
- **Video Preview:** Allows users to view the generated result.
- **Download Option:** Allows users to download the final MP4 video.
- **Output Validation:** Checks that the generated video contains both audio and video streams.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Wav2Lip | AI-based lip synchronization |
| PyTorch | Deep learning framework |
| OpenCV | Video and image processing |
| FFmpeg | Audio and video processing |
| FFprobe | Checking media information |
| NumPy | Numerical operations |
| SciPy | Audio processing support |

## 7. Frontend Architecture and Technologies

The frontend of EchoSync Studio is developed using **Streamlit**, a Python framework for building interactive web applications.

It provides a simple interface through which users can interact with the lip-sync system.

### Frontend Components

- Application title and project introduction.
- Video file upload option.
- Audio file upload option.
- Sample media selection.
- Audio and video duration handling options.
- Processing controls.
- Generated video preview.
- Final video download option.

### Frontend Workflow

1. The user opens the Streamlit application.
2. The user uploads a video and an audio file or selects sample media.
3. The user chooses the required duration-handling option.
4. The application starts the processing workflow.
5. The generated video is displayed for preview and download.

## 8. Backend Architecture and Technologies

The backend is developed using Python. It manages media preparation, AI model execution, and final video generation.

### Backend Components

- **Media Input Handling:** Receives uploaded audio and video files.
- **Media Preprocessing:** Prepares the input files for model inference.
- **AI Model Execution:** Runs the Wav2Lip model.
- **Audio Processing:** Handles audio trimming or video repetition according to the selected option.
- **Video Generation:** Produces the synchronized video.
- **Output Validation:** Uses FFprobe to verify the generated media streams.
- **File Management:** Stores generated videos in the outputs folder.

### Backend Workflow

1. Receive the uploaded media files.
2. Prepare the video and audio inputs.
3. Apply the selected duration-handling method.
4. Execute Wav2Lip inference.
5. Process and combine the resulting video with the selected audio.
6. Validate the generated MP4 file.
7. Make the final video available to the frontend.

## 9. Supabase Database Integration

**Current Implementation: Not integrated.**

The current version of EchoSync Studio does not use Supabase or any cloud database.

The application processes uploaded files locally and stores generated videos in the project's output directory.

Supabase may be integrated in future versions to support:

- User profile storage.
- User authentication.
- Processing history.
- Generated video details.
- Cloud-based file management.

## 10. Database Schema / Tables

**Current Implementation: No database tables are used.**

The application currently uses local folders to manage input and output media files.

A possible future database design could include:

| Table | Purpose |
|---|---|
| users | Stores user account information |
| projects | Stores project details |
| processing_history | Stores information about previous lip-sync tasks |
| generated_videos | Stores generated video details and file references |

These tables are proposed for future development and are not part of the current implementation.

## 11. Authentication and Authorization

**Current Implementation: Not implemented.**

The current application does not include user registration, login, or role-based access control.

Users can access the application directly through the Streamlit interface.

Authentication and authorization can be added in future versions using Supabase Auth or another authentication service.

## 12. API Endpoints and Documentation

**Current Implementation: No separate REST API endpoints.**

The current application uses Streamlit to handle user interaction and execute the Python backend workflow.

The frontend directly invokes the application's Python processing functions. It does not currently expose separate REST API endpoints.

A future version could introduce API endpoints for:

- Uploading audio and video files.
- Starting lip-sync processing.
- Checking processing status.
- Retrieving generated video details.
- Downloading generated videos.

## 13. AI Integration Details

EchoSync Studio integrates the **Wav2Lip deep learning model** to synchronize lip movements with an audio track.

### AI Model Used

**Wav2Lip – Accurate Lip-Syncing**

Wav2Lip is a deep learning model designed to generate lip movements that correspond to supplied speech audio.

### How AI Integration Works

1. The user supplies a video and an audio track.
2. The application prepares the media files.
3. The video frames and audio are passed through the Wav2Lip inference pipeline.
4. The model analyzes the audio and facial information.
5. It generates video frames with synchronized lip movements.
6. The processed output is combined with the selected audio.
7. The final synchronized MP4 video is generated.

### AI Technologies

- Wav2Lip deep learning model.
- PyTorch for model execution.
- OpenCV for video processing.
- FFmpeg for audio and video conversion.

### Important Notes

- The project uses a pre-trained Wav2Lip model.
- A clearly visible face generally produces better results.
- Processing may take several minutes depending on the system and video duration.
- The current application performs inference locally.

## 14. Project Folder Structure

The main project folders are organized as follows:

```text
EchoSync-Studio/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   └── Wav2Lip/
│       ├── checkpoints/
│       └── face_detection/
│           └── detection/
│               └── sfd/
│
├── uploads/
│   ├── sample_video.mp4
│   └── sample_audio.wav
│
├── outputs/
│
└── .venv/
```

**Folder Description:**

- `app.py` – Main Streamlit application.
- `requirements.txt` – Python dependencies.
- `models/Wav2Lip/` – Wav2Lip model files and required checkpoints.
- `uploads/` – Sample and uploaded media files.
- `outputs/` – Generated lip-synchronized videos.
- `.venv/` – Python virtual environment.

*Note: This is a representative structure. Update the filenames and folders to match your actual repository.*

## 15. Installation and Setup Instructions

### Prerequisites

Before running the project, install:

- Python 3.10 or later.
- FFmpeg and FFprobe.
- Git.
- Visual Studio Code (recommended).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd EchoSync-Studio
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 7: Download Required Model Checkpoints

Place the required pre-trained Wav2Lip checkpoint and face-detection model files in their respective directories:

- `models/Wav2Lip/checkpoints/`
- `models/Wav2Lip/face_detection/detection/sfd/`

Make sure the required model files are present before running inference.

### Step 8: Install FFmpeg

Install FFmpeg using the appropriate method for your operating system and verify:

```bash
ffmpeg -version
```

```bash
ffprobe -version
```

### Step 9: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser. If it does not open automatically, use:

```text
http://localhost:8501
```

## 16. Environment Variables Configuration

**Current Implementation: No environment variables are required for the basic local application.**

The current project does not require Supabase credentials, API keys, or database connection strings.

If cloud storage, authentication, or external APIs are added in the future, sensitive configuration values should be stored in environment variables or Streamlit secrets.

Example future configuration:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_key
```

Do not upload real secret keys or passwords to a public GitHub repository.

## 17. Application Screenshots

Add screenshots of your actual application in this section.

Suggested screenshots:

1. **Home Page:** Displays the EchoSync Studio interface.
2. **Media Upload Page:** Shows video and audio upload options.
3. **Processing Page:** Shows the application during AI processing.
4. **Generated Video Preview:** Displays the final synchronized video.
5. **Download Section:** Shows the option to download the generated MP4.

Example Markdown:

```markdown
### Home Page
![Home Page](screenshots/home.png)

### Media Upload
![Media Upload](screenshots/upload.png)

### Generated Video
![Generated Video](screenshots/output.png)
```

Create a `screenshots/` folder in your project and add your actual screenshots before submitting the README.

## 18. Deployment Details

The current application is designed to run locally using Streamlit.

### Local Deployment

Run the following command:

```bash
streamlit run app.py
```

The application can then be accessed through the local browser address:

```text
http://localhost:8501
```

### Public Deployment

The project can be prepared for public deployment using a suitable hosting platform that supports Python and the required model dependencies.

Deployment should account for:

- Python and package versions.
- FFmpeg installation.
- Wav2Lip model checkpoints.
- Storage requirements.
- Processing time and available CPU/GPU resources.

**Note:** A localhost address is accessible only on the local machine or its accessible network. It is not a public website link.

## 19. Future Enhancements

The following improvements can be added in future versions:

- User registration and login.
- Supabase database integration.
- Cloud storage for generated videos.
- Processing history for registered users.
- Support for more audio and video formats.
- Faster inference using GPU acceleration.
- Improved processing progress indicators.
- Batch video processing.
- Multiple face detection and selection.
- Public cloud deployment.
- REST API integration for external applications.

## 20. References and Documentation

The following resources were used or are relevant to the development of this project:

1. **Wav2Lip GitHub Repository:**  
   https://github.com/Rudrabha/Wav2Lip

2. **Streamlit Documentation:**  
   https://docs.streamlit.io/

3. **PyTorch Documentation:**  
   https://pytorch.org/docs/

4. **OpenCV Documentation:**  
   https://docs.opencv.org/

5. **FFmpeg Documentation:**  
   https://ffmpeg.org/documentation.html

6. **Python Documentation:**  
   https://docs.python.org/3/

## Conclusion

EchoSync Studio demonstrates how artificial intelligence and deep learning can be used to automate lip synchronization in videos.

By integrating the Wav2Lip model with a Streamlit-based interface, the project provides a simple way to upload media, process it, preview the result, and download a synchronized video.

This project helped develop practical knowledge of Python programming, deep learning, computer vision, audio-video processing, and AI application development.
