#!/usr/bin/env python3
"""Renders the store graphics from the real popup code with sample figures (macOS + Google Chrome).

    python3 dev/store-assets.py <output folder>

Writes screenshots 1, 2, 3, 5 and both promo images as JPEG. Screenshot 4 and
the store icon are not built here. dev/ is not part of the extension: package
with `git archive --format=zip -o ../cursor-usage-badge-vX.Y.Z.zip HEAD`,
which leaves it out (see .gitattributes).
"""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

ext = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dest = os.path.abspath(sys.argv[1])
os.makedirs(dest, exist_ok=True)
work = tempfile.TemporaryDirectory()
out = work.name + "/build"
os.makedirs(out, exist_ok=True)
if not os.path.exists(out + "/fonts"):
    shutil.copytree(ext + "/fonts", out + "/fonts")
shutil.copy(ext + "/popup.js", out + "/popup.js")

DAY = 86400000
STATES = {
    "unified": {
        "mode": "unified",
        "pools": {"weekly": {"utilization": 64, "label": "Weekly included", "products": [
            {"label": "Grok Build", "pct": 51}, {"label": "Grok Bot", "pct": 8},
            {"label": "Bugbot", "pct": 4}, {"label": "Grok", "pct": 1}]},
            "cursorModels": None, "otherModels": None},
        "onDemand": {"enabled": True, "status": "on", "usedUsd": 12.4, "limitUsd": 50, "remainingUsd": 37.6,
                     "utilization": 24.8, "overLimit": False, "inUse": False, "resetsAtIn": 17 * DAY,
                     "creditBalanceUsd": None},
        "subscriptionTier": None, "cycleIn": 4 * DAY + 3600000 * 5,
    },
    "legacy": {
        "mode": "legacy",
        "pools": {"weekly": None, "cursorModels": {"utilization": 60, "label": "First-party models"},
                  "otherModels": {"utilization": 28, "label": "Other Models"}},
        "onDemand": {"enabled": True, "status": "on", "usedUsd": 1.2, "limitUsd": 5, "remainingUsd": 3.8,
                     "utilization": 24, "overLimit": False, "inUse": False, "resetsAt": None,
                     "creditBalanceUsd": None},
        "subscriptionTier": "pro", "cycleIn": 17 * DAY,
    },
}
stub = """<script>
const ALL=%s;const S=ALL[(location.hash||'#unified').slice(1)]||ALL.unified;
S.lastUpdated=Date.now();S.billingCycleEnd=Date.now()+S.cycleIn;
if(S.onDemand.resetsAtIn)S.onDemand.resetsAt=Date.now()+S.onDemand.resetsAtIn;
window.chrome={runtime:{sendMessage:(m,cb)=>cb(S),lastError:null},storage:{onChanged:{addListener(){}},local:{get(){}}},tabs:{create(){}}};
</script>""" % json.dumps(STATES)
popup = open(ext + "/popup.html").read().replace('<script src="popup.js"></script>', stub + '<script src="popup.js"></script>')
open(out + "/popup.html", "w").write(popup)

NAME = "Grok Build Usage Tracker & Badge"


def icon(size, pct):
    r = 38
    c = 2 * 3.14159265 * r
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 100 100">
<circle cx="50" cy="50" r="48" fill="#0A0A0A"/>
<circle cx="50" cy="50" r="{r}" fill="none" stroke="#2A2A2A" stroke-width="10"/>
<circle cx="50" cy="50" r="{r}" fill="none" stroke="#FF6308" stroke-width="10" stroke-linecap="round"
 stroke-dasharray="{c * pct / 100:.1f} {c:.1f}" transform="rotate(-90 50 50)"/>
<polygon points="50,30 67.3,40 67.3,60 50,70 32.7,60 32.7,40" fill="#F0F0FA" stroke="#F0F0FA" stroke-width="5" stroke-linejoin="round"/>
</svg>"""


BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:"JBM";src:url(fonts/JetBrainsMono-Regular.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(w)dpx;height:%(h)dpx;overflow:hidden}
body{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:#fff;position:relative;
 background:radial-gradient(ellipse 55%% 70%% at 28%% 50%%,rgba(120,40,8,.38),transparent 70%%),
 radial-gradient(ellipse 45%% 60%% at 88%% 30%%,rgba(1,87,155,.16),transparent 70%%),#0A0A0A}
.left{position:absolute;left:72px;top:0;width:600px}
h1{font-size:52px;line-height:1.02;font-weight:700;letter-spacing:-.01em}
.sub{font-size:18px;line-height:1.2;color:#8f8f8f;margin-top:40px;max-width:400px}
.mono{font-family:"JBM",monospace}
.orange{color:#FF6308}
.brand{display:flex;align-items:center;gap:18px;font-size:26px;font-weight:700}
ul.b{list-style:none;margin-top:56px}
ul.b li{font-size:17px;margin-bottom:22px;display:flex;align-items:center;gap:12px}
ul.b li:before{content:"";width:12px;height:12px;border-radius:50%%;background:#FF6308;flex:none}
.popwrap{position:absolute;left:762px;width:462px;box-shadow:6px 8px 0 rgba(0,0,0,.45)}
iframe{border:0;width:300px;transform:scale(1.54);transform-origin:0 0;display:block;background:#0A0A0A}
.stat{margin-top:34px}.stat .n{font-family:"JBM",monospace;font-size:60px;line-height:1}
.stat .l{font-size:19px;margin-top:8px}
.row{display:flex;gap:56px;margin-top:70px}
.item{display:flex;gap:56px;margin-top:44px}.item .k{font-family:"JBM",monospace;color:#FF6308;font-size:24px;width:32px}
.item h3{font-size:24px}.item p{font-size:16px;color:#8f8f8f;margin-top:12px}
%(css)s
</style></head><body>%(body)s</body></html>"""


def pop(state, h, top):
    return f'<div class="popwrap" style="top:{top}px;height:{int(h * 1.54)}px"><iframe src="popup.html#{state}" height="{h}"></iframe></div>'


def page(name, body, w=1280, h=800, css=""):
    open(f"{out}/{name}.html", "w").write(BASE % {"w": w, "h": h, "css": css, "body": body})


UNI_H, LEG_H = 482, 468
page("screenshot-1", f"""<div class="left" style="top:88px">
<div class="brand">{icon(62, 64)}<span>{NAME.replace('&', '&amp;')}</span></div>
<h1 style="margin-top:52px">Never hit a limit<br>by surprise.</h1>
<p class="sub">Your weekly X Subscription pool and additional usage — live in your toolbar.</p>
<ul class="b"><li>Weekly included pool at a glance</li><li>Split across Grok Build, Grok Bot, Bugbot and Grok</li>
<li>Additional usage spend vs. your monthly limit</li></ul></div>{pop('unified', UNI_H, 29)}""")

page("screenshot-2", f"""<div class="left" style="top:104px">
<h1>One weekly pool.<br>One badge.</h1>
<p class="sub">Grok Build and Grok share one weekly allowance. See the total in your toolbar, and click for who used it.</p>
<div class="row"><div class="stat"><div class="n orange">64%</div><div class="l">Weekly pool used</div></div></div>
<div class="row" style="margin-top:34px"><div class="stat"><div class="n">51%</div><div class="l">Grok Build</div></div>
<div class="stat"><div class="n">8%</div><div class="l">Grok Bot</div></div>
<div class="stat"><div class="n">4%</div><div class="l">Bugbot</div></div></div></div>{pop('unified', UNI_H, 29)}""")

page("screenshot-3", f"""<div class="left" style="top:124px">
<h1>Legacy plans,<br>still covered.</h1>
<p class="sub">On a legacy Pro, Pro+, Ultra or Teams plan? You still get both monthly pools and on-demand spend. The plan type is detected automatically.</p>
<ul class="b"><li>First-party models &amp; Other Models pools</li><li>On-demand spend vs. monthly limit</li>
<li>Billing-cycle countdown</li></ul></div>{pop('legacy', LEG_H, 40)}""")

page("screenshot-5", f"""<div class="left" style="top:104px">
<h1 style="font-size:44px">Stays in your browser.</h1>
<p class="sub" style="margin-top:28px;max-width:520px">Reads the same dashboards you already use, with your existing session. No third-party servers. No analytics. No tracking.</p>
<div class="item" style="margin-top:60px"><div class="k">01</div><div><h3>Local only</h3><p>State lives in chrome.storage on your machine.</p></div></div>
<div class="item"><div class="k">02</div><div><h3>Your session</h3><p>Same login as grok.com and cursor.com. No token pasting.</p></div></div>
<div class="item"><div class="k">03</div><div><h3>Open source</h3><p>MIT on GitHub · zealot-network/cursor-usage-badge</p></div></div>
</div>{pop('unified', UNI_H, 29)}""")

page("promo-marquee", f"""<div style="position:absolute;left:105px;top:145px">{icon(270, 64)}</div>
<div style="position:absolute;left:480px;top:150px;width:800px">
<div class="mono orange" style="font-size:16px;letter-spacing:.08em">GROK BUILD USAGE TRACKER &amp; BADGE</div>
<h1 style="font-size:66px;margin-top:36px">Never hit a limit<br>by surprise.</h1>
<p style="font-size:21px;line-height:1.2;color:#a8a8a8;margin-top:52px;max-width:600px">Weekly X Subscription pool, legacy monthly pools, and additional usage — live in your Chrome toolbar.</p></div>
<div class="mono" style="position:absolute;left:480px;bottom:42px;font-size:12px;color:#8f8f8f;letter-spacing:.06em">UNOFFICIAL — NOT AFFILIATED WITH GROK, CURSOR, ANYSPHERE OR SPACEXSI</div>""",
     w=1400, h=560)

page("promo-small", f"""<div style="position:absolute;left:30px;top:80px">{icon(120, 64)}</div>
<div style="position:absolute;left:170px;top:90px;width:260px">
<div class="mono orange" style="font-size:11px;letter-spacing:.08em">GROK BUILD USAGE TRACKER</div>
<h1 style="font-size:25px;line-height:1.1;margin-top:16px">Never hit a<br>limit by surprise.</h1>
<p style="font-size:12px;color:#a8a8a8;margin-top:30px">Weekly pool &amp; spend at a glance</p></div>
<div class="mono" style="position:absolute;left:0;width:440px;bottom:14px;text-align:center;font-size:8px;color:#8f8f8f;letter-spacing:.04em">UNOFFICIAL — NOT AFFILIATED WITH GROK, CURSOR, ANYSPHERE OR SPACEXSI</div>""",
     w=440, h=280)

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SIZES = {"screenshot-1": (1280, 800), "screenshot-2": (1280, 800), "screenshot-3": (1280, 800),
         "screenshot-5": (1280, 800), "promo-small": (440, 280), "promo-marquee": (1400, 560)}


def render(name):
    w, h = SIZES[name]
    png, jpg = f"{out}/{name}.png", f"{dest}/{name}-{w}x{h}.jpg"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                    f"--user-data-dir={work.name}/profile-{name}", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", "--virtual-time-budget=3000", f"--screenshot={png}",
                    f"file://{out}/{name}.html"], check=True, capture_output=True, timeout=60)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "92", png, "--out", jpg],
                   check=True, capture_output=True)
    return jpg


with ThreadPoolExecutor(3) as pool:
    for path in pool.map(render, SIZES):
        print(path)

