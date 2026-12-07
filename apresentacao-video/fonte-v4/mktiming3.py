import json,re,subprocess,os
R="/tmp/claude-0/s/621088317575/scratchpad"
B=json.load(open("script_blocks.json")); BL=json.load(open("blocks.json"))
P=[tuple(map(float,re.match(r"([\d.]+)-([\d.]+)",l).groups())) for l in open("pauses.txt")]
DUR=320.1306; TAIL=3.0; PRE=2.5
MAP={}
for i in range(1,25): MAP[f"s{i:02d}"]=[i]
MAP["s25"]=[25,26]; MAP["s26"]=[27]; MAP["s27"]=[28]; MAP["s28"]=[29]; MAP["s29"]=[30]; MAP["s30"]=[31]; MAP["s31"]=[32]
ids=list(MAP)
bstart={b["block"]:b["start"] for b in BL}; bend={b["block"]:b["end"] for b in BL}
# scene start = midpoint of the pause before its first block (0 for first)
def scene_start(sid):
    f=MAP[sid][0]
    if f==1: return 0.0
    return round((bend[f-1]+bstart[f])/2,3)
starts=[scene_start(s)+(PRE if k>0 else 0) for k,s in enumerate(ids)]
T={}
for k,sid in enumerate(ids):
    st=starts[k]; en=starts[k+1] if k+1<len(ids) else DUR+TAIL+PRE
    f,l=MAP[sid][0],MAP[sid][-1]
    off=PRE if k>0 else 0.0
    vs=round(bstart[f]+PRE-st,3); ve=round((bend[l] if l<32 else DUR)+PRE-st,3)
    text=" ".join(B[i-1] for i in MAP[sid])
    words=text.split(); w=[len(x)+(4 if x[-1] in ",:" else 7 if x[-1] in ".?!" else 0) for x in words]; tot=sum(w); acc=0; wt=[]
    for x,wi in zip(words,w): wt.append([x,round(vs+(ve-vs)*acc/tot,2)]); acc+=wi
    ph=[round(e+PRE-st,2) for s,e in P if bstart[f]<e<bend[l]]
    T[sid]={"start":round(st,3),"dur":round(en-st,3),"voiceStart":vs,"voiceEnd":ve,"voiceOffset":0,"voiceLen":round(en-st,3),"phraseStarts":ph,"text":text,"words":wt,"blocks":MAP[sid]}
T["_total"]=round(DUR+TAIL+PRE,3); T["_pre"]=PRE
json.dump(T,open("timing.json","w"),indent=1,ensure_ascii=False)
print(len(ids),"scenes; total",T["_total"])
for sid in ids[:3]+ids[-2:]: print(sid,T[sid]["start"],T[sid]["dur"],"voz",T[sid]["voiceStart"],"-",T[sid]["voiceEnd"])
