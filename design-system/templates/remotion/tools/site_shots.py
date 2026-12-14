# Screens from our own public site for reel slabs. Any element with a banned word is checked by eye afterwards.
from playwright.sync_api import sync_playwright
PAGES = {"d2c": ("/services/d2c-tech", 0), "web": ("/services/premium-websites", 0), "services": ("/services", 520),
         "auto": ("/automations", 560), "process": ("/process", 520), "guides": ("/guides", 420), "home": ("/", 1150), "ai": ("/services/ai-agents-automation", 0)}
HIDE = "*{transition:none!important;animation:none!important} "
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    pg = b.new_page(viewport={"width": 1180, "height": 760}, device_scale_factor=2, reduced_motion="reduce")
    for name, (path, y) in PAGES.items():
        r = pg.goto("https://reflect-o.studio" + path, wait_until="networkidle")
        pg.add_style_tag(content=HIDE)
        pg.evaluate("async()=>{for(let i=0;i<14;i++){scrollBy(0,500);await new Promise(r=>setTimeout(r,120))}scrollTo(0,0)}")
        pg.evaluate("(y)=>{scrollTo(0,y); for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e); if(s.position==='fixed') e.style.display='none'}}", y)
        pg.wait_for_timeout(900)
        pg.screenshot(path=name + ".png")
        print(name, r.status)
    b.close()
