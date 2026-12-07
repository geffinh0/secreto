import json, urllib.request, sqlite3, re, random, os
A="http://127.0.0.1:8000"
def api(m,p,b=None,t=None):
    r=urllib.request.Request(A+p,data=json.dumps(b).encode() if b is not None else None,method=m)
    r.add_header("Content-Type","application/json")
    if t: r.add_header("Authorization","Bearer "+t)
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return json.loads(x.read() or "null")
    except urllib.error.HTTPError as e: print(m,p,e.code,e.read().decode()[:160]); return None
codes=dict(l.strip().split("|") for l in open("agencies.txt"))
ag1,ag2=codes["Agência Aurora"],codes["Estúdio Lume"]
users=[("aurora","Aurora",ag1),("luna.live","Luna",ag1),("bia_stream","Bia",ag1),("carol","Carol",ag1),("duda.lives","Duda",ag1),
       ("nina","Nina",ag2),("lara.s","Lara",ag2),("mari","Mari",ag2),("paty.live","Paty",ag2)]
toks={}
for u,n,c in users:
    r=api("POST","/auth/register",{"username":u,"password":"Senha-Demo-123","display_name":n,"agency_code":c})
    if r: toks[u]=(r["access_token"],r["user"]["id"])
t,uid=toks["aurora"]
for k,a in [("mal educada","mute"),("chata","mute"),("spam","kick")]: api("POST","/moderation/rules",{"user_id":uid,"keyword":k,"action":a},t)
for m in ["Obrigada por acompanharem a live.","Sigam o perfil para não perder as próximas lives.","Respeito em primeiro lugar no chat.","Bem-vindos! Fiquem à vontade."]:
    api("POST","/messages",{"user_id":uid,"content":m},t)
api("PUT",f"/settings/{uid}",{"auto_messages_enabled":True,"message_interval_seconds":120},t)
print("robot",bool(api("POST","/robot/connect",{"email":"robot@x.com","password":"good"},t)))
# outras criadoras: regras simples
for u in ("luna.live","bia_stream","carol"):
    tt,ii=toks[u]; api("POST","/moderation/rules",{"user_id":ii,"keyword":"spam","action":"kick"},tt)
open("token.txt","w").write(t)
# histórico para estatísticas + ranking
dbp=re.search(r"DB: (.*)",open("server.log").read()).group(1).strip()
random.seed(11); con=sqlite3.connect(dbp)
lives=[("live-a1",19),("live-b2",15),("live-c3",12),("live-d4",8),("live-e5",5),("live-f6",2)]
kw=[("chata","mute",9),("spam","kick",7),("mal educada","mute",5),("feia","mute",4),("passa zap","mute",3)]
names=["Lucas","Marina","Bruno","Ana","Davi","bot77","Clara","Rafa","Duda","Téo"]
for lid,ago in lives:
    for i in range(random.randint(6,14)):
        k,a,w=random.choices(kw,weights=[x[2] for x in kw])[0]
        ts=f"datetime('now','-{ago} days','-{random.randint(0,180)} minutes')"
        con.execute(f"INSERT INTO moderation_log (user_id,livestream_id,target_user_id,target_name,action,keyword,message_text,ok,created_at) VALUES (?,?,?,?,?,?,?,?,{ts})",(uid,lid,f"u{random.randint(10,99)}",random.choice(names),a,k,k,1))
con.commit()
con.close()
print("history ok")
