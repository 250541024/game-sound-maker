"""Ses listesinden (JSON) tek dosyalık, iki dilli HTML dinleme sayfası yapar.
Makes a single-file listening page in two languages from a sound list (JSON).

Kullanım (proje klasöründe) / Usage (in the project folder): python scripts/page.py listeler/ad.json
Sonuç / Result: yerel/dinle/ad.html, kesilen sesler / the cut sounds: yerel/dinle/ad/
"""

import base64
import json
import sys
from html import escape
from pathlib import Path

import numpy as np

from check import brightness, find_problems, is_clipped
from clip import load_any, make_variants
from loudness import loudness
from wav import RATE, write_wav

GAP = np.zeros(int(0.4 * RATE))  # haller arasındaki sessizlik / silence between variants

PAGE = """<!DOCTYPE html>
<html lang="tr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title></title>
<style>
  :root {{ color-scheme: light dark; --line: light-dark(#d5d5d0, #44443f);
          --soft: light-dark(#5c5c57, #b0b0a8); --on: light-dark(#1d5c46, #8fd6b8); }}
  body {{ font: 16px/1.5 system-ui, sans-serif; max-width: 760px; margin: 0 auto; padding: 24px 16px 96px; }}
  html[lang=tr] [lang=en], html[lang=en] [lang=tr] {{ display: none; }}
  #lang {{ float: right; }}
  h1 {{ font-size: 1.5rem; }} h2 {{ font-size: 1.2rem; margin: 40px 0 4px; }}
  p {{ margin: 4px 0 12px; color: var(--soft); }}
  article {{ border-top: 1px solid var(--line); padding: 14px 0; }}
  .top {{ display: flex; flex-wrap: wrap; gap: 6px 12px; align-items: center; }}
  .top strong {{ flex: 1 1 200px; }}
  small {{ color: var(--soft); display: block; margin: 6px 0; }}
  button, label, textarea {{ font: inherit; }}
  button {{ padding: 6px 14px; min-width: 92px; cursor: pointer; }}
  button.playing {{ outline: 2px solid var(--on); }}
  label {{ cursor: pointer; padding: 4px 0; }}
  textarea {{ width: 100%; box-sizing: border-box; min-height: 2.4em; }}
  footer {{ position: fixed; inset: auto 0 0; padding: 12px 16px; background: Canvas;
           border-top: 1px solid var(--line); text-align: center; }}
</style>
<button id="lang"><span lang="tr">English</span><span lang="en">Türkçe</span></button>
<h1>{title}</h1>
<p><span lang="tr">Kulaklıkla dinle. Her ses için kararını işaretle, istersen nedenini yaz.
En alttaki düğme kararlarını kopyalar, onu sohbete yapıştır.</span>
<span lang="en">Listen with headphones. Mark your decision for each sound and write why if you like.
The button at the bottom copies your decisions, paste them into the chat.</span></p>
{groups}
<footer><button id="copy"><span lang="tr">Kararlarımı kopyala</span><span lang="en">Copy my decisions</span></button> <span id="status" role="status"></span>
<textarea id="manual" rows="4" aria-label="Kararların / Your decisions" hidden></textarea></footer>
<script>
const both = (tr, en) => `<span lang="tr">${{tr}}</span><span lang="en">${{en}}</span>`;
const read = (element, lang) => element.querySelector(`[lang=${{lang}}]`).textContent;
const root = document.documentElement, title = document.querySelector("h1");
const PLAY = both("▶ Dinle", "▶ Play"), STOP = both("■ Durdur", "■ Stop");

function setLang(lang) {{
  root.lang = lang;
  document.title = read(title, lang);
  for (const note of document.querySelectorAll("article textarea"))
    note.placeholder = lang === "tr" ? "Not: neyi iyi, neyi kötü?" : "Note: what is good, what is bad?";
}}
setLang(localStorage.getItem("dinle-dil") || (navigator.language.startsWith("tr") ? "tr" : "en"));
document.getElementById("lang").onclick = () => {{
  setLang(root.lang === "tr" ? "en" : "tr");
  localStorage.setItem("dinle-dil", root.lang);
}};

const key = "dinle:" + read(title, "tr");  // dil değişse de aynı kayıt / same record in both languages
const saved = JSON.parse(localStorage.getItem(key) || "{{}}");
const items = [...document.querySelectorAll("article")];
let current = null;

function stop() {{
  if (!current) return;
  current.audio.pause();
  current.button.innerHTML = PLAY;
  current.button.classList.remove("playing");
  current = null;
}}

for (const item of items) {{
  const button = item.querySelector("button"), audio = item.querySelector("audio");
  const note = item.querySelector("textarea"), state = saved[item.id] || (saved[item.id] = {{}});
  button.onclick = () => {{
    const same = current && current.audio === audio;
    stop();
    if (same) return;
    current = {{ audio, button }};
    button.innerHTML = STOP;
    button.classList.add("playing");
    audio.currentTime = 0;
    audio.play();
  }};
  audio.onended = stop;
  note.value = state.note || "";
  for (const radio of item.querySelectorAll("input")) {{
    radio.checked = radio.value === state.verdict;
    radio.onchange = () => {{ state.verdict = radio.value; save(); }};
  }}
  note.oninput = () => {{ state.note = note.value; save(); }};
}}

function save() {{ localStorage.setItem(key, JSON.stringify(saved)); }}

document.getElementById("copy").onclick = async () => {{
  const lang = root.lang;
  const words = lang === "tr" ? {{ none: "karar yok" }}
    : {{ none: "no decision", beğendim: "liked", beğenmedim: "disliked" }};
  const lines = items.map(item => {{
    const {{ verdict, note }} = saved[item.id];
    const word = words[verdict || "none"] || verdict;
    return `${{item.id}} (${{read(item.querySelector(".name"), lang)}}): ${{word}}${{note ? " - " + note : ""}}`;
  }});
  const text = document.title + "\\n" + lines.join("\\n");
  const status = document.getElementById("status");
  try {{
    await navigator.clipboard.writeText(text);
    status.innerHTML = both("Kopyalandı, sohbete yapıştır.", "Copied, paste it into the chat.");
  }} catch {{
    const manual = document.getElementById("manual");
    manual.hidden = false;
    manual.value = text;
    manual.select();
    status.innerHTML = both("Kopyalanamadı. Aşağıdaki yazıyı Ctrl+C ile kopyala.",
                            "Could not copy. Copy the text below with Ctrl+C.");
  }}
}};
</script>
</html>
"""

ITEM = """<article id="{id}">
  <div class="top">
    <button><span lang="tr">▶ Dinle</span><span lang="en">▶ Play</span></button>
    <strong>{id}. <span class="name">{name}</span></strong>
    <label><input type="radio" name="{id}" value="beğendim">
      <span lang="tr">Beğendim</span><span lang="en">Like</span></label>
    <label><input type="radio" name="{id}" value="beğenmedim">
      <span lang="tr">Beğenmedim</span><span lang="en">Dislike</span></label>
  </div>
  <small>{facts}</small>
  <textarea rows="1" aria-label="{id}: not / note"></textarea>
  <audio src="data:audio/wav;base64,{audio}"></audio>
</article>"""


def both(text):
    """Yazıyı iki dilde HTML'e koyar, sayfa sadece seçilen dili gösterir.
    Puts the text into the HTML in both languages, the page shows only the chosen one.
    """
    return "".join(f'<span lang="{lang}">{escape(text[lang])}</span>' for lang in ("tr", "en"))


def build_page(sound_list, folder):
    """Listedeki sesleri folder içine keser, HTML metnini döndürür.
    Cuts the sounds of the list into folder, returns the HTML text.
    """
    folder.mkdir(parents=True, exist_ok=True)
    groups = []
    for group in sound_list["groups"]:
        parts = [f"<h2>{both(group['name'])}</h2>\n<p>{both(group['question'])}</p>"]
        for item in group["items"]:
            variants, reached = make_variants(item, group["loudness"])
            samples = np.concatenate([part for sound in variants for part in (sound, GAP)][:-1])
            path = folder / f"{item['id']}.wav"
            write_wav(path, samples)

            seconds, hz, lufs = len(samples) / RATE, brightness(samples), loudness(samples)
            warnings = []
            if not reached:
                warnings.append({"tr": "diğerlerinden kısık: sınıra takıldı",
                                 "en": "quieter than the others: it hit the peak limit"})
            for problem in (problem for sound in variants for problem in find_problems(sound)):
                if problem not in warnings:
                    warnings.append(problem)
            # 48 kHz'e çevirmek düz tepeleri bozup patlamayı gizler, o yüzden asıl kayda da bak.
            # Converting to 48 kHz hides flat peaks, so check the original recording too.
            if any("file" in part and is_clipped(load_any(part["file"], part.get("channel") or 0, rate=None))
                   for part in item.get("parts", [item])):
                warnings.append({"tr": "asıl kayıtta patlama var", "en": "the original recording is clipped"})
            license = item["license"]  # "CC0" iki dilde de aynı / the same in both languages
            if isinstance(license, str):
                license = {"tr": license, "en": license}
            facts = {"tr": [f"{seconds:.2f} sn", f"parlaklık {hz:.0f} Hz", f"düzey {lufs:.1f} LUFS"],
                     "en": [f"{seconds:.2f} s", f"brightness {hz:.0f} Hz", f"loudness {lufs:.1f} LUFS"]}
            for lang, texts in facts.items():
                texts += [warning[lang] for warning in warnings] + [f"{item['author']}, {license[lang]}"]
                print(f"{item['id']} {item['name'][lang]}: {' | '.join(texts)}")

            parts.append(ITEM.format(id=escape(item["id"]), name=both(item["name"]),
                                     facts=both({lang: " · ".join(texts) for lang, texts in facts.items()}),
                                     audio=base64.b64encode(path.read_bytes()).decode()))
        groups.append("\n".join(parts))
    return PAGE.format(title=both(sound_list["title"]), groups="\n".join(groups))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    source = Path(sys.argv[1])
    folder = Path("yerel/dinle") / source.stem
    html = build_page(json.loads(source.read_text(encoding="utf-8")), folder)
    page = folder.with_suffix(".html")
    page.write_text(html, encoding="utf-8")
    print(f"\nSayfa hazır / Page ready: {page}")
