# aurarouter-linux-x64

**AuraRouter Linux x64 CPU Backend**

This package is a "sidecar" for **AuraRouter**. It contains the pre-compiled binary payload required to run local LLMs on Linux using the CPU.

## What's inside?
- `llama-server`: Native Linux binary.
- `libggml-cpu-*.so`: A collection of architecture-specific shared libraries (AVX2, Zen4, Sapphire Rapids, etc.) that are dynamically loaded for maximum CPU performance.
- `libllama.so` & `libggml.so`: Required core libraries.

## Requirements
- **OS**: Linux (Ubuntu 22.04+ recommended, or any glibc-based distro).
- **CPU**: Modern x64 processor (AVX2 support recommended).
- **AuraRouter**: Must be installed in the same environment.

## Usage
Simply install this package into the same virtual environment as `aurarouter`:

```bash
pip install aurarouter-linux-x64
```

AuraRouter's `BinaryManager` will automatically detect this package and use it if no compatible GPU-based backend (like `aurarouter-vulkan`) is found.
