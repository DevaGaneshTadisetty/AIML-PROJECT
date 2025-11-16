from app.diarizer import process_offline
import numpy as np
def test_process_offline_smoke():
    # tiny synthetic audio (~1s)
    sr = 16000
    mix = (np.random.randn(sr) * 0.001).astype('float32')
    target = (np.random.randn(int(0.5*sr)) * 0.001).astype('float32')
    out = process_offline(mix, sr, target, sr)
    assert isinstance(out, list)
