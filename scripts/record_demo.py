"""Record a scripted walkthrough of the dashboard (replay mode) as a video.

Drives the built page (docs/index.html) with Playwright, shows a cursor and click
ripples, and writes a WebM. Convert it to a GIF with ffmpeg (command in README.md, "See it run").

    python scripts/record_demo.py --out /tmp/demo-raw

Needs: pip install playwright && playwright install chromium
"""

from __future__ import annotations

import argparse
import functools
import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
# A tall, wide viewport so the whole Network page is visible at once, with no scrolling.
VIEWPORT = {"width": 1440, "height": 1680}

CURSOR_JS = """
(() => {
  const css = `
  #__cur{position:fixed;z-index:2147483647;width:22px;height:22px;margin:-3px 0 0 -3px;pointer-events:none;
    left:-50px;top:-50px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.35));transition:transform .08s}
  #__cur.down{transform:scale(.82)}
  .__rip{position:fixed;z-index:2147483646;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;
    border:3px solid #e8590c;pointer-events:none;animation:__rip .55s ease-out forwards}
  @keyframes __rip{to{transform:scale(3.2);opacity:0}}`;
  const add = () => {
    const s = document.createElement('style'); s.textContent = css; document.head.appendChild(s);
    const c = document.createElement('div'); c.id = '__cur';
    c.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22"><path d="M3 2l7.5 19 2.7-7.8L21 10.5z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>';
    document.body.appendChild(c);
    addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
    addEventListener('mousedown', e => {
      c.classList.add('down');
      const r = document.createElement('div'); r.className = '__rip';
      r.style.left = e.clientX + 'px'; r.style.top = e.clientY + 'px';
      document.body.appendChild(r); setTimeout(() => r.remove(), 700);
    }, true);
    addEventListener('mouseup', () => c.classList.remove('down'), true);
  };
  if (document.body) add(); else addEventListener('DOMContentLoaded', add);
})();
"""


def serve(directory: Path) -> tuple[socketserver.TCPServer, int]:
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args: object, **kwargs: object) -> None:
            pass

    handler = functools.partial(Quiet, directory=str(directory))
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1]


def glide(page: Page, selector: str, *, steps: int = 28, text: str | None = None) -> None:
    loc = page.locator(selector)
    if text:
        loc = loc.filter(has_text=text)
    box = loc.first.bounding_box()
    assert box, f"not visible: {selector} {text or ''}"
    page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2, steps=steps)


def click(page: Page, selector: str, *, text: str | None = None, pause: int = 1700) -> None:
    glide(page, selector, text=text)
    page.wait_for_timeout(180)
    page.mouse.down()
    page.wait_for_timeout(70)
    page.mouse.up()
    page.wait_for_timeout(pause)


def script(page: Page) -> None:
    page.wait_for_timeout(1800)  # opening shot: whole dashboard, replay mode
    page.mouse.move(720, 840, steps=1)

    # 1. Step through time with the slider buttons, then play.
    for _ in range(3):
        click(page, "#prev", pause=650)
    click(page, "#play", pause=4200)  # plays forward
    click(page, "#play", pause=900)  # pause

    # 2. Look at different sites from the triage queue.
    for name, pause in [("Waccamaw", 2000), ("Woodall", 2000), ("Nueces", 2300), ("Middle Fork", 1900)]:
        click(page, ".qrow", text=name, pause=pause)

    # 3. Change the miss : false-alarm cost ratio and watch the queue re-rank.
    click(page, '#ratio button[data-r="30"]', pause=1800)
    click(page, '#ratio button[data-r="3"]', pause=1800)
    click(page, '#ratio button[data-r="10"]', pause=1200)

    # 4. Filter by status.
    click(page, '.kpi[data-k="risk"]', pause=1800)
    click(page, '.kpi[data-k="check"]', pause=1800)
    click(page, '.kpi[data-k="check"]', pause=1000)  # toggle the filter off

    # 5. Dark theme.
    click(page, "#theme", pause=2200)
    click(page, ".qrow", text="Sugar Creek", pause=1800)
    click(page, "#theme", pause=1200)

    # 6. Evidence tab, with a gentle scroll to the bottom.
    click(page, "#tab-evidence", pause=1800)
    page.mouse.move(720, 900, steps=10)
    for _ in range(14):
        page.mouse.wheel(0, 40)
        page.wait_for_timeout(70)
    page.wait_for_timeout(1500)
    for _ in range(14):
        page.mouse.wheel(0, -40)
        page.wait_for_timeout(40)
    click(page, "#tab-network", pause=2200)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/demo-raw", help="directory for the raw WebM")
    ap.add_argument("--site", default=str(ROOT / "docs"), help="built dashboard directory")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    srv, port = serve(Path(args.site))
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(
            viewport=VIEWPORT, record_video_dir=str(out), record_video_size=VIEWPORT, reduced_motion="no-preference"
        )
        ctx.add_init_script(CURSOR_JS)
        page = ctx.new_page()
        page.goto(f"http://127.0.0.1:{port}/")
        page.wait_for_selector(".qrow")
        script(page)
        video = page.video
        ctx.close()  # flushes the video
        print("video:", video.path() if video else "none")
        browser.close()
    srv.shutdown()


if __name__ == "__main__":
    main()
