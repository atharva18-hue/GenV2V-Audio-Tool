"""Check the local PyTorch / CUDA setup for GenV2V.

Exits with a clear message (code 1) when torch is not installed, instead
of crashing with a bare ImportError traceback.
"""
import sys

try:
    import torch
except ImportError:
    print("ERROR: PyTorch is not installed.")
    print("Install it first, e.g.:")
    print("  pip install torch --index-url https://download.pytorch.org/whl/cu118")
    sys.exit(1)

print("python", sys.version.split()[0])
print("torch", torch.__version__)
print("cuda available:", torch.cuda.is_available())
print("cuda count:", torch.cuda.device_count())
print("device name:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "none")
