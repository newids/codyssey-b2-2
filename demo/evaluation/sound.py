"""평가 답변 영상의 소리: 배경 음악과 효과음을 합성하고 나레이션과 섞는다.

악기와 효과음, 소리 크기는 demo/video/sound.py의 것을 그대로 쓴다. 영상이 길어서 음악은 16마디를 만들어 되풀이하고,
묶음(항목 1~4)마다 악기를 다르게 섞는다. 소리 파일은 저장소에 두지 않고 record_evaluation.py가 녹화할 때 만든다.
"""
import subprocess

import numpy as np

from demo.evaluation import voice
from demo.video import sound as kit

BPM, BARS = 92, 16
BEAT = 60 / BPM
MUSIC_GAIN, EFFECT_GAIN = 0.24, 0.30
FADE_IN, FADE_OUT = 1.2, 3.0
RAMP = 2.0  # 묶음이 바뀔 때 악기를 바꾸는 시간(초)
LAYERS = ("pad", "arp", "bass", "bell")
MIX = {"intro": (0.9, 0.0, 0.0, 0.8), "1": (0.8, 0.7, 0.6, 0.0), "2": (0.8, 0.9, 0.7, 0.2), "3": (1.0, 0.4, 0.7, 0.6), "4": (0.8, 1.0, 0.8, 0.3), "outro": (1.0, 0.3, 0.5, 1.0)}


def bar_notes(bar: int) -> dict:
    """한 마디에서 악기마다 낼 음 [(시각, 소리, 크기, 좌우), ...]"""
    start, (root, tones) = bar * BEAT * 4, kit.CHORDS[bar % 4]
    t = kit.times(BEAT * 1.8)
    bass = kit.soften((np.sin(2 * np.pi * kit.hz(root) * t) + 0.35 * np.sin(4 * np.pi * kit.hz(root) * t)) * np.exp(-t * 1.8), 0.01, 0.08)
    order = kit.ARP if bar % 8 < 4 else kit.ARP[::-1]
    return {
        "pad": [(start, kit.pad_note(tone, BEAT * 4 + 1.0), 0.085, (i - 1.5) * 0.4) for i, tone in enumerate(tones)],
        "arp": [(start + i * BEAT / 2, kit.pluck(tones[pick] + 12), 0.12 if i % 4 == 0 else 0.08, 0.35 if i % 2 else -0.35) for i, pick in enumerate(order)],
        "bass": [(start, bass, 0.32, 0), (start + BEAT * 2.5, bass, 0.2, 0)],
        "bell": [(start + BEAT * beat, kit.bell(tones[pick] + 24), 0.09, side) for beat, pick, side in ((0, 3, -0.4), (1.5, 1, 0.4))[:2 - bar % 2]],
    }


def make_loops(rng) -> dict:
    """악기별 16마디. 두 번 이어 만든 뒤 뒤쪽을 잘라, 울림이 처음으로 자연스럽게 이어지게 한다."""
    size = int(BARS * 4 * BEAT * kit.RATE)
    notes = [bar_notes(bar) for bar in range(BARS * 2)]
    result = {}
    for name in LAYERS:
        track = kit.mixdown(size * 2, [note for bar in notes for note in bar[name]])
        result[name] = (track if name == "bass" else kit.reverb(track, rng, 2.2, 0.5))[:, size:]
    return result


def mix_key(scene: dict) -> str:
    return scene["id"] if scene["id"] in MIX else scene["id"][0]


def layer_gain(index: int, scenes: list, length: int):
    points = [(0.0, MIX[mix_key(scenes[0])][index])]
    for before, scene in zip(scenes, scenes[1:]):
        points += [(scene["start"] - 0.1, MIX[mix_key(before)][index]), (scene["start"] - 0.1 + RAMP, MIX[mix_key(scene)][index])]
    return np.interp(np.arange(length) / kit.RATE, *zip(*points))


def make_music(scenes: list, length: int, rng):
    loops, total = make_loops(rng), np.zeros((2, length))
    for index, name in enumerate(LAYERS):
        repeat = -(-length // loops[name].shape[1])
        total += np.tile(loops[name], repeat)[:, :length] * layer_gain(index, scenes, length)
    return total


def place_voice(film: dict) -> list:
    """[(영상 기준 시각, 음성 정보), ...]"""
    clips = voice.load()
    return [(scene["start"] + at, clips[text]) for scene in film["scenes"] for at, text in scene["voice"]]


def read_clip(name: str):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(voice.VOICE_DIR / name), "-af", "highpass=f=80",
                          "-f", "f32le", "-ac", "1", "-ar", str(kit.RATE), "-"], check=True, capture_output=True).stdout
    wave = np.frombuffer(raw, dtype="<f4").astype(float)
    loud = np.abs(wave) > 0.05 * np.abs(wave).max()
    return wave * 0.13 / np.sqrt(np.mean(wave[loud] ** 2))


def render(film: dict, cues: list, duration: float) -> dict:
    """음악, 효과음, 나레이션을 따로 돌려준다."""
    rng, length, placed = np.random.default_rng(kit.SEED), int(duration * kit.RATE), place_voice(film)
    t = np.arange(length) / kit.RATE
    edges = np.minimum(1, t / FADE_IN) * np.minimum(1, (duration - t) / FADE_OUT)
    return {
        "music": make_music(film["scenes"], length, rng) * MUSIC_GAIN * kit.duck(placed, length, kit.MUSIC_DUCK) * edges,
        "effects": kit.effects(cues, duration, rng)[:, :length] * EFFECT_GAIN * kit.duck(placed, length, kit.EFFECT_DUCK),
        "voice": kit.mixdown(length, [(at, read_clip(clip["file"]), np.sqrt(2), 0) for at, clip in placed]),
    }


def write(film: dict, cues: list, duration: float, path: str) -> None:
    """완성한 소리를 가이드 영상과 같은 크기(kit.LOUDNESS)로 맞춰 AAC로 저장한다."""
    track = sum(render(film, cues, duration).values())
    level = "volume={:.2f}dB,alimiter=limit=0.8:level=false".format(kit.LOUDNESS - kit.loudness(track))
    kit.encode(track, path, ["-af", level, "-ar", str(kit.RATE), "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart"])
