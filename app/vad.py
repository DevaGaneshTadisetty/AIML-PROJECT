"""app.vad
A tiny, easy-to-understand voice activity detector (VAD) stub.

It's intentionally naive — an energy-based detector — so it's readable and useful as
a learning tool. For production, replace this implementation with a model-backed VAD
(pyannote, WebRTC VAD, or an FSMN-based VAD) for better accuracy.
"""
def vad_segments(audio, sr, frame_ms=30, threshold=0.01):
    """Return a list of (start_s, end_s) speech segments.

    Args:
        audio: 1D numpy array of audio samples
        sr: sample rate (Hz)
        frame_ms: frame size in milliseconds
        threshold: energy threshold for speech detection

    This is a simple implementation: compute mean absolute energy per frame and
    label frames above `threshold` as speech. The function then merges contiguous
    speech frames into segments.
    """
    import numpy as np
    frame_len = int(sr * (frame_ms/1000.0))
    if frame_len <= 0:
        frame_len = 512
    energies = []
    for i in range(0, len(audio), frame_len):
        frame = audio[i:i+frame_len]
        energies.append(abs(frame).mean())
    segs = []
    cur = None
    for idx, e in enumerate(energies):
        t = idx * (frame_len / sr)
        if e > threshold:
            if cur is None:
                cur = [t, t + frame_len/sr]
            else:
                cur[1] = t + frame_len/sr
        else:
            if cur is not None:
                segs.append(tuple(cur))
                cur = None
    if cur is not None:
        segs.append(tuple(cur))
    return segs
