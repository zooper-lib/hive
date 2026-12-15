"""Talk to an app's own engine as the app does: attach a surface, ask it to draw, print its answers.
usage: headless.py <binary> <surface> <plugin-dir> <cwd> <resume-id|-> <columns> <script.json>
script: {"prompt":..}|{"ask":[component,instance,props]}|{"wait":seconds}|{"until":"agent"}|{"ask_agent":1}"""
import json,os,re,subprocess,sys,threading,time,uuid
bin_,surface,plug,cwd,res,cols,script=sys.argv[1:8]
env={k:os.environ[k] for k in("HOME","PATH","USER","TMPDIR") if k in os.environ}
env.update(LANG="en_US.UTF-8",DISABLE_AUTOUPDATER="1",CLAUDE_CONFIG_DIR=os.environ["CLAUDE_CONFIG_DIR"],CLAUDE_CODE_PLUGIN_DIRS=plug,CLAUDE_CODE_ENTRYPOINT={"desktop":"claude-desktop","vscode":"claude-vscode"}[surface])
a=[bin_,"-p","--input-format","stream-json","--output-format","stream-json","--verbose","--model","haiku"]
if res!="-": a+=["--resume",res]
p=subprocess.Popen(a,cwd=cwd,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
ans,agents,ev={},[],[]
def rd():
    for l in p.stdout:
        try:r=json.loads(l)
        except: continue
        ev.append(r)
        if r.get("type")=="control_response": ans[r["response"].get("request_id")]=r["response"]
        if r.get("type")=="system" and r.get("subtype")=="task_started": agents.append(r.get("task_id")); print("task_started",r.get("task_id"),r.get("description"))
        if r.get("type")=="result": print("result",str(r.get("result"))[:80],"requests cost",r.get("total_cost_usd"))
        if r.get("type")=="system" and r.get("subtype") not in("init","task_started","task_progress","status","thinking_tokens"): print("system",json.dumps(r)[:260])
threading.Thread(target=rd,daemon=True).start()
threading.Thread(target=lambda:[print("ERR",l[:200].rstrip()) for l in p.stderr],daemon=True).start()
def ctl(q,t=30):
    i=uuid.uuid4().hex; p.stdin.write(json.dumps({"type":"control_request","request_id":i,"request":q})+"\n"); p.stdin.flush()
    e=time.time()+t
    while i not in ans and time.time()<e: time.sleep(.05)
    return ans.get(i)
vp={"columns":int(cols),"rows":40,"isFullscreen":False}; cid=uuid.uuid4().hex
print("init",str(ctl({"subtype":"initialize"}))[:80])
r=ctl({"subtype":"ui_attach","surface":surface,"client_id":cid,"viewport":vp}); print("attach",json.dumps(r)[:500])
def ask(c,i,props): print("DRAW",c,i,json.dumps((ctl({"subtype":"ui_render","surface":surface,"client_id":cid,"component":c,"instance_id":i,"props":props,"viewport":vp}) or {}).get("response"),ensure_ascii=False))
for s in json.load(open(script)):
    if "prompt" in s: p.stdin.write(json.dumps({"type":"user","message":{"role":"user","content":s["prompt"]},"parent_tool_use_id":None,"session_id":""})+"\n"); p.stdin.flush()
    if "ask" in s: ask(*s["ask"])
    if "wait" in s: time.sleep(s["wait"])
    if "until" in s:
        e=time.time()+90
        while not agents and time.time()<e: time.sleep(.1)
    if "ask_agent" in s and agents: ask("AgentRow",agents[-1],{})
p.stdin.close()
try: p.wait(15)
except subprocess.TimeoutExpired: p.terminate()
