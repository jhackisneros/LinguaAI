import torch
import librosa
import soundfile as sf

from io import BytesIO
from functools import lru_cache

from transformers import (
    AutoFeatureExtractor,
    AutoModelForCTC
)

from huggingface_hub import hf_hub_download

import json


MODEL_ID = "facebook/wav2vec2-lv-60-espeak-cv-ft"


@lru_cache(maxsize=1)
def load_phonetic_model():

    print("Cargando modelo fonetico Wav2Vec2...")

    extractor = AutoFeatureExtractor.from_pretrained(
        MODEL_ID, local_files_only=True)

    model = AutoModelForCTC.from_pretrained(
        MODEL_ID, local_files_only=True)

    model.eval()

    vocab_path = hf_hub_download(
        repo_id=MODEL_ID,
        filename="vocab.json", local_files_only=True
    )

    with open(vocab_path, encoding="utf-8") as file:

        vocab = json.load(file)

    id_to_token = {
        index: token
        for token, index in vocab.items()
    }

    print("Modelo fonetico cargado correctamente.")

    return extractor, model, id_to_token


def recognize_phonemes(audio_bytes):

    audio, sample_rate = sf.read(
        BytesIO(audio_bytes),
        dtype="float32"
    )

    if audio.ndim > 1:
        audio = audio.mean(axis=1)

    if len(audio) == 0:
        raise ValueError("El audio esta vacio.")

    if sample_rate != 16000:

        audio = librosa.resample(
            audio,
            orig_sr=sample_rate,
            target_sr=16000
        )

    extractor, model, id_to_token = load_phonetic_model()

    inputs = extractor(
        audio,
        sampling_rate=16000,
        return_tensors="pt"
    )

    with torch.inference_mode():

        logits = model(**inputs).logits

        predicted_ids = torch.argmax(
            logits,
            dim=-1
        )[0].tolist()

    phonemes = []
    previous = None

    for token_id in predicted_ids:

        if token_id != previous:

            token = id_to_token.get(
                token_id,
                "<unk>"
            )

            if token_id != model.config.pad_token_id and token not in [
                "<pad>",
                "<s>",
                "</s>",
                "<unk>",
                "|"
            ]:
                phonemes.append(token)

        previous = token_id

    return {
        "phonemes": phonemes,
        "phonetic_text": " ".join(phonemes),
        "duration": round(len(audio) / 16000, 2)
    }

