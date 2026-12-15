"""A bar colour per persona whose contrast is at least 3:1 on white and on a
dark background, since a module cannot tell which theme is active. OKLCH hue
per persona, chroma as high as sRGB allows, lightness solved for a target
relative luminance between the two backgrounds."""
import math, json
def lin(c): return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def lum(h):
    r,g,b = (int(h[i:i+2],16)/255 for i in (1,3,5)); return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)
def cr(a,b): x,y = lum(a),lum(b); return (max(x,y)+0.05)/(min(x,y)+0.05)
def oklch_to_hex(L,C,H):
    a,b = C*math.cos(math.radians(H)), C*math.sin(math.radians(H))
    l_,m_,s_ = L+0.3963377774*a+0.2158037573*b, L-0.1055613458*a-0.0638541728*b, L-0.0894841775*a-1.2914855480*b
    l,m,s = l_**3, m_**3, s_**3
    rgb = [4.0767416621*l-3.3077115913*m+0.2309699292*s, -1.2684380046*l+2.6097574011*m-0.3413193965*s, -0.0041960863*l-0.7034186147*m+1.7076147010*s]
    if any(c < -1e-4 or c > 1+1e-4 for c in rgb): return None
    enc = lambda c: 12.92*c if c <= 0.0031308 else 1.055*c**(1/2.4)-0.055
    return '#'+''.join(f'{round(min(1,max(0,enc(c)))*255):02x}' for c in rgb)
def pick(H, target=0.20):
    best=None
    for C in [x/1000 for x in range(250,20,-5)]:
        lo,hi=0.3,0.9
        for _ in range(40):
            L=(lo+hi)/2; h=oklch_to_hex(L,C,H)
            if h is None: break
            if lum(h) < target: lo=L
            else: hi=L
        h=oklch_to_hex(L,C,H)
        if h and abs(lum(h)-target)<0.01: return h, C
    return None
HUES = {'Priya': 330, 'Cora': 50, 'Anders': 255, 'Diego': 145, 'Tilda': 200}
BG = {'white': '#ffffff', 'light grey #f5f5f5': '#f5f5f5', 'dark #1e1e1e': '#1e1e1e', 'black': '#000000'}
pal = {n: pick(h)[0] for n,h in HUES.items()}
print(json.dumps(pal))
print(f"{'persona':8s} {'colour':8s} " + ' '.join(f'{b:>18s}' for b in BG))
for n,c in pal.items(): print(f"{n:8s} {c:8s} " + ' '.join(f'{cr(c,bg):17.1f}:1' for bg in BG.values()))

# Distinctness: OKLab distance between every pair, normal vision and a
# deuteranopia simulation (Vienot 1999, linear RGB).
def to_lin(h): return [lin(int(h[i:i+2],16)/255) for i in (1,3,5)]
def oklab(rgb):
    r,g,b = rgb
    l=(0.4122214708*r+0.5363325363*g+0.0514459929*b)**(1/3); m=(0.2119034982*r+0.6806995451*g+0.1073969566*b)**(1/3); s=(0.0883024619*r+0.2817188376*g+0.6299787005*b)**(1/3)
    return (0.2104542553*l+0.7936177850*m-0.0040720468*s, 1.9779984951*l-2.4285922050*m+0.4505937099*s, 0.0259040371*l+0.7827717662*m-0.8086757660*s)
def deut(rgb):
    r,g,b = rgb; return [max(0,0.29275*r+0.70725*g), max(0,0.29275*r+0.70725*g), max(0,-0.02234*r+0.02234*g+b)]
import itertools
for label, f in [('normal', lambda h: oklab(to_lin(h))), ('deuteranopia', lambda h: oklab(deut(to_lin(h))))]:
    d = sorted((math.dist(f(pal[a]), f(pal[b])), a, b) for a,b in itertools.combinations(pal,2))
    print(label, 'closest pairs:', ', '.join(f'{a}/{b} {x:.3f}' for x,a,b in d[:3]))

# Search: five hues (10 degree steps) maximising the smallest pairwise distance
# over normal vision and deuteranopia together, at the same luminance.
cand = {H: pick(H)[0] for H in range(0, 360, 10) if pick(H)}
fN = {H: oklab(to_lin(c)) for H,c in cand.items()}; fD = {H: oklab(deut(to_lin(c))) for H,c in cand.items()}
best = (0, None)
for hs in itertools.combinations(sorted(cand), 5):
    m = min(min(math.dist(fN[a],fN[b]), math.dist(fD[a],fD[b])) for a,b in itertools.combinations(hs,2))
    if m > best[0]: best = (m, hs)
print('best hue set', best[1], 'smallest distance', round(best[0],3), [cand[h] for h in best[1]])
