import os, sys, tempfile
SRC = "/tmp/claude-0/s/621088317575/scratchpad/appsrc/backend"
sys.path.insert(0, SRC); os.chdir(SRC)
tmp = tempfile.mkdtemp(prefix="demo2-")
from cryptography.fernet import Fernet
kf = os.path.join(tmp, "token.key"); open(kf, "wb").write(Fernet.generate_key())
os.environ["SM_TOKEN_KEY_FILE"] = kf
os.environ["SM_DB_PATH"] = os.path.join(tmp, "demo.db")
for k in ("HTTPS_PROXY","HTTP_PROXY","https_proxy","http_proxy","ALL_PROXY"): os.environ.pop(k, None)
os.environ["NO_PROXY"] = "127.0.0.1,localhost,.proxy.exemplo"
from tests.mock_superlive import MockSuperLive
mock = MockSuperLive(); mock.start(18766)
os.environ["SUPERLIVE_BASE_URL"] = mock.base_url
os.environ["SUPERLIVE_PROXY_URLS"] = "socks5h://agencia:senha@br-sp-01.proxy.exemplo:1081,socks5h://agencia:senha@br-sp-02.proxy.exemplo:1082"
os.environ["ADMIN_BOOTSTRAP_USERNAME"] = "admin"
os.environ["ADMIN_BOOTSTRAP_PASSWORD"] = "Admin-Demo-123!"
os.environ["SM_SESSIONS_PER_EGRESS"] = "7"; os.environ["SM_CODE_SEND_MIN_GAP"] = "0"
import db, superlive, main, engine, uvicorn, websockets
_orig_connect = websockets.connect
def _patched_connect(url, *a, **kw):
    if str(url).startswith('ws://'): kw.pop('server_hostname', None)
    return _orig_connect(url, *a, **kw)
websockets.connect = _patched_connect
engine.MIN_INTERVAL_SECONDS = 10
db.init_db(); conn = db.connect()
codes = {}
for name in ("Agência Aurora", "Estúdio Lume"):
    ag = db.create_agency(conn, name); codes[name] = ag["code"]
open(os.path.join(os.path.dirname(__file__), "agencies.txt"), "w").write("\n".join(f"{k}|{v}" for k, v in codes.items()))
print("DB:", os.environ["SM_DB_PATH"], flush=True)
@main.app.get("/__demo/chat")
def _demo_chat(uid: str, name: str, text: str):
    mock.chat(uid, name, text); return {"ok": True}
@main.app.get("/__demo/live")
def _demo_live(op: str, uid: str, lid: str):
    (mock.start_new_live if op == "start" else mock.end_live)(uid, lid); return {"ok": True}
uvicorn.run(main.app, host="127.0.0.1", port=8000, log_level="warning")
