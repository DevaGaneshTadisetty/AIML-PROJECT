# Speaker embedding & matching stub. Replace with ERes2NetV2 or ECAPA-TDNN, etc.
import numpy as np
def embed_audio(audio, sr):
    # Return a fixed-dim mock embedding
    return np.ones(256, dtype='float32')

def is_target(emb, target_emb, threshold=0.7):
    # cosine similarity stub (returns True if dot product > threshold)
    import numpy as np
    sim = float((emb * target_emb).sum() / (np.linalg.norm(emb) * np.linalg.norm(target_emb) + 1e-9))
    return sim >= threshold, sim
