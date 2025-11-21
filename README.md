# CrisprWhisper MLX (Apple Silicon)

CrisprWhisper is a Whisper v3 large fine-tune that works exceptionally well for scenarios where word-level precision is desired. This version uses the optimized Unsloth weights, which I converted into MLX format, and quantized for 8-bit. 

Result: 2x faster inference, 2x smaller model size (~1.6GB).
NOTE: The code below loads the model first, then runs inference - so please don't get irritated by the initial download, model loading delay etc. -- inside of an inference server with warm caches, this model variant performs superb.

Instead of grammatically correct sentences, this model is fine-tuned for word-by-word transcriptions - which is exactly what you probably want to use for interviews, or Alexa-like home automation applications.

### Setup


```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run

At its simplest:

```sh
# downloads the 8b quantized CrisprWhisper model and runs inference
python infer-8b.py
```

The full-precision model:

```sh
python infer.py
```