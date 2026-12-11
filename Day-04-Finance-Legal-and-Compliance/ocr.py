"""Native Windows English OCR through the installed WinRT bindings."""
import asyncio
import shutil
import subprocess
from pathlib import Path


class OCRUnavailable(ValueError):
    """No configured OCR engine could run."""


async def recognise(path: Path) -> str:
    from winrt.windows.globalization import Language
    from winrt.windows.graphics.imaging import BitmapDecoder
    from winrt.windows.media.ocr import OcrEngine
    from winrt.windows.storage import StorageFile, FileAccessMode
    import winrt.windows.storage.streams  # Registers stream projections.

    engine = OcrEngine.try_create_from_language(Language("en-US"))
    if not engine:
        raise OCRUnavailable("The Windows English OCR language capability is unavailable.")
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


def read_scan(path: Path) -> tuple[str, str]:
    try:
        return extract(path), "Windows OCR"
    except (ImportError, OSError, OCRUnavailable):
        pass
    runtime = Path(__file__).resolve().parent / "ocr-runtime"
    node = shutil.which("node")
    if not node or not (runtime / "node_modules/tesseract.js").is_dir():
        raise OCRUnavailable("OCR is unavailable. Install the local English OCR runtime or upload a digital PDF.")
    try:
        result = subprocess.run([node, str(runtime / "recognise.cjs"), str(path.resolve())],
                                capture_output=True, encoding="utf-8", timeout=35, check=True)
    except subprocess.TimeoutExpired as error:
        raise OCRUnavailable("Local image OCR timed out. Try a clearer or smaller scan.") from error
    except (OSError, subprocess.CalledProcessError, UnicodeError) as error:
        raise OCRUnavailable("Local image OCR could not run. Check the runtime and its English model.") from error
    return result.stdout, "Tesseract.js OCR (offline)"
