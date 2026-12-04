# import asyncio
# import logging
# import os
# import re
# from aiogram import F, Router
# from aiogram.filters.callback_data import CallbackData
# from aiogram.types import (
#     CallbackQuery,
#     FSInputFile,
#     InlineKeyboardButton,
#     InlineKeyboardMarkup,
#     Message,
# )

# from app.config import load_config
# from app.services.downloader import (
#     download_selected_quality,
#     get_url,
#     inspect_track_qualities,
#     register_url,
# )
# from app.utils.cleanup import cleanup_track_files

# logger = logging.getLogger(__name__)
# router = Router()
# config = load_config()

# SC_URL_PATTERN = re.compile(
#     r"https?://(?:www\.|m\.|on\.)?soundcloud\.com/\S+",
#     re.IGNORECASE,
# )


# class QualityCallback(CallbackData, prefix="sc_q"):
#     token: str
#     quality: str


# def build_quality_keyboard(
#     token: str, presets: list[tuple[str, str]]
# ) -> InlineKeyboardMarkup:
#     rows = [
#         [
#             InlineKeyboardButton(
#                 text=label,
#                 callback_data=QualityCallback(token=token, quality=q_key).pack(),
#             )
#         ]
#         for label, q_key in presets
#     ]
#     return InlineKeyboardMarkup(inline_keyboard=rows)


# @router.message(F.text.regexp(SC_URL_PATTERN))
# async def handle_sc_link(message: Message) -> None:
#     match = SC_URL_PATTERN.search(message.text or "")
#     if not match:
#         return

#     url = match.group(0).rstrip(").,!?")
#     wait_msg = await message.answer(
#         "🔍 Checking the link and fetching available qualities..."
#     )

#     try:
#         info = await asyncio.wait_for(inspect_track_qualities(url), timeout=35)
#         token = register_url(url)
#         keyboard = build_quality_keyboard(token, info["presets"])

#         caption_text = (
#             f"🎶 <b>{info['title']}</b>\n"
#             f"👤 {info['uploader']}\n\n"
#             "Please choose your preferred audio quality:"
#         )
#         thumb_url = info.get("thumbnail")

#         if thumb_url:
#             try:
#                 await message.answer_photo(
#                     photo=thumb_url,
#                     caption=caption_text,
#                     parse_mode="HTML",
#                     reply_markup=keyboard,
#                 )
#                 await wait_msg.delete()
#                 return
#             except Exception:
#                 logger.warning(
#                     "Could not send cover photo, falling back to text: %s", thumb_url
#                 )

#         await wait_msg.edit_text(
#             caption_text,
#             parse_mode="HTML",
#             reply_markup=keyboard,
#         )
#     except asyncio.TimeoutError:
#         logger.warning("Timeout while inspecting SoundCloud link: %s", url)
#         await wait_msg.edit_text(
#             "⏳ Request timed out while checking SoundCloud. Please try again."
#         )
#     except Exception:
#         logger.exception("Failed to inspect SoundCloud link: %s", url)
#         await wait_msg.edit_text(
#             "❌ Failed to inspect this link. Please check the URL and try again."
#         )


# @router.callback_query(QualityCallback.filter())
# async def handle_quality_choice(
#     callback: CallbackQuery, callback_data: QualityCallback
# ) -> None:
#     await callback.answer("Preparing your download...")

#     if not callback.message:
#         return

#     url = get_url(callback_data.token)
#     if not url:
#         await callback.message.answer(
#             "⚠️ This link session has expired. Please send the link again."
#         )
#         return

#     status_msg = await callback.message.answer(
#         "⬇️ Downloading and processing your audio..."
#     )

#     result = None
#     try:
#         result = await asyncio.wait_for(
#             download_selected_quality(
#                 url=url,
#                 quality_key=callback_data.quality,
#                 output_dir=config.download_dir,
#             ),
#             timeout=120,
#         )
#         file_path = str(result["file_path"])

#         if not os.path.exists(file_path):
#             await status_msg.edit_text("❌ Downloaded file was not found.")
#             return

#         raw_duration = result.get("duration")
#         duration_sec = (
#             int(round(raw_duration)) if isinstance(raw_duration, (int, float)) else None
#         )

#         audio_file = FSInputFile(file_path)
#         await callback.message.answer_audio(
#             audio=audio_file,
#             title=result["title"],
#             performer=result["uploader"],
#             duration=duration_sec,
#         )
#         await status_msg.delete()

#     except asyncio.TimeoutError:
#         logger.warning("Timeout while downloading/processing SoundCloud track: %s", url)
#         await status_msg.edit_text(
#             "⏳ Download took too long and timed out. Please try again."
#         )
#     except Exception:
#         logger.exception("Failed to download or process SoundCloud track: %s", url)
#         await status_msg.edit_text(
#             "❌ Failed to download or process the track. Please try again."
#         )

#     finally:
#         if result:
#             cleanup_track_files(result.get("file_path"))


# import asyncio
# import logging
# import os
# import re
# from aiogram import F, Router
# from aiogram.filters.callback_data import CallbackData
# from aiogram.types import (
#     CallbackQuery,
#     FSInputFile,
#     InlineKeyboardButton,
#     InlineKeyboardMarkup,
#     Message,
# )

# from app.config import load_config
# from app.services.downloader import (
#     download_selected_quality,
#     get_url,
#     inspect_track_qualities,
#     register_url,
# )
# from app.utils.cleanup import cleanup_track_files

# logger = logging.getLogger(__name__)
# router = Router()
# config = load_config()

# SC_URL_PATTERN = re.compile(
#     r"https?://(?:www\.|m\.|on\.)?soundcloud\.com/\S+",
#     re.IGNORECASE,
# )


# class QualityCallback(CallbackData, prefix="sc_q"):
#     token: str
#     quality: str


# def build_quality_keyboard(
#     token: str, presets: list[tuple[str, str]]
# ) -> InlineKeyboardMarkup:
#     rows = [
#         [
#             InlineKeyboardButton(
#                 text=label,
#                 callback_data=QualityCallback(token=token, quality=q_key).pack(),
#             )
#         ]
#         for label, q_key in presets
#     ]
#     return InlineKeyboardMarkup(inline_keyboard=rows)


# @router.message(F.text.regexp(SC_URL_PATTERN))
# async def handle_sc_link(message: Message) -> None:
#     match = SC_URL_PATTERN.search(message.text or "")
#     if not match:
#         return

#     url = match.group(0).rstrip(").,!?")
#     wait_msg = await message.answer(
#         "🔍 Checking the link and fetching available qualities..."
#     )

#     try:
#         info = await asyncio.wait_for(inspect_track_qualities(url), timeout=35)
#         token = register_url(url)
#         keyboard = build_quality_keyboard(token, info["presets"])

#         caption_text = (
#             f"🎶 <b>{info['title']}</b>\n"
#             f"👤 {info['uploader']}\n\n"
#             "Please choose your preferred audio quality:"
#         )
#         thumb_url = info.get("thumbnail")

#         if thumb_url:
#             try:
#                 await message.answer_photo(
#                     photo=thumb_url,
#                     caption=caption_text,
#                     parse_mode="HTML",
#                     reply_markup=keyboard,
#                 )
#                 await wait_msg.delete()
#                 return
#             except Exception:
#                 logger.warning(
#                     "Could not send cover photo, falling back to text: %s", thumb_url
#                 )

#         await wait_msg.edit_text(
#             caption_text,
#             parse_mode="HTML",
#             reply_markup=keyboard,
#         )
#     except asyncio.TimeoutError:
#         logger.warning("Timeout while inspecting SoundCloud link: %s", url)
#         await wait_msg.edit_text(
#             "⏳ Request timed out while checking SoundCloud. Please try again."
#         )
#     except Exception:
#         logger.exception("Failed to inspect SoundCloud link: %s", url)
#         await wait_msg.edit_text(
#             "❌ Failed to inspect this link. Please check the URL and try again."
#         )


# @router.callback_query(QualityCallback.filter())
# async def handle_quality_choice(
#     callback: CallbackQuery, callback_data: QualityCallback
# ) -> None:
#     await callback.answer("Preparing your download...")

#     if not callback.message:
#         return

#     url = get_url(callback_data.token)
#     if not url:
#         await callback.message.answer(
#             "⚠️ This link session has expired. Please send the link again."
#         )
#         return

#     status_msg = await callback.message.answer(
#         "⬇️ Downloading and processing your audio..."
#     )

#     result = None
#     try:
#         result = await asyncio.wait_for(
#             download_selected_quality(
#                 url=url,
#                 quality_key=callback_data.quality,
#                 output_dir=config.download_dir,
#             ),
#             timeout=120,
#         )
#         file_path = str(result["file_path"])

#         if not os.path.exists(file_path):
#             await status_msg.edit_text("❌ Downloaded file was not found.")
#             return

#         raw_duration = result.get("duration")
#         duration_sec = (
#             int(round(raw_duration)) if isinstance(raw_duration, (int, float)) else None
#         )

#         audio_file = FSInputFile(file_path)
#         await callback.message.answer_audio(
#             audio=audio_file,
#             title=result["title"],
#             performer=result["uploader"],
#             duration=duration_sec,
#         )
#         await status_msg.delete()

#     except asyncio.TimeoutError:
#         logger.warning("Timeout while downloading/processing SoundCloud track: %s", url)
#         await status_msg.edit_text(
#             "⏳ Download took too long and timed out. Please try again."
#         )
#     except Exception:
#         logger.exception("Failed to download or process SoundCloud track: %s", url)
#         await status_msg.edit_text(
#             "❌ Failed to download or process the track. Please try again."
#         )

#     finally:
#         if result:
#             cleanup_track_files(result.get("file_path"))


import asyncio
import logging
import os
import re
from aiogram import F, Router
from aiogram.filters.callback_data import CallbackData
from aiogram.types import (
    CallbackQuery,
    FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from app.config import load_config
from app.services.downloader import (
    download_selected_quality,
    get_url,
    inspect_track_qualities,
    register_url,
)
from app.utils.cleanup import cleanup_track_files

logger = logging.getLogger(__name__)
router = Router()
config = load_config()

SC_URL_PATTERN = re.compile(
    r"https?://(?:www\.|m\.|on\.)?soundcloud\.com/\S+",
    re.IGNORECASE,
)


class QualityCallback(CallbackData, prefix="sc_q"):
    token: str
    quality: str


def build_quality_keyboard(
    token: str, presets: list[tuple[str, str]]
) -> InlineKeyboardMarkup:
    rows = [
        [
            InlineKeyboardButton(
                text=label,
                callback_data=QualityCallback(token=token, quality=q_key).pack(),
            )
        ]
        for label, q_key in presets
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


@router.message(F.text.regexp(SC_URL_PATTERN))
async def handle_sc_link(message: Message) -> None:
    match = SC_URL_PATTERN.search(message.text or "")
    if not match:
        return

    url = match.group(0).rstrip(").,!?")
    wait_msg = await message.answer(
        "🔍 Checking the link and fetching available qualities..."
    )

    try:
        info = await asyncio.wait_for(inspect_track_qualities(url), timeout=35)
        token = register_url(url)
        keyboard = build_quality_keyboard(token, info["presets"])

        caption_text = (
            f"🎶 <b>{info['title']}</b>\n"
            f"👤 {info['uploader']}\n\n"
            "Please choose your preferred audio quality:"
        )
        thumb_url = info.get("thumbnail")

        if thumb_url:
            try:
                await message.answer_photo(
                    photo=thumb_url,
                    caption=caption_text,
                    parse_mode="HTML",
                    reply_markup=keyboard,
                )
                await wait_msg.delete()
                return
            except Exception:
                logger.warning(
                    "Could not send cover photo, falling back to text: %s", thumb_url
                )

        await wait_msg.edit_text(
            caption_text,
            parse_mode="HTML",
            reply_markup=keyboard,
        )
    except asyncio.TimeoutError:
        logger.warning("Timeout while inspecting SoundCloud link: %s", url)
        await wait_msg.edit_text(
            "⏳ Request timed out while checking SoundCloud. Please try again."
        )
    except Exception:
        logger.exception("Failed to inspect SoundCloud link: %s", url)
        await wait_msg.edit_text(
            "❌ Failed to inspect this link. Please check the URL and try again."
        )


@router.callback_query(QualityCallback.filter())
async def handle_quality_choice(
    callback: CallbackQuery, callback_data: QualityCallback
) -> None:
    await callback.answer("Preparing your download...")

    if not callback.message:
        return

    url = get_url(callback_data.token)
    if not url:
        await callback.message.answer(
            "⚠️ This link session has expired. Please send the link again."
        )
        return

    status_msg = await callback.message.answer(
        "⬇️ Downloading and processing your audio..."
    )

    result = None
    try:
        result = await asyncio.wait_for(
            download_selected_quality(
                url=url,
                quality_key=callback_data.quality,
                output_dir=config.download_dir,
            ),
            timeout=120,
        )
        file_path = str(result["file_path"])

        if not os.path.exists(file_path):
            await status_msg.edit_text("❌ Downloaded file was not found.")
            return

        raw_duration = result.get("duration")
        duration_sec = (
            int(round(raw_duration)) if isinstance(raw_duration, (int, float)) else None
        )

        thumb_file = None
        thumb_path = result.get("thumbnail_path")
        if thumb_path and os.path.exists(str(thumb_path)):
            thumb_file = FSInputFile(str(thumb_path))

        audio_file = FSInputFile(file_path)
        try:
            await callback.message.answer_audio(
                audio=audio_file,
                title=result["title"],
                performer=result["uploader"],
                duration=duration_sec,
                thumbnail=thumb_file,
            )
        except Exception:
            if thumb_file:
                logger.warning("Retrying answer_audio without thumbnail for: %s", url)
                await callback.message.answer_audio(
                    audio=FSInputFile(file_path),
                    title=result["title"],
                    performer=result["uploader"],
                    duration=duration_sec,
                )
            else:
                raise

        await status_msg.delete()

    except asyncio.TimeoutError:
        logger.warning("Timeout while downloading/processing SoundCloud track: %s", url)
        await status_msg.edit_text(
            "⏳ Download took too long and timed out. Please try again."
        )
    except Exception:
        logger.exception("Failed to download or process SoundCloud track: %s", url)
        await status_msg.edit_text(
            "❌ Failed to download or process the track. Please try again."
        )

    finally:
        if result:
            cleanup_track_files(result.get("file_path"))
            cleanup_track_files(result.get("thumbnail_path"))
