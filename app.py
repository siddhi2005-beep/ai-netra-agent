import base64

from fastapi import FastAPI, File, HTTPException, UploadFile
import cv2
import numpy as np

app = FastAPI()


def build_explanation(risk_score: float, alert_level: str) -> str:
    if alert_level == "high":
        return (
            f"Risk score is {risk_score:.1f}, which suggests strong visible cracking. "
            "Cracks like this can spread, weaken the surface, and increase the chance of structural damage if ignored."
        )
    if alert_level == "medium":
        return (
            f"Risk score is {risk_score:.1f}, which suggests moderate cracking. "
            "Even medium cracks can grow over time, let water or stress travel deeper, and lead to bigger repairs later."
        )
    return (
        f"Risk score is {risk_score:.1f}, which suggests limited visible cracking right now. "
        "Small cracks may still become dangerous if they expand, so regular monitoring is important."
    )


def analyze_cracks(image_bytes: bytes) -> dict:
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Uploaded file is not a valid image.")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    blackhat = cv2.morphologyEx(
        blurred,
        cv2.MORPH_BLACKHAT,
        cv2.getStructuringElement(cv2.MORPH_RECT, (9, 9)),
    )
    _, crack_mask = cv2.threshold(
        blackhat,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU,
    )
    crack_mask = cv2.morphologyEx(
        crack_mask,
        cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)),
        iterations=1,
    )

    highlighted = img.copy()
    highlighted[crack_mask > 0] = (0, 0, 255)
    crack_pixels = int(np.count_nonzero(crack_mask))
    total_pixels = int(crack_mask.size)
    crack_ratio = crack_pixels / total_pixels if total_pixels else 0.0
    risk_score = min(round(crack_ratio * 1000, 1), 100.0)

    if risk_score >= 60:
        alert_level = "high"
    elif risk_score >= 30:
        alert_level = "medium"
    else:
        alert_level = "low"

    explanation = build_explanation(risk_score, alert_level)

    success, encoded = cv2.imencode(".png", highlighted)
    if not success:
        raise ValueError("Failed to encode processed image.")

    return {
        "processed_image": base64.b64encode(encoded.tobytes()).decode("utf-8"),
        "risk_score": risk_score,
        "alert_level": alert_level,
        "explanation": explanation,
        "crack_pixels": crack_pixels,
        "total_pixels": total_pixels,
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image file.")

    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        analysis = analyze_cracks(content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Image processing failed.") from exc

    return analysis
