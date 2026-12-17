# Desktop + phone screenshots and render checks for every page in out/.
# Uses Python Playwright with the system Google Chrome (the kit's shots.sh needs Node playwright, which is not installed).
import asyncio, glob, json, os, sys
from playwright.async_api import async_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8792"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTD = os.path.join(ROOT, "qa", "shots")
os.makedirs(OUTD, exist_ok=True)

pages = []
for f in sorted(glob.glob(os.path.join(ROOT, "out", "**", "*.html"), recursive=True)):
    p = f[len(os.path.join(ROOT, "out")):]
    if p.endswith("index.html"):
        p = p[:-10]
    pages.append(p)

JS = """() => {
  const de = document.documentElement;
  const imgs = [...document.images].map(i => ({src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0, nw: i.naturalWidth, nh: i.naturalHeight, alt: i.getAttribute('alt')}));
  return {scrollW: de.scrollWidth, clientW: de.clientWidth, imgs, h1: document.querySelectorAll('h1').length,
          title: document.title, canon: (document.querySelector('link[rel=canonical]')||{}).href || null};
}"""

async def main():
    report = []
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
        for path in pages:
            name = "404" if path == "/404.html" else ("home" if path == "/" else path.strip("/").replace("/", "-"))
            for label, vp, mobile in (("desktop", {"width": 1366, "height": 850}, False), ("mobile", {"width": 390, "height": 844}, True)):
                ctx = await b.new_context(viewport=vp, is_mobile=mobile, device_scale_factor=1)
                pg = await ctx.new_page()
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                resp = await pg.goto(BASE + path, wait_until="networkidle")
                await pg.evaluate("() => Promise.all([...document.images].map(i => { i.loading='eager'; return i.decode().catch(()=>{}); }))")
                await pg.wait_for_timeout(300)
                info = await pg.evaluate(JS)
                await pg.screenshot(path=os.path.join(OUTD, f"{name}-{label}-fold.png"))
                await pg.screenshot(path=os.path.join(OUTD, f"{name}-{label}-full.png"), full_page=True)
                if mobile:
                    btn = pg.locator("button[aria-controls], .nav-toggle, button.menu-toggle").first
                    try:
                        if await btn.count():
                            await btn.click()
                            await pg.wait_for_timeout(300)
                            await pg.screenshot(path=os.path.join(OUTD, f"{name}-mobile-menu.png"))
                    except Exception as e:
                        errs.append("menu: " + str(e))
                broken = [i["src"] for i in info["imgs"] if not i["ok"]]
                report.append({"page": path, "view": label, "status": resp.status if resp else None,
                               "hscroll": info["scrollW"] > info["clientW"], "scrollW": info["scrollW"], "clientW": info["clientW"],
                               "images": len(info["imgs"]), "broken_images": broken, "h1": info["h1"], "canonical": info["canon"], "js_errors": errs})
                await ctx.close()
        await b.close()
    json.dump(report, open(os.path.join(ROOT, "qa", "render-check.json"), "w"), indent=1)
    bad = [r for r in report if r["status"] != 200 or r["hscroll"] or r["broken_images"] or r["h1"] != 1 or r["js_errors"]]
    print(f"renders: {len(report)}  problems: {len(bad)}")
    for r in bad:
        print(json.dumps(r))

asyncio.run(main())
