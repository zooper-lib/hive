"""stream.py <raw>: counts each passage in every frame of the stream: none may appear twice, and none may go once it was there."""
import re,sys,pyte
raw=open(sys.argv[1],"rb").read()
P=["may have a colour of its own","Members recognise","picks freely","Free choice","Fixed palette","holds eight colours","at any time","shown in grey","club.colour = palette","I recommend the fixed palette","eight fixed colours?"]
s=pyte.Screen(110,75);st=pyte.ByteStream(s);last=None;lost=[];twice=[];frames=0
# a frame ends where Claude Code ends a synchronised update, or else at each escape that hides the cursor
for chunk in re.split(rb"(?<=\x1b\[\?2026l)",raw):
    st.feed(chunk); t=re.sub(r"\s+"," "," ".join(s.display)); c=[t.count(p) for p in P]; frames+=1
    if last:
        for p,a,b in zip(P,last,c):
            if b<a: lost.append((frames,p))
            if b>1: twice.append((frames,p))
    if c!=last: print(frames,c,"asides" if "Cora Customer" in t else "")
    last=c
print("frames",frames,"lost",lost,"twice",twice)
