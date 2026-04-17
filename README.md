# Netra-Agent

Netra-Agent is an AI-powered infrastructure monitoring project that analyzes surface images for visible structural cracks and presents the results through a professional dashboard. The system combines a FastAPI backend for image processing with a Streamlit frontend for inspection, telemetry, and risk visualization.

## Features

- Upload crack images through an interactive Streamlit dashboard.
- Detect visible crack-like regions using OpenCV-based image processing.
- Generate a highlighted output image showing detected damage areas.
- Calculate a crack-based risk score and classify alerts as low, medium, or high.
- Return a human-readable explanation to help interpret the result.
- Display scan outputs in a clean monitoring-style interface with KPI cards, risk meter, and alert panels.

## Tech Stack

- Python
- FastAPI
- Streamlit
- OpenCV
- NumPy
- Pillow
- Requests

## Project Structure

```text
Netra-Agent/
|- app.py         # FastAPI backend for crack analysis
|- frontend.py    # Streamlit dashboard UI
|- venv/          # Local virtual environment
```

## How To Run

### 1. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install fastapi uvicorn python-multipart opencv-python numpy streamlit requests pillow
```

### 3. Start the FastAPI backend

```powershell
uvicorn app:app --reload
```

The API will start on:

```text
http://127.0.0.1:8000
```

### 4. Start the Streamlit frontend

Open a new terminal in the same project folder and run:

```powershell
.\venv\Scripts\Activate.ps1
streamlit run frontend.py
```

The dashboard will open at:

```text
http://localhost:8501
```

## API Endpoint

### `POST /predict`

Uploads an image and returns:

- Processed image with crack regions highlighted
- Risk score
- Alert level
- Explanation text
- Crack pixel statistics

## Demo Description

In the demo flow, a user uploads a surface image through the dashboard. The frontend sends the image to the FastAPI backend, where the system converts the image to grayscale, enhances dark crack-like patterns, segments suspicious regions, and highlights them in red. The dashboard then shows the original image, the processed detection mask, the calculated risk score, the alert severity, and a short AI-generated explanation describing the potential condition of the structure.

This makes Netra-Agent suitable as a prototype for smart inspection workflows in civil infrastructure, safety monitoring, and preventive maintenance scenarios.
