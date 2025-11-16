"""app.audio_io
Small helper functions for reading and writing audio files.

The functions here are intentionally simple: they read WAV/FLAC/other files via
`soundfile` and ensure output is mono float32. This keeps the rest of the codebase
model-agnostic and predictable. Replace or extend these utilities if you want to
support streaming formats or special encodings.
"""

import soundfile as sf
import numpy as np
from pathlib import Path

def load_audio(path_or_bytes):
    """Load audio from a filename or bytes-like object.

    Returns:
        (audio: np.ndarray, sample_rate: int)

    Notes:
        - Always returns a mono float32 array.
        - If a multi-channel file is given, channels are averaged to mono.
    """
    if isinstance(path_or_bytes, (str, Path)):
        data, sr = sf.read(str(path_or_bytes), always_2d=False)
        if data.ndim > 1:
            data = data.mean(axis=1)
        return data.astype('float32'), sr
    else:
        import io
        f = io.BytesIO(path_or_bytes)
        data, sr = sf.read(f, always_2d=False)
        if data.ndim > 1:
            data = data.mean(axis=1)
        return data.astype('float32'), sr

def save_wav(path, audio, sr):
    """Save audio to `path` using soundfile."""
    sf.write(str(path), audio, sr)
