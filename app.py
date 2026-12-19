#!/usr/bin/env python3
# BotDeploy - single file build
INDEX_HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Developer Monster - Bot Deployer</title>
<style>
:root{--bg:#070910;--card:rgba(20,24,45,.72);--line:rgba(120,140,255,.18);--txt:#e8ecff;--dim:#8e97b8;--acc:#7c5cff;--acc2:#22d3ee;--ok:#34d399;--bad:#f87171;--warn:#fbbf24}
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--txt);min-height:100vh}
body:before{content:"";position:fixed;inset:0;background:
radial-gradient(900px 500px at 12% -10%,rgba(124,92,255,.30),transparent 60%),
radial-gradient(700px 500px at 95% 5%,rgba(34,211,238,.18),transparent 55%),
radial-gradient(800px 600px at 50% 110%,rgba(124,92,255,.16),transparent 60%);pointer-events:none;z-index:0}
.wrap{position:relative;z-index:1;max-width:980px;margin:0 auto;padding:26px 18px 60px}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:22px}
.brand{display:flex;align-items:center;gap:12px}
.logo{width:46px;height:46px;border-radius:14px;background:linear-gradient(145deg,#7c5cff,#22d3ee);display:flex;align-items:center;justify-content:center;font-size:22px;box-shadow:0 10px 30px rgba(124,92,255,.35)}
h1{font-size:20px;margin:0;letter-spacing:.2px}
.sub{color:var(--dim);font-size:12.5px;margin-top:3px}
.pill{font-size:12px;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--dim);white-space:nowrap}
.pill b{color:var(--ok)}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px;backdrop-filter:blur(14px);box-shadow:0 18px 50px rgba(0,0,0,.35);margin-bottom:18px}
.card h2{margin:0 0 4px;font-size:15px}
.hint{color:var(--dim);font-size:12.5px;margin:0 0 14px;line-height:1.5}
label{display:block;font-size:12px;color:var(--dim);margin:12px 0 6px;letter-spacing:.3px;text-transform:uppercase}
input[type=text],input[type=password]{width:100%;padding:13px 14px;border-radius:12px;border:1px solid var(--line);background:rgba(8,10,20,.7);color:var(--txt);font-size:14px;outline:none}
input:focus{border-color:var(--acc);box-shadow:0 0 0 3px rgba(124,92,255,.18)}
.drop{border:1.5px dashed rgba(124,140,255,.35);border-radius:14px;padding:22px;text-align:center;cursor:pointer;transition:.18s;background:rgba(10,12,24,.5)}
.drop:hover,.drop.on{border-color:var(--acc2);background:rgba(34,211,238,.07)}
.drop b{display:block;font-size:14px;margin-bottom:4px}
.drop span{color:var(--dim);font-size:12px}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
button{border:0;border-radius:12px;padding:12px 18px;font-size:14px;font-weight:600;cursor:pointer;transition:.15s;font-family:inherit}
.btn-main{background:linear-gradient(135deg,#7c5cff,#5b8cff);color:#fff;box-shadow:0 8px 24px rgba(124,92,255,.35)}
.btn-main:disabled{opacity:.55;cursor:not-allowed;box-shadow:none}
.btn-ghost{background:rgba(255,255,255,.06);color:var(--txt);border:1px solid var(--line)}
.btn-ghost:hover{background:rgba(255,255,255,.1)}
.btn-danger{background:rgba(248,113,113,.12);color:#ffb4b4;border:1px solid rgba(248,113,113,.3)}
.bot{border:1px solid var(--line);border-radius:16px;padding:14px;margin-top:12px;background:rgba(12,15,30,.6)}
.bot-head{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.dot{width:9px;height:9px;border-radius:50%;background:#555;box-shadow:0 0 0 3px rgba(255,255,255,.04)}
.dot.running{background:var(--ok);box-shadow:0 0 12px rgba(52,211,153,.8)}
.dot.restarting{background:var(--warn)}
.dot.error{background:var(--bad)}
.bname{font-weight:600;font-size:14.5px}
.bmeta{color:var(--dim);font-size:12px}
.bmeta code{color:#b9c3ea}
.acts{display:flex;gap:8px;margin-left:auto;flex-wrap:wrap}
.acts button{padding:8px 12px;font-size:12.5px}
pre{margin:12px 0 0;background:#05070f;border:1px solid var(--line);border-radius:12px;padding:12px;font-size:12px;line-height:1.5;color:#b7c2e8;max-height:260px;overflow:auto;white-space:pre-wrap;word-break:break-word;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.hidden{display:none}
.toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);background:#11162b;border:1px solid var(--line);color:var(--txt);padding:12px 16px;border-radius:12px;font-size:13.5px;opacity:0;transition:.25s;z-index:9}
.toast.show{opacity:1}
.empty{color:var(--dim);font-size:13px;text-align:center;padding:18px 0}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <div class="brand">
      <div class="logo">🤖</div>
      <div>
        <h1>Developer Monster</h1>
        <div class="sub">Upload a Python Telegram bot, give its token, it runs.</div>
      </div>
    </div>
    <div class="pill" id="server">server <b>online</b></div>
  </div>

  <div class="card">
    <h2>Deploy a bot</h2>
    <p class="hint">Pick your <b>.py</b> file and paste the token from @BotFather. The token is used only to run your bot and is never shown back or written to logs.</p>
    <div class="drop" id="drop">
      <b id="dropTitle">Tap to choose your .py file</b>
      <span id="dropSub">Python file only, up to 8 MB</span>
    </div>
    <input type="file" id="file" accept=".py" class="hidden">
    <label for="name">Bot name (optional)</label>
    <input type="text" id="name" placeholder="My first bot">
    <label for="token">Bot token</label>
    <input type="password" id="token" placeholder="123456789:AAH...BotFather token" autocomplete="off">
    <div class="row">
      <button class="btn-main" id="deploy">Deploy and start</button>
    </div>
  </div>

  <div class="card">
    <h2>Your bots</h2>
    <p class="hint" id="count">Nothing deployed yet.</p>
    <div id="list"></div>
  </div>
</div>
<div class="toast" id="toast"></div>
<script>
const $ = s => document.querySelector(s);
let file = null, timer = null;
function toast(msg, ms=3200){ const t=$('#toast'); t.textContent=msg; t.classList.add('show'); clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove('show'), ms); }
$('#drop').onclick = () => $('#file').click();
$('#file').onchange = e => {
  file = e.target.files[0] || null;
  if (file){ $('#dropTitle').textContent = file.name; $('#dropSub').textContent = Math.round(file.size/1024) + ' KB ready'; $('#drop').classList.add('on'); }
};
async function api(path, opts){ const r = await fetch(path, opts); const d = await r.json().catch(()=>({ok:false,error:'bad response'})); if(!r.ok) throw new Error(d.error || ('HTTP '+r.status)); return d; }
function fmtUp(s){ if(!s) return '-'; const h=Math.floor(s/3600), m=Math.floor(s%3600/60); return (h? h+'h ':'') + m + 'm'; }
function esc(s){ return (s||'').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }
async function load(){
  try{
    const d = await api('/api/bots');
    const list = $('#list');
    $('#count').textContent = d.bots.length ? d.bots.length + ' bot' + (d.bots.length>1?'s':'') + ' deployed.' : 'Nothing deployed yet.';
    if(!d.bots.length){ list.innerHTML = '<div class="empty">No bots yet. Upload a .py file above.</div>'; return; }
    list.innerHTML = d.bots.map(b => `
      <div class="bot" data-id="${b.id}">
        <div class="bot-head">
          <span class="dot ${esc(b.status)}"></span>
          <span class="bname">${esc(b.name)}</span>
          <span class="bmeta">${b.username ? '@'+esc(b.username)+' · ' : ''}${esc(b.status)}${b.status==='running'?' · up '+fmtUp(b.uptime):''}${b.restarts?' · restarts '+b.restarts:''}</span>
          <div class="acts">
            <button class="btn-ghost" data-a="start">Start</button>
            <button class="btn-ghost" data-a="restart">Restart</button>
            <button class="btn-ghost" data-a="stop">Stop</button>
            <button class="btn-danger" data-a="delete">Delete</button>
            <button class="btn-ghost" data-a="logs">Logs</button>
          </div>
        </div>
        <pre class="hidden" id="log-${b.id}">loading…</pre>
      </div>`).join('');
  }catch(e){ $('#server').innerHTML = 'server <b style="color:#f87171">unreachable</b>'; }
}
$('#list').addEventListener('click', async e => {
  const btn = e.target.closest('button[data-a]'); if(!btn) return;
  const id = btn.closest('.bot').dataset.id, a = btn.dataset.a;
  if(a === 'logs'){ const pre = $('#log-'+id); pre.classList.toggle('hidden'); if(!pre.classList.contains('hidden')) refreshLog(id, pre); return; }
  if(a === 'delete' && !confirm('Delete this bot and its code?')) return;
  btn.disabled = true;
  try{ await api('/api/bots/'+id+'/'+a, {method:'POST'}); toast(a === 'delete' ? 'Bot deleted' : 'Bot '+a+'ed'); }
  catch(err){ toast(err.message); }
  btn.disabled = false; load();
});
async function refreshLog(id, pre){ try{ const d = await api('/api/bots/'+id+'/logs?n=250'); pre.textContent = d.logs || '(no output yet)'; pre.scrollTop = pre.scrollHeight; }catch(e){} }
$('#deploy').onclick = async () => {
  const token = $('#token').value.trim(), name = $('#name').value.trim();
  if(!file) return toast('Choose your .py file first');
  if(!token) return toast('Paste the bot token');
  const fd = new FormData(); fd.append('file', file); fd.append('token', token); fd.append('name', name);
  const btn = $('#deploy'); btn.disabled = true; btn.textContent = 'Deploying…';
  let made=null; try{ const r = await api('/api/bots', {method:'POST', body: fd}); made = r.bot && r.bot.id; toast('Bot deployed and starting'); $('#token').value=''; file=null; $('#file').value=''; $('#dropTitle').textContent='Tap to choose your .py file'; $('#dropSub').textContent='Python file only, up to 8 MB'; $('#drop').classList.remove('on'); await load(); if(made){ const pre = $('#log-'+made); if(pre){ pre.classList.remove('hidden'); refreshLog(made, pre); } } }
  catch(err){ toast(err.message); }
  btn.disabled = false; btn.textContent = 'Deploy and start';
};
function refreshOpenLogs(){ document.querySelectorAll('pre[id^="log-"]').forEach(pre => { if(!pre.classList.contains('hidden')) refreshLog(pre.id.slice(4), pre); }); }
load(); timer = setInterval(() => { load(); refreshOpenLogs(); }, 8000);
</script>
</body>
</html>
"""

LOGIN_HTML = r"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Developer Monster</title><style>
body{margin:0;height:100vh;display:flex;align-items:center;justify-content:center;background:#070910;color:#e8ecff;font-family:-apple-system,"Segoe UI",Roboto,sans-serif}
.box{background:rgba(20,24,45,.8);border:1px solid rgba(120,140,255,.2);border-radius:18px;padding:28px;max-width:360px;text-align:center}
h1{font-size:18px;margin:0 0 8px}p{color:#8e97b8;font-size:13px;line-height:1.5;margin:0}
</style></head><body><div class="box"><h1>Developer Monster</h1><p>This panel opens from its private link. Ask for the link if you do not have it.</p></div></body></html>
"""

STARTED = None

"""Process manager for uploaded Telegram bots."""
import os, re, sys, json, time, uuid, shutil, signal, pathlib, datetime, threading, subprocess

APP_DIR = pathlib.Path(__file__).resolve().parent
DATA_DIR = pathlib.Path(os.environ.get("DATA_DIR") or (APP_DIR / "data"))
BOTS_DIR = DATA_DIR / "bots"
BOTS_DIR.mkdir(parents=True, exist_ok=True)
STATE = DATA_DIR / "bots.json"

TOKEN_RE = re.compile(r"\b(\d{6,12}):([A-Za-z0-9_-]{25,})\b")
TG_TOKEN_RE = re.compile(r"^\d{5,15}:[A-Za-z0-9_-]{25,}$")

DEPS = {
    "telegram": "python-telegram-bot", "telebot": "pyTelegramBotAPI",
    "aiogram": "aiogram", "discord": "discord.py", "dotenv": "python-dotenv",
    "bs4": "beautifulsoup4", "PIL": "pillow", "requests": "requests",
    "httpx": "httpx", "aiohttp": "aiohttp", "pytz": "pytz",
    "dateutil": "python-dateutil", "yaml": "pyyaml", "flask": "flask",
    "openai": "openai", "pydub": "pydub", "mutagen": "mutagen",
    "yt_dlp": "yt-dlp", "gtts": "gTTS", "wikipedia": "wikipedia",
    "googlesearch": "googlesearch-python", "psutil": "psutil",
}

def redact(text):
    return TOKEN_RE.sub(lambda m: m.group(1) + ":***" + m.group(2)[-4:], text)

def clock():
    return datetime.datetime.now().strftime("%H:%M:%S")

class Bot:
    def __init__(self, bid, meta):
        self.id = bid
        self.dir = BOTS_DIR / bid
        self.meta = meta
        self.proc = None
        self.desired = meta.get("desired", "stopped")
        self.status = "stopped"
        self.started_at = None
        self.restarts = 0
        self.next_try = 0.0
        self.installing = False
        self.lock = threading.RLock()

    @property
    def name(self):
        return self.meta.get("name", self.id)

    def logpath(self):
        return self.dir / "bot.log"

    def script(self):
        return self.dir / self.meta.get("file", "bot.py")

    def env(self):
        e = dict(os.environ)
        e.pop("ACCESS_KEY", None)
        e["BOT_TOKEN"] = self.meta.get("token", "")
        e["TELEGRAM_BOT_TOKEN"] = self.meta.get("token", "")
        e["API_TOKEN"] = self.meta.get("token", "")
        e["TOKEN"] = self.meta.get("token", "")
        e["PYTHONUNBUFFERED"] = "1"
        return e

    def public(self):
        d = {k: v for k, v in self.meta.items() if k != "token"}
        d.update({"id": self.id, "status": self.status,
                  "uptime": int(time.time() - self.started_at) if self.started_at else 0,
                  "restarts": self.restarts, "pid": self.proc.pid if self.proc else None,
                  "installing": self.installing})
        return d

    def append(self, line):
        try:
            with open(self.logpath(), "a", encoding="utf-8", errors="replace") as f:
                f.write(line.rstrip("\n") + "\n")
        except Exception:
            pass

    def tail(self, n=200):
        p = self.logpath()
        if not p.exists():
            return ""
        try:
            with open(p, "r", encoding="utf-8", errors="replace") as f:
                lines = f.readlines()[-n:]
            return redact("".join(lines))
        except Exception as e:
            return "log read error: %s" % e


class Manager:
    def __init__(self):
        self.bots = {}
        self.lock = threading.RLock()
        self.load()
        threading.Thread(target=self.monitor, daemon=True).start()

    def save(self):
        with self.lock:
            data = {b.id: b.meta for b in self.bots.values()}
        tmp = STATE.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=1), encoding="utf-8")
        tmp.replace(STATE)

    def load(self):
        if not STATE.exists():
            return
        try:
            data = json.loads(STATE.read_text(encoding="utf-8"))
        except Exception:
            return
        for bid, meta in data.items():
            b = Bot(bid, meta)
            self.bots[bid] = b
            if meta.get("desired") == "running":
                b.status = "starting"

    def get(self, bid):
        return self.bots.get(bid)

    def add(self, name, filename, code, token):
        bid = uuid.uuid4().hex[:10]
        d = BOTS_DIR / bid
        d.mkdir(parents=True, exist_ok=True)
        safe = "bot.py"
        meta = {"id": bid, "name": name or filename, "file": safe,
                "orig_name": filename, "token": token,
                "created": time.time(), "desired": "stopped"}
        b = Bot(bid, meta)
        b.script().write_text(code, encoding="utf-8")
        b.append("[%s] uploaded %s (%d bytes)" % (clock(), filename, len(code.encode())))
        with self.lock:
            self.bots[bid] = b
        self.save()
        return b

    def delete(self, bid):
        b = self.bots.pop(bid, None)
        if not b:
            return False
        self.stop(b)
        shutil.rmtree(b.dir, ignore_errors=True)
        self.save()
        return True

    def install_deps(self, b):
        src = b.script().read_text(encoding="utf-8", errors="replace")
        pkgs = set()
        for mod, pkg in DEPS.items():
            top = mod.split(".")[0]
            if re.search(r"(?m)^\s*(?:import\s+%s\b|from\s+%s\b)" % (re.escape(top), re.escape(top)), src):
                pkgs.add(pkg)
        pkgs.discard("flask")
        if not pkgs:
            return
        b.installing = True
        b.append("[%s] installing deps: %s" % (clock(), ", ".join(sorted(pkgs))))
        try:
            p = subprocess.run([sys.executable, "-m", "pip", "install", "--quiet",
                                "--disable-pip-version-check", "--no-input", *sorted(pkgs)],
                               capture_output=True, text=True, timeout=240)
            out = (p.stdout or "") + (p.stderr or "")
            b.append("[%s] pip exit %s %s" % (clock(), p.returncode, redact(out.strip()[-600:])))
        except Exception as e:
            b.append("[%s] pip failed: %s" % (clock(), e))
        finally:
            b.installing = False

    def start(self, b, deps=True):
        with b.lock:
            if b.proc and b.proc.poll() is None:
                return b
            if deps:
                self.install_deps(b)
            log = open(b.logpath(), "a", encoding="utf-8", errors="replace")
            b.append("[%s] starting %s" % (clock(), b.meta.get("orig_name", "bot.py")))
            try:
                b.proc = subprocess.Popen(
                    [sys.executable, "-u", str(b.script())],
                    cwd=str(b.dir), env=b.env(), stdout=log, stderr=subprocess.STDOUT,
                    stdin=subprocess.DEVNULL, start_new_session=True)
            except Exception as e:
                b.append("[%s] spawn failed: %s" % (clock(), e))
                b.status = "error"
                return b
            b.status = "running"
            b.started_at = time.time()
            b.desired = "running"
            b.meta["desired"] = "running"
            b.next_try = 0
        self.save()
        return b

    def stop(self, b):
        with b.lock:
            b.desired = "stopped"
            b.meta["desired"] = "stopped"
            p = b.proc
            if p and p.poll() is None:
                try:
                    os.killpg(os.getpgid(p.pid), signal.SIGTERM)
                except Exception:
                    try:
                        p.terminate()
                    except Exception:
                        pass
                try:
                    p.wait(timeout=6)
                except Exception:
                    try:
                        os.killpg(os.getpgid(p.pid), signal.SIGKILL)
                    except Exception:
                        pass
            b.proc = None
            b.status = "stopped"
            b.append("[%s] stopped by user" % clock())
        self.save()
        return b

    def restart(self, b):
        self.stop(b)
        time.sleep(0.4)
        return self.start(b, deps=False)

    def monitor(self):
        while True:
            try:
                for b in list(self.bots.values()):
                    p = b.proc
                    if p is not None and p.poll() is not None:
                        code = p.returncode
                        b.proc = None
                        b.append("[%s] process exited (code %s)" % (clock(), code))
                        if b.desired == "running":
                            b.restarts += 1
                            wait = min(60, 5 * b.restarts)
                            b.status = "restarting"
                            b.next_try = time.time() + wait
                        else:
                            b.status = "stopped"
                    elif b.desired == "running" and b.proc is None and b.next_try and time.time() >= b.next_try:
                        b.append("[%s] auto-restart #%s" % (clock(), b.restarts))
                        self.start(b, deps=False)
            except Exception:
                pass
            time.sleep(3)


#!/usr/bin/env python3
"""BotDeploy - upload a Python Telegram bot, give its token, run it."""
import os, re, json, time, threading, urllib.request, urllib.parse
import pathlib
from flask import Flask, request, jsonify, Response, make_response, send_from_directory


APP_DIR = pathlib.Path(__file__).resolve().parent
ACCESS_KEY = (os.environ.get("ACCESS_KEY") or "").strip().strip("/") or "dev"
PUBLIC_URL = (os.environ.get("RENDER_EXTERNAL_URL") or "").rstrip("/")
VERSION = "1.0"

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024
manager = Manager()


def tg_get_me(token):
    try:
        url = "https://api.telegram.org/bot%s/getMe" % token
        with urllib.request.urlopen(url, timeout=8) as r:
            d = json.loads(r.read().decode())
        if d.get("ok"):
            return d["result"].get("username", "")
    except Exception:
        return ""
    return ""


def authed():
    if not ACCESS_KEY:
        return True
    key = request.headers.get("X-Access-Key") or request.args.get("key") or request.cookies.get("bd_key")
    return key == ACCESS_KEY


def gate():
    return jsonify({"ok": False, "error": "unauthorized"}), 401


@app.after_request
def no_cache(resp):
    resp.headers["Cache-Control"] = "no-store"
    return resp


@app.route("/")
def index():
    key = request.args.get("key")
    if ACCESS_KEY and key == ACCESS_KEY:
        resp = make_response(Response(INDEX_HTML, mimetype="text/html"))
        resp.set_cookie("bd_key", ACCESS_KEY, max_age=31536000, httponly=True, samesite="Lax")
        return resp
    if not authed():
        return Response(LOGIN_HTML, mimetype="text/html")
    return Response(INDEX_HTML, mimetype="text/html")


@app.route("/health")
def health():
    return jsonify({"ok": True, "bots": len(manager.bots), "up": int(time.time() - STARTED)})


@app.route("/api/bots", methods=["GET", "POST"])
def bots():
    if not authed():
        return gate()
    if request.method == "GET":
        return jsonify({"ok": True, "bots": [b.public() for b in manager.bots.values()]})
    f = request.files.get("file")
    token = (request.form.get("token") or "").strip()
    name = (request.form.get("name") or "").strip()
    if not f or not f.filename:
        return jsonify({"ok": False, "error": "Choose a .py file"}), 400
    if not f.filename.lower().endswith(".py"):
        return jsonify({"ok": False, "error": "Only .py files are supported"}), 400
    if not TG_TOKEN_RE.match(token):
        return jsonify({"ok": False, "error": "That does not look like a bot token (123456:ABC...)"}), 400
    code = f.read().decode("utf-8", errors="replace")
    if len(code.strip()) < 10:
        return jsonify({"ok": False, "error": "The file is empty"}), 400
    b = manager.add(name, f.filename, code, token)
    username = tg_get_me(token)
    if username:
        b.meta["username"] = username
    else:
        b.append("[%s] warning: Telegram did not accept this token (getMe failed)" % clock())
    manager.start(b)
    return jsonify({"ok": True, "bot": b.public()})


@app.route("/api/bots/<bid>/<action>", methods=["POST"])
def act(bid, action):
    if not authed():
        return gate()
    b = manager.get(bid)
    if not b:
        return jsonify({"ok": False, "error": "No such bot"}), 404
    if action == "start":
        manager.start(b)
    elif action == "stop":
        manager.stop(b)
    elif action == "restart":
        manager.restart(b)
    elif action == "delete":
        manager.delete(bid)
        return jsonify({"ok": True})
    else:
        return jsonify({"ok": False, "error": "Unknown action"}), 400
    return jsonify({"ok": True, "bot": b.public()})


@app.route("/api/bots/<bid>/logs")
def logs(bid):
    if not authed():
        return gate()
    b = manager.get(bid)
    if not b:
        return jsonify({"ok": False, "error": "No such bot"}), 404
    n = min(1000, int(request.args.get("n", 200)))
    return jsonify({"ok": True, "logs": b.tail(n)})


def self_ping():
    time.sleep(30)
    while PUBLIC_URL:
        try:
            urllib.request.urlopen(PUBLIC_URL + "/health", timeout=20).read()
        except Exception:
            pass
        time.sleep(600)


STARTED = time.time()
threading.Thread(target=self_ping, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), threaded=True)
