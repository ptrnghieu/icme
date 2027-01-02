"""Engine settings and input of the multimodal LLMs in vLLM (Appendix A.2.2).

Modalities: "avt" (video, audio, subtitle), "at" (no video), "vt" (no audio).
"""

import subprocess
import tempfile
from pathlib import Path

from prompts import SYSTEM

# pixels per frame, tried in turn when a prompt does not fit
SMALLER_FRAMES = (None, 256 * 28 * 28, 128 * 28 * 28)


def load_audio(video):
    """Audio track as 16 kHz mono."""
    import librosa

    with tempfile.TemporaryDirectory() as folder:
        wav = str(Path(folder) / "audio.wav")
        subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-vn", "-acodec", "pcm_s16le", wav],
            check=True,
            timeout=120,
        )
        return librosa.load(wav, sr=16000)[0]


def load_frames(video, max_pixels=None):
    """Frames (T, H, W, 3) and their rate per second."""
    from qwen_omni_utils import process_mm_info

    content = {"type": "video", "video": video, **({"max_pixels": max_pixels} if max_pixels else {})}
    _, _, videos, info = process_mm_info(
        [{"role": "user", "content": [content]}], use_audio_in_video=False, return_video_kwargs=True
    )
    frames = videos[0].permute(0, 2, 3, 1).clamp(0, 255).round().to("cpu").numpy().astype("uint8")
    return frames, float(info["fps"][0])


def spread(n, most):
    """At most `most` evenly spaced indices of range(n)."""
    return list(range(n)) if n <= most else sorted({round(i * (n - 1) / (most - 1)) for i in range(most)})


class QwenOmni:
    """Qwen2.5-Omni (thinker only)."""

    revision, stop, max_tokens = None, ("<|im_end|>", "<|endoftext|>"), 512

    def __init__(self, model, modalities="avt"):
        self.model, self.modalities = model, modalities
        from transformers import AutoProcessor

        self.processor = AutoProcessor.from_pretrained(model, revision=self.revision)
        self.tokenizer = self.processor.tokenizer

    def engine(self):
        return dict(
            limit_mm_per_prompt={"audio": int(self.modalities != "vt"), "video": int(self.modalities != "at")}
        )

    def stop_ids(self):
        return [self.tokenizer.convert_tokens_to_ids(t) for t in self.stop]

    def request(self, clip, prompt, max_pixels=None):
        media = {}
        if self.modalities != "at":
            media["video"] = load_frames(clip["video"], max_pixels)[0]
        if self.modalities != "vt":
            media["audio"] = (load_audio(clip["video"]), 16000)
        kind = "audio" if self.modalities == "at" else "video"
        chat = [
            {"role": "system", "content": [{"type": "text", "text": SYSTEM}]},
            {
                "role": "user",
                "content": [{"type": kind, kind: clip["video"]}, {"type": "text", "text": prompt}],
            },
        ]
        request = {
            "prompt": self.processor.apply_chat_template(chat, add_generation_prompt=True, tokenize=False),
            "multi_modal_data": media,
        }
        if self.modalities == "avt":
            request["mm_processor_kwargs"] = {"use_audio_in_video": True}
        return request


class MiniCPMo(QwenOmni):
    """MiniCPM-o-2.6; vLLM keeps at most 16 frames per video for this model."""

    revision, max_frames = "cf0b69a6118cd3b2c90bb37f3f4366e2fba802ab", 16

    def __init__(self, model, modalities="avt"):
        self.model, self.modalities = model, modalities
        from transformers import AutoTokenizer

        self.tokenizer = AutoTokenizer.from_pretrained(model, trust_remote_code=True, revision=self.revision)

    def engine(self):
        video = {"count": 1, "num_frames": self.max_frames} if self.modalities != "at" else 0
        return dict(
            revision=self.revision,
            tokenizer_revision=self.revision,
            trust_remote_code=True,
            max_num_batched_tokens=2048,  # the default profiles too many videos for a T4
            limit_mm_per_prompt={"audio": int(self.modalities != "vt"), "video": video},
        )

    def request(self, clip, prompt, max_pixels=None):
        media, slots = {}, []
        if self.modalities != "at":
            frames, _ = load_frames(clip["video"], max_pixels)
            media["video"] = frames[spread(len(frames), self.max_frames)]
            slots.append("(<video>./</video>)")
        if self.modalities != "vt":
            media["audio"] = (load_audio(clip["video"]), 16000)
            slots.append("(<audio>./</audio>)")
        chat = [{"role": "user", "content": "\n".join(slots) + "\n" + prompt}]
        return {
            "prompt": self.tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True),
            "multi_modal_data": media,
        }


class Gemma4(QwenOmni):
    """At most 32 frames and 30 s of audio, text between the two as in the model card, thinking off."""

    revision, max_frames, max_seconds, max_tokens = "4ecc2ba63bcac23ba4a767fc87025b1450f84c9c", 32, 30, 768

    def __init__(self, model, modalities="avt"):
        self.model, self.modalities = model, modalities
        from transformers import AutoTokenizer

        self.tokenizer = AutoTokenizer.from_pretrained(model, revision=self.revision)

    def stop_ids(self):
        return [1, 106, 50]  # eos_token_id of generation_config.json

    def engine(self):
        video = {"count": 1, "num_frames": self.max_frames} if self.modalities != "at" else 0
        # the checkpoint asks for bfloat16 in the audio and vision encoders; fp16 throughout, like the language model
        return dict(
            revision=self.revision,
            tokenizer_revision=self.revision,
            attention_backend="TRITON_ATTN",
            max_num_batched_tokens=4096,
            hf_overrides={"audio_config": {"dtype": "float16"}, "vision_config": {"dtype": "float16"}},
            limit_mm_per_prompt={"image": 0, "audio": int(self.modalities != "vt"), "video": video},
        )

    def request(self, clip, prompt, max_pixels=None):
        content, media = [], {}
        if self.modalities != "at":
            frames, fps = load_frames(clip["video"], max_pixels)
            keep = spread(len(frames), self.max_frames)
            about = dict(
                fps=fps,
                duration=len(frames) / fps,
                total_num_frames=len(frames),
                frames_indices=keep,
                video_backend="opencv",
                do_sample_frames=False,
            )
            media["video"] = [(frames[keep], about)]
            content.append({"type": "video"})
        content.append({"type": "text", "text": prompt})
        if self.modalities != "vt":
            media["audio"] = [(load_audio(clip["video"])[: self.max_seconds * 16000], 16000)]
            content.append({"type": "audio"})
        text = self.tokenizer.apply_chat_template(
            [{"role": "user", "content": content}], tokenize=False, add_generation_prompt=True
        )
        ids = self.tokenizer.encode(text, add_special_tokens=False)  # token ids: exactly one <bos>
        return {"prompt_token_ids": ids, "multi_modal_data": media}


BACKBONES = {
    "omni7b": (QwenOmni, "Qwen/Qwen2.5-Omni-7B"),
    "omni3b": (QwenOmni, "Qwen/Qwen2.5-Omni-3B"),
    "minicpmo": (MiniCPMo, "openbmb/MiniCPM-o-2_6"),
    "gemma4": (Gemma4, "google/gemma-4-E4B-it"),
}


def load_backbone(name, modalities="avt"):
    kind, model = BACKBONES[name]
    return kind(model, modalities)
