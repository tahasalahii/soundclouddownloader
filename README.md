<div align="center">

# 🎵 SoundCloud Downloader Bot

**An asynchronous, Docker-ready Telegram bot to inspect SoundCloud tracks, pick audio quality, and deliver tagged audio files with cover art.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/Bot_Framework-aiogram_v3-26A5E4?style=flat&logo=telegram&logoColor=white)](https://docs.aiogram.dev/)
[![aiohttp](https://img.shields.io/badge/Server-aiohttp_Webhook-2CA5E0?style=flat&logo=aiohttp&logoColor=white)](https://docs.aiohttp.org/)
[![yt-dlp](https://img.shields.io/badge/Powered_by-yt--dlp-FF0000?style=flat&logo=soundcloud&logoColor=white)](https://github.com/yt-dlp/yt-dlp)
[![FFmpeg](https://img.shields.io/badge/Media-FFmpeg-007808?style=flat&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)


[✨ Features](#-features) • [🏗️ How It Works](#-how-it-works) 

</div>

---

## 📖 Overview

**SoundCloud Downloader Bot** is an asynchronous Telegram bot built with **Python**, **aiogram v3**, **aiohttp**, **yt-dlp**, and **FFmpeg**. Users can send SoundCloud track links, view track metadata and cover art alongside quality buttons, and receive audio files with embedded metadata and thumbnail support.

Deployed on **Render** using a webhook architecture and dynamic port binding, it handles consecutive links smoothly without requiring `/start` before each track and cleans up temporary files automatically after delivery.

---

## ✨ Features

- 🔗 **Zero-Friction Link Handling:** Send consecutive SoundCloud links directly in chat without restarting via `/start`.
- 🖼️ **Cover Art & Quality Menu:** Fetches track title, artist, cover art, and available quality presets (`MP3 192kbps`, `MP3 128kbps`, and `Best Original Quality`) with inline buttons.
- 🎧 **Tagged Audio & Thumbnail Delivery:** Embeds audio metadata via `FFmpeg`, prepares a standard JPEG thumbnail, and attaches it to the sent Telegram audio message.
- 🌐 **Webhook Architecture:** Uses `aiohttp` with `aiogram` webhook handlers for responsive event processing on web hosting platforms.
- 🧹 **Automatic Temp Cleanup:** Deletes temporary audio and thumbnail files after sending to keep disk usage clean.
- 🐳 **Docker & Render Ready:** Containerized with `FFmpeg` and configured to bind dynamically to `PORT` / `WEBAPP_PORT`.

---

## 🏗️ How It Works

User Sends SoundCloud Link
  │
  ▼
URL Match & Metadata + Cover Fetch (yt-dlp)
  │
  ▼
Quality Selection Menu (with Cover Preview)
  │
  ▼
Download & Audio/Metadata Processing (yt-dlp + FFmpeg)
  │
  ▼
Prepare JPEG Thumbnail & Send Audio via Telegram ──▶ Auto Cleanup Temp Files

---

## ⚠️ Notes & Limitations

- **DRM-Protected Tracks:** Certain SoundCloud tracks protected by DRM cannot be downloaded directly by `yt-dlp`.
- **Free Tier Resources:** On free hosting tiers, cold starts after inactivity or heavy concurrent downloads may cause slower responses or timeouts.
