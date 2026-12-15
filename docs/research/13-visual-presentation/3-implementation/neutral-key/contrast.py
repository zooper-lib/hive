import os,re
S=os.path.dirname(os.path.abspath(__file__))+"/"
def lum(c):
    f=lambda v:(v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4)
    return sum(w*f(x/255) for w,x in zip((.2126,.7152,.0722),c))
def cr(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
for t,bgs in (("dark",{"#1e1e1e":(30,30,30),"black":(0,0,0)}),("light",{"white":(255,)*3,"#f5f5f5":(245,)*3})):
    raw=open(S+f"keys-{t}-a.raw","rb").read().decode("utf8","replace")
    for k in ['text','inactive','subtle','suggestion','promptBorder','permission','planMode']:
        m=re.findall(r'\x1b\[[^m]*?38;2;(\d+);(\d+);(\d+)m▎(?:\x1b\[[^m]*m)*key-'+k,raw)
        c=tuple(map(int,m[-1])) if m else None
        print(t,k,c and '#%02x%02x%02x'%c, c and {n:round(cr(c,b),1) for n,b in bgs.items()})
