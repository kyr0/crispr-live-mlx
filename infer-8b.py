from mlx_whisper import transcribe

MODEL_PATH = "kyr0/crisperwhisper-unsloth-mlx-8b"
AUDIO_PATH = "audio.wav"

if __name__ == "__main__":
    out = transcribe(AUDIO_PATH, path_or_hf_repo=MODEL_PATH)
    print(out["text"])

