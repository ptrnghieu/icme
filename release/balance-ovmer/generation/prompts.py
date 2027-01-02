"""Prompts (Appendix A.2.4) and text processing of the official OV-MER evaluation."""

import re

# system prompt of Qwen2.5-Omni
SYSTEM = (
    "You are Qwen, a virtual human developed by the Qwen Team, Alibaba Group, capable of perceiving auditory and visual inputs, "
    "as well as generating text and speech."
)

# official OV-MER prompts: video (with or without audio) and audio only
DESCRIPTION = (
    "Subtitle content of the video: {subtitle} As an expert in the field of emotions, please focus on the facial expressions, body "
    "movements, environment, subtitle content, etc., in the video to discern clues related to the emotions of the individual. "
    "Please provide a detailed description and ultimately predict the emotional state of the individual in the video. "
)
DESCRIPTION_AUDIO = (
    "Subtitle content of the audio: {subtitle}; As an expert in the field of emotions, please focus on the acoustic information and "
    "subtitle content in the audio to discern clues related to the emotions of the individual. Please provide a detailed "
    "description and ultimately predict the emotional state of the individual in the audio."
)
# short answers, after the question of AffectGPT-RL
SHORT = (
    "The subtitle of this video is: <Subtitle>{subtitle}</Subtitle>. Now, please answer my question based on all the provided "
    "information. Please recognize all possible emotional states of the character. Answer in one sentence of the form: "
    "The character's emotional state is <comma-separated emotion words>."
)

# official extraction prompt: description -> at most four emotion words (spelling as released)
EXTRACTION = (
    "Please assume the role of an expert in the field of emotions. We provide clues that may be related to the emotions of the "
    "characters. Based on the provided clues, please identify the emotional states of the main character. The main character is "
    "the one with the most detailed clues. Please separate different emotional categories with commas and output only the clearly "
    "identifiable emotional categories in a list format. Please remember that you can only ouput at most four labels for each "
    "input. If none are identified, please output an empty list. Input: We cannot recognize his emotional state; Output: [] "
    "Input: His emotional state is happy, sad, and angry; Output: [happy, sad, angry] Input: {reason}; Output: "
)

# LLM fusion
FUSION = (
    "Please assume the role of an expert in the field of emotions. Below are {n} descriptions of the same video clip, written "
    "independently by different observers. Based on all of them, please identify the emotional states of the main character. The "
    "main character is the one with the most detailed clues. You may combine emotions mentioned in different descriptions. Please "
    "separate different emotional categories with commas and output only the clearly identifiable emotional categories in a list "
    "format. If none are identified, please output an empty list. Example output: [happy, sad, angry]\n\n{body}\n\nOutput: "
)

# Universal Self-Consistency (Chen et al., 2023)
USC_END = (
    "Evaluate these responses.\nSelect the most consistent response based on majority consensus.\n"
    'Start your answer with "The most consistent response is Response X" (without quotes).'
)

_NEXT_TURN = re.compile(r"(\n\s*(Human|User|Assistant|用户|助手)\s*[:：])|(<\|im_start\|>)")


def user_prompt(kind, subtitle, modalities="avt"):
    if kind == "short":
        return SHORT.format(subtitle=subtitle)
    return (DESCRIPTION_AUDIO if modalities == "at" else DESCRIPTION).format(subtitle=subtitle)


def own_turn(text):
    """Drop everything after an invented next turn."""
    inside = re.search(r"<answer>(.*?)</answer>", text, re.S)
    text = inside.group(1) if inside else text
    end = _NEXT_TURN.search(text)
    return (text[: end.start()] if end else text).strip()


def label_list(response):
    """Official post-processing: '[happy, sad]' -> 'happy, sad'."""
    r = response.strip()
    for prefix in ("输入", "输出", "翻译", "让我们来翻译一下：", "output", "Output", "input", "Input"):
        if r.startswith(prefix):
            r = r[len(prefix) :]
    r = r.strip()
    for prefix in (":", "："):
        if r.startswith(prefix):
            r = r[len(prefix) :]
    r = r.strip().replace("\n", "").strip()
    r = r[1:] if r.startswith("[") else r
    r = r[:-1] if r.endswith("]") else r
    return ", ".join(x.strip() for x in re.split("['\",]", r) if x.strip() not in ("", ","))


def fusion_prompt(descriptions):
    body = "\n\n".join(f"Description {i + 1}: {own_turn(d).strip()}" for i, d in enumerate(descriptions))
    return FUSION.format(n=len(descriptions), body=body)


def usc_prompt(subtitle, descriptions):
    body = "\n\n".join(f"Response {i}: {own_turn(d)}" for i, d in enumerate(descriptions))
    return f"I have generated the following responses to the question: {DESCRIPTION.format(subtitle=subtitle)}\n\n{body}\n\n{USC_END}"


def usc_choice(raw, n=16):
    """Index in 'Response i', 0 if there is none."""
    return next(
        (i for i in (int(m.group(1)) for m in re.finditer(r"Response\s*(\d+)", raw or "")) if i < n), 0
    )
