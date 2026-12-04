# import asyncio
# import hashlib
# from pathlib import Path
# from typing import Any
# import yt_dlp

# from app.utils.cleanup import ensure_dir

# _URL_CACHE: dict[str, str] = {}


# def register_url(url: str) -> str:
#     token = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
#     _URL_CACHE[token] = url
#     return token


# def get_url(token: str) -> str | None:
#     return _URL_CACHE.get(token)


# def _list_formats_sync(url: str) -> dict[str, Any]:
#     ydl_opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#     }
#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=False)
#         if "entries" in info and info["entries"]:
#             info = info["entries"][0]

#         formats = info.get("formats") or []
#         available_abr: list[int] = []

#         for f in formats:
#             if f.get("acodec") and f.get("acodec") != "none":
#                 abr = f.get("abr") or f.get("tbr")
#                 if isinstance(abr, (int, float)) and abr > 0:
#                     available_abr.append(int(round(abr)))

#         unique_abr = sorted(set(available_abr), reverse=True)

#         presets: list[tuple[str, str]] = []
#         if any(b >= 190 for b in unique_abr):
#             presets.append(("🎧 MP3 192kbps (High)", "mp3_192"))
#         presets.append(("🎵 MP3 128kbps (Standard)", "mp3_128"))
#         presets.append(("⚡ Best Original Quality", "best_orig"))

#         thumbnails = info.get("thumbnails") or []
#         thumbnail_url = info.get("thumbnail")
#         if not thumbnail_url and thumbnails:
#             valid_thumbs = [
#                 t for t in thumbnails if isinstance(t, dict) and t.get("url")
#             ]
#             if valid_thumbs:
#                 valid_thumbs.sort(
#                     key=lambda t: (t.get("width") or 0) * (t.get("height") or 0),
#                     reverse=True,
#                 )
#                 thumbnail_url = valid_thumbs[0]["url"]

#         return {
#             "title": info.get("title") or "Unknown Track",
#             "uploader": info.get("uploader") or "Unknown Artist",
#             "thumbnail": thumbnail_url,
#             "presets": presets,
#         }


# def _download_quality_sync(
#     url: str, quality_key: str, output_dir: Path
# ) -> dict[str, Any]:
#     target_dir = ensure_dir(output_dir)
#     out_template = str(target_dir / "%(id)s - %(title).60s.%(ext)s")

#     ydl_opts: dict[str, Any] = {
#         "format": "bestaudio/best",
#         "outtmpl": out_template,
#         "noplaylist": True,
#         "writethumbnail": True,
#         "quiet": True,
#         "no_warnings": True,
#     }

#     if quality_key == "mp3_192":
#         ydl_opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": "192",
#             },
#             {"key": "FFmpegMetadata"},
#             {"key": "EmbedThumbnail"},
#         ]
#         target_ext = ".mp3"
#     elif quality_key == "mp3_128":
#         ydl_opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": "128",
#             },
#             {"key": "FFmpegMetadata"},
#             {"key": "EmbedThumbnail"},
#         ]
#         target_ext = ".mp3"
#     else:
#         ydl_opts["postprocessors"] = [{"key": "FFmpegMetadata"}]
#         target_ext = None

#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=True)
#         if "entries" in info and info["entries"]:
#             info = info["entries"][0]

#         base_filename = Path(ydl.prepare_filename(info))
#         final_path = (
#             base_filename.with_suffix(target_ext) if target_ext else base_filename
#         )

#         if not final_path.exists():
#             matches = list(target_dir.glob(f"{base_filename.stem}.*"))
#             audio_matches = [
#                 m
#                 for m in matches
#                 if m.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}
#             ]
#             if audio_matches:
#                 final_path = audio_matches[0]

#         return {
#             "title": info.get("title") or "Unknown Track",
#             "uploader": info.get("uploader") or "Unknown Artist",
#             "duration": info.get("duration"),
#             "file_path": final_path,
#         }


# async def inspect_track_qualities(url: str) -> dict[str, Any]:
#     return await asyncio.to_thread(_list_formats_sync, url)


# async def download_selected_quality(
#     url: str,
#     quality_key: str,
#     output_dir: str = "downloads",
# ) -> dict[str, Any]:
#     return await asyncio.to_thread(
#         _download_quality_sync, url, quality_key, Path(output_dir)
#     )


# import asyncio
# import hashlib
# from pathlib import Path
# from typing import Any
# import yt_dlp

# from app.utils.cleanup import ensure_dir

# _URL_CACHE: dict[str, str] = {}


# def register_url(url: str) -> str:
#     token = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
#     _URL_CACHE[token] = url
#     return token


# def get_url(token: str) -> str | None:
#     return _URL_CACHE.get(token)


# def _list_formats_sync(url: str) -> dict[str, Any]:
#     ydl_opts: dict[str, Any] = {
#         "quiet": True,
#         "no_warnings": True,
#         "noplaylist": True,
#     }
#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=False)
#         if "entries" in info and info["entries"]:
#             info = info["entries"][0]

#         formats = info.get("formats") or []
#         available_abr: list[int] = []

#         for f in formats:
#             if f.get("acodec") and f.get("acodec") != "none":
#                 abr = f.get("abr") or f.get("tbr")
#                 if isinstance(abr, (int, float)) and abr > 0:
#                     available_abr.append(int(round(abr)))

#         unique_abr = sorted(set(available_abr), reverse=True)

#         presets: list[tuple[str, str]] = []
#         if any(b >= 190 for b in unique_abr):
#             presets.append(("🎧 MP3 192kbps (High)", "mp3_192"))
#         presets.append(("🎵 MP3 128kbps (Standard)", "mp3_128"))
#         presets.append(("⚡ Best Original Quality", "best_orig"))

#         thumbnails = info.get("thumbnails") or []
#         thumbnail_url = info.get("thumbnail")
#         if not thumbnail_url and thumbnails:
#             valid_thumbs = [
#                 t for t in thumbnails if isinstance(t, dict) and t.get("url")
#             ]
#             if valid_thumbs:
#                 valid_thumbs.sort(
#                     key=lambda t: (t.get("width") or 0) * (t.get("height") or 0),
#                     reverse=True,
#                 )
#                 thumbnail_url = valid_thumbs[0]["url"]

#         return {
#             "title": info.get("title") or "Unknown Track",
#             "uploader": info.get("uploader") or "Unknown Artist",
#             "thumbnail": thumbnail_url,
#             "presets": presets,
#         }


# def _download_quality_sync(
#     url: str, quality_key: str, output_dir: Path
# ) -> dict[str, Any]:
#     target_dir = ensure_dir(output_dir)
#     out_template = str(target_dir / "%(id)s.%(ext)s")

#     ydl_opts: dict[str, Any] = {
#         "format": "bestaudio/best",
#         "outtmpl": out_template,
#         "noplaylist": True,
#         "writethumbnail": True,
#         "quiet": True,
#         "no_warnings": True,
#     }

#     if quality_key == "mp3_192":
#         ydl_opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": "192",
#             },
#             {"key": "FFmpegMetadata"},
#             {"key": "EmbedThumbnail"},
#         ]
#     elif quality_key == "mp3_128":
#         ydl_opts["postprocessors"] = [
#             {
#                 "key": "FFmpegExtractAudio",
#                 "preferredcodec": "mp3",
#                 "preferredquality": "128",
#             },
#             {"key": "FFmpegMetadata"},
#             {"key": "EmbedThumbnail"},
#         ]
#     else:
#         ydl_opts["postprocessors"] = [{"key": "FFmpegMetadata"}]

#     with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=True)
#         if "entries" in info and info["entries"]:
#             info = info["entries"][0]

#         track_id = str(info.get("id") or "")
#         image_exts = {".jpg", ".jpeg", ".png", ".webp"}
#         final_path: Path | None = None

#         if track_id:
#             candidates = [
#                 p
#                 for p in target_dir.glob(f"{track_id}.*")
#                 if p.is_file() and p.suffix.lower() not in image_exts
#             ]
#             if candidates:
#                 if quality_key in {"mp3_192", "mp3_128"}:
#                     mp3s = [p for p in candidates if p.suffix.lower() == ".mp3"]
#                     final_path = mp3s[0] if mp3s else candidates[0]
#                 else:
#                     final_path = candidates[0]

#         if not final_path:
#             base_filename = Path(ydl.prepare_filename(info))
#             final_path = (
#                 base_filename
#                 if base_filename.exists()
#                 else base_filename.with_suffix(".mp3")
#             )

#         return {
#             "title": info.get("title") or "Unknown Track",
#             "uploader": info.get("uploader") or "Unknown Artist",
#             "duration": info.get("duration"),
#             "file_path": final_path,
#         }


# async def inspect_track_qualities(url: str) -> dict[str, Any]:
#     return await asyncio.to_thread(_list_formats_sync, url)


# async def download_selected_quality(
#     url: str,
#     quality_key: str,
#     output_dir: str = "downloads",
# ) -> dict[str, Any]:
#     return await asyncio.to_thread(
#         _download_quality_sync, url, quality_key, Path(output_dir)
#     )


import asyncio
import hashlib
from pathlib import Path
import subprocess
from typing import Any
import yt_dlp

from app.utils.cleanup import ensure_dir

_URL_CACHE: dict[str, str] = {}


def register_url(url: str) -> str:
    token = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    _URL_CACHE[token] = url
    return token


def get_url(token: str) -> str | None:
    return _URL_CACHE.get(token)


def _list_formats_sync(url: str) -> dict[str, Any]:
    ydl_opts: dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        if "entries" in info and info["entries"]:
            info = info["entries"][0]

        formats = info.get("formats") or []
        available_abr: list[int] = []

        for f in formats:
            if f.get("acodec") and f.get("acodec") != "none":
                abr = f.get("abr") or f.get("tbr")
                if isinstance(abr, (int, float)) and abr > 0:
                    available_abr.append(int(round(abr)))

        unique_abr = sorted(set(available_abr), reverse=True)

        presets: list[tuple[str, str]] = []
        if any(b >= 190 for b in unique_abr):
            presets.append(("🎧 MP3 192kbps (High)", "mp3_192"))
        presets.append(("🎵 MP3 128kbps (Standard)", "mp3_128"))
        presets.append(("⚡ Best Original Quality", "best_orig"))

        thumbnails = info.get("thumbnails") or []
        thumbnail_url = info.get("thumbnail")
        if not thumbnail_url and thumbnails:
            valid_thumbs = [
                t for t in thumbnails if isinstance(t, dict) and t.get("url")
            ]
            if valid_thumbs:
                valid_thumbs.sort(
                    key=lambda t: (t.get("width") or 0) * (t.get("height") or 0),
                    reverse=True,
                )
                thumbnail_url = valid_thumbs[0]["url"]

        return {
            "title": info.get("title") or "Unknown Track",
            "uploader": info.get("uploader") or "Unknown Artist",
            "thumbnail": thumbnail_url,
            "presets": presets,
        }


def _prepare_telegram_thumbnail(target_dir: Path, track_id: str) -> Path | None:
    if not track_id:
        return None

    image_exts = {".jpg", ".jpeg", ".png", ".webp"}
    raw_images = [
        p
        for p in target_dir.glob(f"{track_id}.*")
        if p.is_file()
        and p.suffix.lower() in image_exts
        and not p.stem.endswith("_thumb")
    ]
    if not raw_images:
        return None

    src_img = raw_images[0]
    out_jpg = target_dir / f"{track_id}_thumb.jpg"

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(src_img),
        "-vf",
        "scale=320:320:force_original_aspect_ratio=decrease",
        "-q:v",
        "4",
        str(out_jpg),
    ]
    try:
        subprocess.run(
            cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        if out_jpg.exists() and out_jpg.stat().st_size > 0:
            return out_jpg
    except Exception:
        pass

    return None


def _download_quality_sync(
    url: str, quality_key: str, output_dir: Path
) -> dict[str, Any]:
    target_dir = ensure_dir(output_dir)
    out_template = str(target_dir / "%(id)s.%(ext)s")

    ydl_opts: dict[str, Any] = {
        "format": "bestaudio/best",
        "outtmpl": out_template,
        "noplaylist": True,
        "writethumbnail": True,
        "quiet": True,
        "no_warnings": True,
    }

    if quality_key == "mp3_192":
        ydl_opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            },
            {"key": "FFmpegMetadata"},
            {"key": "EmbedThumbnail"},
        ]
    elif quality_key == "mp3_128":
        ydl_opts["postprocessors"] = [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "128",
            },
            {"key": "FFmpegMetadata"},
            {"key": "EmbedThumbnail"},
        ]
    else:
        ydl_opts["postprocessors"] = [{"key": "FFmpegMetadata"}]

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        if "entries" in info and info["entries"]:
            info = info["entries"][0]

        track_id = str(info.get("id") or "")
        image_exts = {".jpg", ".jpeg", ".png", ".webp"}
        final_path: Path | None = None

        if track_id:
            candidates = [
                p
                for p in target_dir.glob(f"{track_id}.*")
                if p.is_file()
                and p.suffix.lower() not in image_exts
                and not p.stem.endswith("_thumb")
            ]
            if candidates:
                if quality_key in {"mp3_192", "mp3_128"}:
                    mp3s = [p for p in candidates if p.suffix.lower() == ".mp3"]
                    final_path = mp3s[0] if mp3s else candidates[0]
                else:
                    final_path = candidates[0]

        if not final_path:
            base_filename = Path(ydl.prepare_filename(info))
            final_path = (
                base_filename
                if base_filename.exists()
                else base_filename.with_suffix(".mp3")
            )

        thumb_path = _prepare_telegram_thumbnail(target_dir, track_id)

        return {
            "title": info.get("title") or "Unknown Track",
            "uploader": info.get("uploader") or "Unknown Artist",
            "duration": info.get("duration"),
            "file_path": final_path,
            "thumbnail_path": thumb_path,
        }


async def inspect_track_qualities(url: str) -> dict[str, Any]:
    return await asyncio.to_thread(_list_formats_sync, url)


async def download_selected_quality(
    url: str,
    quality_key: str,
    output_dir: str = "downloads",
) -> dict[str, Any]:
    return await asyncio.to_thread(
        _download_quality_sync, url, quality_key, Path(output_dir)
    )
