#!/usr/bin/env python3
import sys, os, json
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from app.audio_io import load_audio, save_wav
from app.diarizer import process_offline

def main():
    if len(sys.argv) < 3:
        print('Usage: run_offline.py <mixture.wav> <target.wav>')
        sys.exit(1)
    mix_path = Path(sys.argv[1])
    target_path = Path(sys.argv[2])
    out_dir = Path('outputs')
    out_dir.mkdir(exist_ok=True)
    mix, sr = load_audio(mix_path)
    target, _ = load_audio(target_path)
    result = process_offline(mix, sr, target, sr)
    out_json = out_dir / 'diarization.json'
    with open(out_json, 'w', encoding='utf8') as f:
        json.dump(result, f, indent=2)
    # create a stub target_speaker.wav
    save_wav(out_dir / 'target_speaker.wav', mix, sr)
    print('Wrote outputs to', out_dir.resolve())

if __name__ == '__main__':
    main()
