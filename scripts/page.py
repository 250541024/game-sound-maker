"""Ses listesinden (JSON) tek dosyalık HTML dinleme sayfası yapar.

Kullanım (proje klasöründe): python scripts/page.py listeler/ad.json
Sonuç: yerel/dinle/ad.html, kesilen sesler de yerel/dinle/ad/ içinde.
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

GAP = np.zeros(int(0.4 * RATE))  # haller arka arkaya çalarken aradaki sessizlik

PAGE = """<!DOCTYPE html>
<html lang="tr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ color-scheme: light dark; --line: light-dark(#d5d5d0, #44443f);
          --soft: light-dark(#5c5c57, #b0b0a8); --on: light-dark(#1d5c46, #8fd6b8); }}
  body {{ font: 16px/1.5 system-ui, sans-serif; max-width: 760px; margin: 0 auto; padding: 24px 16px 96px; }}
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
<h1>{title}</h1>
<p>Kulaklıkla dinle. Her ses için kararını işaretle, istersen nedenini yaz.
En alttaki düğme kararlarını kopyalar, onu sohbete yapıştır.</p>
{groups}
<footer><button id="copy">Kararlarımı kopyala</button> <span id="status" role="status"></span>
<textarea id="manual" rows="4" aria-label="Kararların" hidden></textarea></footer>
<script>
const key = "dinle:" + document.title;
const saved = JSON.parse(localStorage.getItem(key) || "{{}}");
const items = [...document.querySelectorAll("article")];
let current = null;

function stop() {{
  if (!current) return;
  current.audio.pause();
  current.button.textContent = "▶ Dinle";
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
    button.textContent = "■ Durdur";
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
  const lines = items.map(item => {{
    const {{ verdict, note }} = saved[item.id];
    return `${{item.id}} (${{item.dataset.name}}): ${{verdict || "karar yok"}}${{note ? " - " + note : ""}}`;
  }});
  const text = document.title + "\\n" + lines.join("\\n");
  const status = document.getElementById("status");
  try {{
    await navigator.clipboard.writeText(text);
    status.textContent = "Kopyalandı, sohbete yapıştır.";
  }} catch {{
    const manual = document.getElementById("manual");
    manual.hidden = false;
    manual.value = text;
    manual.select();
    status.textContent = "Kopyalanamadı. Aşağıdaki yazıyı Ctrl+C ile kopyala.";
  }}
}};
</script>
</html>
"""

ITEM = """<article id="{id}" data-name="{name}">
  <div class="top">
    <button>▶ Dinle</button> <strong>{id}. {name}</strong>
    <label><input type="radio" name="{id}" value="beğendim"> Beğendim</label>
    <label><input type="radio" name="{id}" value="beğenmedim"> Beğenmedim</label>
  </div>
  <small>{facts}</small>
  <textarea rows="1" aria-label="{id} için not" placeholder="Not: neyi iyi, neyi kötü?"></textarea>
  <audio src="data:audio/wav;base64,{audio}"></audio>
</article>"""


def build_page(sound_list, folder):
    """Listedeki sesleri folder içine keser, HTML metnini döndürür."""
    folder.mkdir(parents=True, exist_ok=True)
    groups = []
    for group in sound_list["groups"]:
        parts = [f"<h2>{escape(group['name'])}</h2>\n<p>{escape(group['question'])}</p>"]
        for item in group["items"]:
            variants, reached = make_variants(item, group["loudness"])
            samples = np.concatenate([part for sound in variants for part in (sound, GAP)][:-1])
            path = folder / f"{item['id']}.wav"
            write_wav(path, samples)

            facts = [f"{len(samples) / RATE:.2f} sn", f"parlaklık {brightness(samples):.0f} Hz",
                     f"düzey {loudness(samples):.1f} LUFS"]
            if not reached:
                facts.append("diğerlerinden kısık: sınıra takıldı")
            facts += sorted({problem for sound in variants for problem in find_problems(sound)})
            # 48 kHz'e çevirmek düz tepeleri bozup patlamayı gizler, o yüzden asıl kayda da bak.
            if any("file" in part and is_clipped(load_any(part["file"], part.get("channel") or 0, rate=None))
                   for part in item.get("parts", [item])):
                facts.append("asıl kayıtta patlama var")
            facts.append(f"{item['author']}, {item['license']}")
            print(f"{item['id']} {item['name']}: {' | '.join(facts)}")

            parts.append(ITEM.format(id=escape(item["id"]), name=escape(item["name"]),
                                     facts=escape(" · ".join(facts)),
                                     audio=base64.b64encode(path.read_bytes()).decode()))
        groups.append("\n".join(parts))
    return PAGE.format(title=escape(sound_list["title"]), groups="\n".join(groups))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    source = Path(sys.argv[1])
    folder = Path("yerel/dinle") / source.stem
    html = build_page(json.loads(source.read_text(encoding="utf-8")), folder)
    page = folder.with_suffix(".html")
    page.write_text(html, encoding="utf-8")
    print(f"\nSayfa hazır: {page}")
