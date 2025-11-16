"""app.diarizer
Orchestrates a simple offline diarization + target-detection flow.

This is a friendly, readable implementation to help you understand the data flow.
It uses the other small modules in `app/` and returns a list of dictionaries with
keys: speaker, start, end, text, confidence, sim.

Replace the small stubs with real models to get production-grade results.
"""
from .audio_io import save_wav
from .denoise import denoise
from .vad import vad_segments
from .overlap import detect_overlap
from .separator import separate
from .speaker_embed import embed_audio, is_target
from .asr_module import transcribe
from .punctuator import punctuate

def process_offline(mix_audio, sr, target_audio, target_sr):
    """Process an offline mixture and a target sample and return diarization JSON.

    Args:
        mix_audio: numpy array of the mixture audio
        sr: sample rate of mixture
        target_audio: numpy array of the target reference clip
        target_sr: sample rate of the target clip

    Returns:
        A list of dicts: [{'speaker':..., 'start':..., 'end':..., 'text':..., 'confidence':..., 'sim':...}, ...]
    """
    clean = denoise(mix_audio, sr)
    segs = vad_segments(clean, sr)
    overlaps = detect_overlap(clean, sr, segs)
    target_emb = embed_audio(target_audio, target_sr)
    outputs = []
    for s in segs:
        start, end = s
        s_start_idx = int(start * sr)
        s_end_idx = int(end * sr)
        seg_audio = clean[s_start_idx:s_end_idx]
        if s in overlaps:
            parts = separate(seg_audio, sr)
        else:
            parts = [seg_audio]
        for p in parts:
            emb = embed_audio(p, sr)
            is_t, sim = is_target(emb, target_emb)
            label = 'Target' if is_t else 'Speaker_Other'
            text, conf = transcribe(p, sr)
            text = punctuate(text)
            outputs.append({'speaker': label, 'start': start, 'end': end, 'text': text, 'confidence': conf, 'sim': float(sim)})
    outputs = sorted(outputs, key=lambda x: x['start'])
    return outputs
