"""Repair nested-WAV headers in SceneSpeak's existing speech cache."""

from pathlib import Path

from speech.tts import _validate_cached



def repair_file(file):
    """Validate one WAV and repair a nested header without removing its file."""
    original = file.read_bytes()
    try:
        repaired = _validate_cached(original)
    except RuntimeError:
        return False
    if repaired == original:
        return False
    temporary = file.with_suffix(".wav.tmp")
    temporary.write_bytes(repaired)
    temporary.replace(file)
    return True


def main():
    """Check every cached WAV and report how many nested headers were fixed."""
    cache_folder = Path(__file__).resolve().parent / "cache"
    fixed = 0
    for file in cache_folder.glob("*.wav"):
        fixed += repair_file(file)
    print(f"Successfully repaired {fixed} audio files.")


if __name__ == "__main__":
    main()
