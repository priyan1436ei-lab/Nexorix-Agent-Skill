# Runtime setup and acceptance gates

The included local_runtime.py connects to a separately started llama.cpp OpenAI-compatible server on loopback port 8080. Obtain a compatible GGUF model from a trusted publisher, review its license and checksum, and start llama-server with that model and host 127.0.0.1. Run the Python script with a prompt to smoke-test inference.

For voice, install whisper.cpp and test multilingual transcription against recorded Tamil and English samples; install Piper and verify an available voice for each required language. Do not assume Tamil synthesis is supported. For desktop and browser, use pywinauto and Playwright in an isolated test profile. Do not grant arbitrary model-generated commands execution access.

Acceptance gates: offline inference, speech accuracy, voice playback, authorized workspace confinement, approval enforcement, cancellation, task persistence, verified desktop actions and restart recovery. These gates are not yet certified. The runtime is a minimal integration scaffold, not an autonomous assistant.
