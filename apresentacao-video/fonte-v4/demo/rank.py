import sqlite3,json,re
dbp=re.search(r"DB: (.*)",open("server.log").read()).group(1).strip()
con=sqlite3.connect(dbp); uid=con.execute("select id from users where username='aurora'").fetchone()[0]
lives=[("live-f6","-2 days",[("Marina Souza",640),("Lucas Prado",410),("Ana Beatriz",260),("Bruno T.",120),("Anônimos",90)],"enviado"),
       ("live-e5","-5 days",[("Clara M.",520),("Davi R.",380),("Marina Souza",210),("Téo",75)],"enviado"),
       ("live-d4","-8 days",[("Lucas Prado",300),("Rafa",150),("Duda",90)],None)]
for lid,ago,ents,dm in lives:
    tot=sum(d for _,d in ents); e=[{"name":n,"diamonds":d} for n,d in ents]
    con.execute("INSERT OR REPLACE INTO live_rankings (user_id,livestream_id,total_diamonds,entries,ended_at,dm_status) VALUES (?,?,?,?,datetime('now',?),?)",(uid,lid,tot,json.dumps(e,ensure_ascii=False),ago,dm))
con.execute("UPDATE bot_settings SET live_ranking_enabled=1, live_ranking_dm_enabled=1 WHERE user_id=?",(uid,))
con.commit(); print("rank ok")
