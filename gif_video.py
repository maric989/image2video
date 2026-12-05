#!/usr/bin/env python3
"""Render projekta iz animiranih GIF-ova: python gif_video.py <ime_projekta>."""

import argparse
import re
from pathlib import Path

import numpy as np
from PIL import Image as PILImage
from moviepy.editor import AudioFileClip, CompositeVideoClip, TextClip, VideoClip
from moviepy.video.compositing.transitions import crossfadein

import main as renderer


def lista_gifova(projekat: Path) -> list[Path]:
    gifs_dir = projekat / "gifs"
    if not gifs_dir.is_dir():
        raise FileNotFoundError(f"Nema GIF foldera: {gifs_dir}/")
    gifs = sorted(
        p for p in gifs_dir.iterdir() if p.is_file() and p.suffix.lower() == ".gif"
    )
    if not gifs:
        raise FileNotFoundError(f"Nema .gif fajlova u {gifs_dir}/")
    return gifs


def ucitaj_gif_plan(projekat: Path) -> list[dict]:
    """Čita tajming GIF scena isključivo iz plan_gif.md."""
    plan_fajl = projekat / "plan_gif.md"
    if not plan_fajl.is_file() or plan_fajl.stat().st_size == 0:
        raise FileNotFoundError(
            f"Nema plan_gif.md u {projekat}/; GIF renderer zahteva poseban plan."
        )

    red_re = re.compile(
        r"\|\s*\**(?P<naziv>[A-Za-z]+\d+)\**\s*"
        r"\|\s*\**(?P<vreme>\d+:\d{2}(?::\d{2})?(?:\s*[-–—]\s*\d+:\d{2}(?::\d{2})?)?)\**\s*\|"
    )
    stavke = []
    for match in red_re.finditer(plan_fajl.read_text(encoding="utf-8")):
        vreme = re.split(r"\s*[-–—]\s*", match.group("vreme"))[0].strip()
        stavke.append(
            {"naziv": match.group("naziv"), "start": renderer.parse_vreme(vreme)}
        )

    if not stavke:
        raise ValueError(f"Nema validnih SlikaN/tajming redova u {plan_fajl}.")
    return sorted(stavke, key=lambda scena: scena["start"])


class AnimatedGifClip(VideoClip):
    """MoviePy clip koji dekodira i kešira jedan GIF frejm u datom trenutku."""

    def __init__(self, putanja: Path, trajanje: float):
        self.gif = PILImage.open(putanja)
        trajanja_frejmova = []
        for i in range(getattr(self.gif, "n_frames", 1)):
            self.gif.seek(i)
            trajanja_frejmova.append(
                max(self.gif.info.get("duration", 100), 20) / 1000
            )
        self.kumulativna_trajanja = np.cumsum(trajanja_frejmova)
        self.trajanje_ciklusa = float(self.kumulativna_trajanja[-1])
        self.indeks_keširanog_frejma = -1
        self.keširani_frejm: np.ndarray | None = None
        super().__init__(make_frame=self.kadar, duration=trajanje)

    def kadar(self, vreme: float) -> np.ndarray:
        vreme_u_ciklusu = vreme % self.trajanje_ciklusa
        indeks = int(
            np.searchsorted(
                self.kumulativna_trajanja, vreme_u_ciklusu, side="right"
            )
        )
        indeks = min(indeks, len(self.kumulativna_trajanja) - 1)
        if indeks != self.indeks_keširanog_frejma:
            self.gif.seek(indeks)
            rgba = self.gif.convert("RGBA")
            pozadina = PILImage.new("RGBA", rgba.size, (0, 0, 0, 255))
            pozadina.alpha_composite(rgba)
            self.keširani_frejm = np.asarray(pozadina.convert("RGB"))
            self.indeks_keširanog_frejma = indeks
        if self.keširani_frejm is None:
            raise RuntimeError(f"GIF nije uspeo da dekodira frejm: {self.gif.filename}")
        return self.keširani_frejm

    def close(self) -> None:
        self.gif.close()
        super().close()


def pripremi_gif_klip(putanja: Path, trajanje: float) -> AnimatedGifClip:
    """Ponavlja animaciju do kraja scene uz ograničenu upotrebu memorije."""
    klip = AnimatedGifClip(putanja, trajanje)
    klip = klip.resize(height=renderer.VIDEO_SIZE[1])
    klip = klip.on_color(
        size=renderer.VIDEO_SIZE, color=(0, 0, 0), pos=("center", "center")
    )

    ciljni_zoom = min(
        1.16,
        1.0
        + (renderer.KEN_BURNS_MAX_ZOOM - 1.0)
        * (0.7 + 0.03 * trajanje),
    )

    def zumiraj(get_frame, vreme: float) -> np.ndarray:
        skala = 1 + (ciljni_zoom - 1) * min(vreme / max(trajanje, 0.01), 1)
        kadar_u_vremenu = get_frame(vreme)
        sirina, visina = kadar_u_vremenu.shape[1], kadar_u_vremenu.shape[0]
        nova_sirina, nova_visina = round(sirina * skala), round(visina * skala)
        slika = PILImage.fromarray(kadar_u_vremenu).resize(
            (nova_sirina, nova_visina), resample=PILImage.Resampling.LANCZOS
        )
        levo = (nova_sirina - sirina) // 2
        gore = (nova_visina - visina) // 2
        return np.asarray(slika.crop((levo, gore, levo + sirina, gore + visina)))

    return klip.fl(lambda gf, t: zumiraj(gf, t), apply_to=[])


def napravi_gif_klipove_iz_plana(
    plan: list[dict], gifs: list[Path], ukupno_trajanje: float
) -> tuple[CompositeVideoClip, list[AnimatedGifClip]]:
    scene_podaci: list[tuple[Path, float]] = []
    gif_klipovi: list[AnimatedGifClip] = []

    for i, scena in enumerate(plan):
        putanja = renderer.nadji_sliku_po_imenu(gifs, scena["naziv"])
        if putanja is None:
            dostupni = ", ".join(p.name for p in gifs)
            raise FileNotFoundError(
                f"Plan traži '{scena['naziv']}', ali nema odgovarajućeg GIF-a "
                f"u gifs/. Dostupno: {dostupni}"
            )
        kraj = (
            plan[i + 1]["start"]
            if i + 1 < len(plan)
            else ukupno_trajanje
        )
        scene_podaci.append((putanja, max(kraj - scena["start"], 0.1)))

    prelazi = [
        min(
            renderer.IMAGE_TRANSITION_DURATION,
            scene_podaci[i][1] / 2,
            scene_podaci[i + 1][1] / 2,
        )
        for i in range(len(scene_podaci) - 1)
    ]

    klipovi: list[VideoClip] = []
    start_klipa = 0.0
    for i, (putanja, trajanje) in enumerate(scene_podaci):
        fade_in = prelazi[i - 1] if i > 0 else 0
        fade_out = prelazi[i] if i < len(prelazi) else 0
        klip = pripremi_gif_klip(putanja, trajanje + fade_out)
        gif_klipovi.append(klip)
        if fade_in:
            klip = klip.fx(crossfadein, fade_in)
        klip = klip.set_start(start_klipa)
        klipovi.append(klip)
        print(
            f"  {putanja.name}: {start_klipa:.1f}s → "
            f"{start_klipa + trajanje:.1f}s ({trajanje:.1f}s)"
            + (f", crossfade {fade_in:.2f}s" if fade_in else "")
        )
        start_klipa += trajanje

    baza = CompositeVideoClip(klipovi, size=renderer.VIDEO_SIZE).set_duration(
        start_klipa
    )
    return baza, gif_klipovi


def napravi_video_iz_gifova(ime_projekta: str) -> None:
    projekat = renderer.nadji_projekat(ime_projekta)
    transcript = renderer.nadji_transcript(projekat)
    wav = renderer.nadji_wav(projekat)
    gifs = lista_gifova(projekat)
    plan = ucitaj_gif_plan(projekat)
    izlaz = projekat / "gotov_video_gif.mp4"
    naslov = renderer.naslov_projekta(projekat)

    print(f"Projekat:   {projekat}", flush=True)
    print(f"Transcript: {transcript.name}", flush=True)
    print(f"Audio:      {wav.name}", flush=True)
    print(f"Plan:       plan_gif.md ({len(plan)} scena)", flush=True)
    print(f"GIF-ovi:    {len(gifs)}", flush=True)

    print("1. Učitavam audio...", flush=True)
    audio_klip = AudioFileClip(str(wav))
    ukupno_trajanje = audio_klip.duration
    print(f"   Trajanje audija: {ukupno_trajanje:.1f}s")

    print("2. Sastavljam GIF scene...", flush=True)
    baza, gif_klipovi = napravi_gif_klipove_iz_plana(
        plan, gifs, ukupno_trajanje
    )
    caption_klipovi = renderer.napravi_whisper_captions(wav, projekat, transcript)

    print("4. Dodajem naslov...", flush=True)
    title_clip = TextClip(
        naslov, fontsize=60, color="white", font=renderer.FONT, bg_color="black"
    )
    title_clip = title_clip.set_position(("center", renderer.TITLE_Y)).set_duration(
        min(5.0, ukupno_trajanje)
    )

    slojevi = [baza, *caption_klipovi, title_clip]
    finalni_video = CompositeVideoClip(slojevi, size=renderer.VIDEO_SIZE)
    finalni_video = finalni_video.set_audio(audio_klip)
    finalni_video = finalni_video.set_duration(ukupno_trajanje)

    print("5. Renderujem video iz GIF-ova...", flush=True)
    try:
        finalni_video.write_videofile(
            str(izlaz),
            fps=24,
            codec="libx264",
            audio_codec="aac",
            logger=renderer.ConsoleProgressLogger(),
        )
    finally:
        for klip in gif_klipovi:
            klip.close()
        audio_klip.close()
    print(f"\nUspešno! Video: {izlaz}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generiši video projekta iz projects/<ime>/gifs/"
    )
    parser.add_argument("projekat", help="Ime foldera u projects/")
    args = parser.parse_args()
    napravi_video_iz_gifova(args.projekat)


if __name__ == "__main__":
    main()
