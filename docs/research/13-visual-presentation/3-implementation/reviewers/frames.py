"""frames.py <raw> <cols> <rows> <regex>: the distinct states of the lines matching regex, over the whole stream"""
import sys,re,pyte
raw=open(sys.argv[1],"rb").read(); c,r=int(sys.argv[2]),int(sys.argv[3]); rx=re.compile(sys.argv[4])
s=pyte.Screen(c,r); st=pyte.ByteStream(s); last=None
for i in range(0,len(raw),256):
    st.feed(raw[i:i+256]); cur=tuple(re.sub(r"\d+[ms.]*\d*s?|↓.*tokens","#",l.rstrip()) for l in s.display if rx.search(l))
    if cur!=last: print(f"--- {i}"); print("\n".join(l.rstrip() for l in s.display if rx.search(l))); last=cur
