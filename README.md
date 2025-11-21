# CrisprWhisper Live MLX (Apple Silicon)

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