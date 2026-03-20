from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="ambind/vosk-model-small-en-us-0.15",
    local_dir="model/vosk-model-small-en-us-0.15",
    local_dir_use_symlinks=False
)

print("Model Downloaded Successfully!")