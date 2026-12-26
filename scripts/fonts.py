# One-time: pack the fonts (all open licence) into src/fonts.css so the site works offline.
import base64,sys
b=sys.argv[1]
F=[("Libre Caslon Text",400,"normal","@fontsource/libre-caslon-text/files/libre-caslon-text-%s-400-normal.woff2"),("Libre Caslon Text",400,"italic","@fontsource/libre-caslon-text/files/libre-caslon-text-%s-400-italic.woff2"),("Libre Caslon Text",700,"normal","@fontsource/libre-caslon-text/files/libre-caslon-text-%s-700-normal.woff2"),("Libre Caslon Display",400,"normal","@fontsource/libre-caslon-display/files/libre-caslon-display-%s-400-normal.woff2"),("Figtree","300 900","normal","@fontsource-variable/figtree/files/figtree-%s-wght-normal.woff2")]
R={"latin":"U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD","latin-ext":"U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"}
o=[]
for n,w,s,p in F:
    for r,u in R.items():
        d=base64.b64encode(open(b+"/node_modules/"+p%r,"rb").read()).decode()
        o.append(f'@font-face{{font-family:"{n}";font-weight:{w};font-style:{s};font-display:swap;src:url(data:font/woff2;base64,{d}) format("woff2");unicode-range:{u}}}')
open("src/fonts.css","w").write("\n".join(o))
