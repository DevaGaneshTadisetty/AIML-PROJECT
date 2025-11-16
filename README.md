# Target Speaker Diarization & ASR — Human-friendly Scaffold

Hi! 👋 This repository is a friendly, easy-to-understand starting point for building a
Target Speaker Diarization and ASR system — the kind of tool that can listen to a
meeting, find the voice of one particular person (using a short reference clip),
separate that voice from the rest, and produce clean, timestamped transcriptions.

⚠️ Important: This scaffold contains **stubs** (placeholders) for heavy models like
diarization, separation, speaker embedding, and ASR. Those parts are intentionally
minimal so you can plug your preferred open-source models (pyannote, MossFormer2,
ERes2NetV2, Paraformer/Whisper, etc.) without being tied to any specific setup.

What you'll find here
- `app/` — modular Python package where each file does one job. Look for `TODO` notes
  where you should insert real model code.
- `scripts/run_offline.py` — a simple command-line runner for testing the offline flow.
- `app/api.py` — a friendly FastAPI server exposing a file-upload endpoint and a
  WebSocket stub for streaming demos.
- `configs/default.yaml` — basic configuration values (sample rates, thresholds, chunk sizes).
- `requirements.txt` — minimal Python packages to get the scaffold running.

How to use this scaffold (quick start)
1. Create and activate a virtual environment (Python 3.10+ recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run the offline demo (it uses mocks, so it won't perform real separation yet):
   ```bash
   python scripts/run_offline.py examples/mixture_audio_example.wav examples/target_sample_example.wav
   ```
   Check `outputs/diarization.json` and `outputs/target_speaker.wav` for results.

Where to go next (suggested order)
1. Integrate a robust VAD (e.g., pyannote or FSMN-VAD) — replace `app/vad.py`.
2. Plug a separation model (MossFormer2 or similar) into `app/separator.py`.
3. Add a speaker embedding model (ERes2NetV2 or ECAPA-TDNN) in `app/speaker_embed.py`.
4. Add an ASR backend (Paraformer for low latency or Whisper for robustness) in `app/asr_module.py`.
5. Re-run the offline script and iterate until outputs look good.

If you'd like, I can:
- Add a working Whisper-based ASR integration next, or
- Replace the stub VAD with a real pyannote VAD, or
- Wire in a small, low-latency separation model so you can test target extraction.

Tell me which one and I'll update the project directly.

Good luck — and happy building! 🎧🧠
