# Blink

A web app that lets you capture photos and documents from your phone camera and save them directly to your dev folder. Open it on your phone, snap a picture, name it with your voice, and the file lands exactly where you need it. Runs on port 5026.

## How it works

- Flask backend serves a mobile-friendly page
- Tap Capture to open camera or pick a file
- Pick a destination folder from the dropdown (defaults to dev root)
- Name the file by typing or tapping the mic button (Web Speech API)
- Tap Save — file goes straight to the folder
- Auto-avoids overwriting by appending `_1`, `_2`, etc.

## Story

2026-06-05 — Project created. Built Flask app with camera capture, voice naming, folder picker, dark mobile UI.
