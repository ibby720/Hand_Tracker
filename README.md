# Hand Tracker

A real-time hand tracking prototype that detects and maps hand landmarks from a live video feed, built as a foundation for gesture-based control systems.

## How it works

The program uses MediaPipe's hand landmark model to detect 21 key points per hand from each video frame, covering the wrist, palm, and individual finger joints. OpenCV manages the video capture pipeline and renders the detected landmarks and connections directly onto the live feed in real time.

This landmark data is the foundation for gesture recognition, since relative positions and movement between points (for example, fingertip-to-palm distance) can be used to classify specific hand poses or gestures.

## Tech stack

- Python
- OpenCV
- MediaPipe

## Demo

[Add a screenshot or short gif here showing the hand landmarks tracking live]

## Running it

```bash
pip install -r requirements.txt
python hand_tracker.py
```

## What I learned / next steps

This project gave me hands-on experience with real-time sensor-style data processing, taking raw landmark coordinates and turning them into something usable for classification logic. Next step I'm working toward: using this landmark data to recognize and classify specific gestures rather than just tracking position.
