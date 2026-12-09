"""Native Windows English OCR through the installed WinRT bindings."""
import asyncio
from pathlib import Path


async def recognise(path: Path) -> str:
    from winrt.windows.globalization import Language
    from winrt.windows.graphics.imaging import BitmapDecoder
    from winrt.windows.media.ocr import OcrEngine
    from winrt.windows.storage import StorageFile, FileAccessMode
    import winrt.windows.storage.streams  # Registers stream projections.

    engine = OcrEngine.try_create_from_language(Language("en-US"))
    if not engine:
        raise ValueError("The Windows English OCR language capability is unavailable.")
    file = await StorageFile.get_file_from_path_async(str(path.resolve()))
    stream = await file.open_async(FileAccessMode.READ)
    try:
        decoder = await BitmapDecoder.create_async(stream)
        if max(decoder.pixel_width, decoder.pixel_height) > OcrEngine.max_image_dimension:
            raise ValueError("Image dimensions exceed the Windows OCR limit.")
        bitmap = await decoder.get_software_bitmap_async()
        report = await engine.recognize_async(bitmap)
        return "\n".join(line.text for line in report.lines)
    finally:
        stream.close()


def extract(path: Path) -> str:
    return asyncio.run(recognise(path))
