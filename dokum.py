"""Kuklaci döküm aracı: ses veya videodan kelime zamanlı JSON ve SRT altyazı üretir.

Bilgisayarında çalışır, API anahtarı istemez. FFmpeg ve faster-whisper gerekir.

  uv run --with faster-whisper dokum.py video.mp4
  python dokum.py video.mp4 --words kelimeler.json

Whisper tekrarları ve yarım kalan cümleleri yutabilir. Kesmeden önce kaydı dinle.
"""
import argparse
import json
import subprocess
from pathlib import Path


def srt_time(seconds):
    ms = round(seconds * 1000)
    return f"{ms // 3_600_000:02}:{ms // 60_000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def duration(media):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(media)]))


def load_words(path):
    raw = json.loads(path.read_text(encoding="utf-8"))
    raw = raw["words"] if isinstance(raw, dict) else raw
    words = [tuple(w[:3]) if isinstance(w, list) else (w["start"], w["end"], w["text"])
             for w in raw if isinstance(w, list) or w.get("type", "word") == "word"]
    return [(start, end, text.strip()) for start, end, text in words if text.strip()]


def transcribe(media, model_name, device, language, hint):
    import numpy as np
    from faster_whisper import WhisperModel

    pcm = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(media), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
    model = WhisperModel(model_name, device=device, compute_type="int8" if device == "cpu" else "float16")
    segments, _ = model.transcribe(
        np.frombuffer(pcm, dtype="float32"), language=language, word_timestamps=True,
        condition_on_previous_text=False, initial_prompt=hint)
    return [(round(w.start, 3), round(w.end, 3), w.word.strip())
            for segment in segments for w in segment.words if w.word.strip()]


def to_json(words, language, seconds):
    items, previous = [], None
    for start, end, text in words:
        if previous is not None and start > previous:
            items.append({"text": " ", "start": previous, "end": start, "type": "spacing"})
        items.append({"text": text, "start": start, "end": end, "type": "word"})
        previous = end
    return {"language_code": language, "text": " ".join(w[2] for w in words),
            "words": items, "audio_duration_secs": seconds}


def to_srt(words, max_chars=42, max_gap=0.6):
    cues, current = [], []
    for word in words:
        length = sum(len(w[2]) + 1 for w in current) + len(word[2])
        if current and (length > max_chars or word[0] - current[-1][1] > max_gap
                        or current[-1][2][-1] in ".!?"):
            cues.append(current)
            current = []
        current.append(word)
    if current:
        cues.append(current)
    return "\n\n".join(
        f"{i}\n{srt_time(cue[0][0])} --> {srt_time(cue[-1][1])}\n{' '.join(w[2] for w in cue)}"
        for i, cue in enumerate(cues, 1)) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Kelime zamanlı döküm ve altyazı üretir.")
    parser.add_argument("media", type=Path)
    parser.add_argument("--out", type=Path, help="Çıktı klasörü (varsayılan: medyanın yanında 'edit')")
    parser.add_argument("--words", type=Path, help="Hazır kelime zamanları; Whisper çalışmaz")
    parser.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3 veya klasör")
    parser.add_argument("--device", default="cpu", choices=["cpu", "cuda"])
    parser.add_argument("--language", default="tr")
    parser.add_argument("--hint", help="Özel adlar ve terimler")
    args = parser.parse_args()
    if not args.media.is_file():
        parser.error("Medya dosyası bulunamadı.")

    words = load_words(args.words) if args.words else transcribe(
        args.media, args.model, args.device, args.language, args.hint)
    if not words:
        parser.exit(1, "Konuşma bulunamadı.\n")
    out = args.out or args.media.parent / "edit"
    out.mkdir(parents=True, exist_ok=True)
    data = to_json(words, args.language, duration(args.media))
    (out / f"{args.media.stem}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / f"{args.media.stem}.srt").write_text(to_srt(words), encoding="utf-8")
    print(f"{len(words)} kelime yazıldı.")


if __name__ == "__main__":
    main()
