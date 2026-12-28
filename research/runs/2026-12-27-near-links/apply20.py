"Corrections from the claim checker to House 661, the Fulda texts, the Fischer notes and the Texas houses. Run once, after apply19."
import json,sys;sys.path.insert(0,'scripts')
from records import *
def rep(r,k,*xy):
    for a,b in xy:
        assert r[k].count(a)==1,(r.get('file'),k,r[k].count(a),a);r[k]=r[k].replace(a,b)
for r in R:
    f=r['file']
    if f.startswith('1874-10-fire'):
        rep(r,'original',("geb. 1. Sept. 1855, dahier [...].","geb. 1. Sept. 1855, deflor. s. Bd. I. S. 63[?]."),("Plappert Elisabeth, Schuhmacher [?].","Plappert Elisabeth, Schuhmacher, Stadtpf."),("30 Nov. [?] 1809","30 März [?] 1809"))
        rep(r,'english',("born September 1, 1855, here [...].","born September 1, 1855, \"deflor.\" [she had a child while unmarried], see volume I, page 63[?]."),("Elisabeth Plappert, shoemaker [?].","Elisabeth Plappert, shoemaker, town parish."),("November 30 [?], 1809","March 30 [?], 1809"),("In the great fire","In the notable fire"),("shares his no. 661 with","divides his no. 661 with"))
        rep(r,'unsure',(" A reference after the last child can't be made out."," \"Deflor.\" is short for the Latin deflorata. We take it to mean she had a child outside marriage, listed in volume I."))
        rep(r,'text',("the great fire","the fire"),("Breuning bought the lot next door, and by 1875 he and a neighbor had each built a somewhat wider house.","Breuning bought number 662 next door and split 661 with a neighbor. In 1875 each of them built a somewhat wider house."))
    if f.startswith('1854-family-book-fischer'):
        rep(r,'original',("S. 52[?] unten","S. 5[??] unten"));rep(r,'english',("page 52[?], foot","page 5[??], foot"))
    if f.startswith('1854-family-book-ulmicher'):
        rep(r,'original',("4. Maria Anna geb. 8. Aug. 1824, †","4. Maria Anna geb. 8. Aug. 1824, defl. sieh Bd. I. S. 627. V. †"),("geb. 19. [?] Aug. 1823, †","geb. [12. oder 22.?] Aug. 1823, defl. sieh Bd. I. S. 627. VI. †"),("7. Barbara Theresa geb. 4. Nov. 1833, cop.","7. Barbara Theresa geb. 4. Nov. 1833, defl. sieh Bd. I. S. 627. VII., cop."),("† 19. Dez. 1853","† 18. [?] Dez. 1853"),("26. Sept. 184[?]","26. Sept. 1843 [?]"),("2. Maria Anna geb. 12. Juli 1821, cop.","2. Maria Anna geb. 12. Juli 1821, cop. sieh dies. Bd. S. 503. II."))
        rep(r,'english',("born August 8, 1824, died","born August 8, 1824, \"defl.\" [she had a child while unmarried], see volume I, page 627, V, died"),("born August 19 [?], 1823, died","born August 12 or 22, 1823, \"defl.\" [she had a child while unmarried], see volume I, page 627, VI, died"),("7. Barbara Theresa, born November 4, 1833, married.","7. Barbara Theresa, born November 4, 1833, \"defl.\" [she had a child while unmarried], see volume I, page 627, VII, married."),("died December 19, 1853","died December 18 [?], 1853"),("September 26, 184[?]","September 26, 1843 [?]"),("2. Maria Anna, born July 12, 1821, married.","2. Maria Anna, born July 12, 1821, married, see this volume, page 503, II."))
        r['unsure']=(r['unsure']+" \"Defl.\" is short for the Latin deflorata. We take it to mean a child born outside marriage, listed in volume I. A small word above Franz's name in entry IV can't be read, and some page references are left out.").strip()
for s in S:
    if (s.get('file') or '').startswith('1901-06-29'):
        rep(s,'original',("Der Standesbeamte: Gerny.","Der Standesbeamte: Garny [?].\nDie Uebereinstimmung mit dem Hauptregister beglaubigt, Frankfurt a/Main, am 29ten Juni 1901. Der Standesbeamte: Garny [?]."))
        rep(s,'english',("The registrar: Gerny.","The registrar: Garny [?].\nCertified to agree with the main register, Frankfurt am Main, June 29, 1901. The registrar: Garny [?]."))
    if (s.get('file') or '').startswith('1955-01-24'):s['unsure']="We've left out the stamp that certifies the copy, and a typed note in the margin, \"24.10.01. gm.\""
    if s['name'].startswith('U.S. Public Records Index: Robert and Barbara'):
        s['facts'][1]="Barbara R. Lee is listed at the first two as well, with no years in our notes, and at 3102 Stoney Grove, San Antonio, 1993 to 1994. That comes from a second index, the one for 1950 to 1993 (ancestry.com/search/collections/1788/records/82550984)."
def note(i,x,y):
    for r in F['P']:
        if r[0]==i:assert r[4].count(x)==1,(i,x);r[4]=r[4].replace(x,y);return
note(112,"A journeyman mason in Fulda, like his father.","A journeyman mason in Fulda, and a mason's son.")
F['GR']['225'][1]="His baptism calls his mother Elisabetha Jahn. Maria Catharina Jahn had married an Anton Fischer of the same street in 1776, and in 1780 the mason Anton had a daughter there with Anna Catharina Jahn of Dietershan. Both of Franz Wilhelm's marriages say Krämer."
for k in 'зᒊ':
    if k not in F['E']['225'][1]:F['E']['225'][1]+=k
for i in('448','449'):F['GR'][i][1]="A marriage of 1775 names Martin and Maria Anna as the parents of an Anton Fischer of Eichsfeld street. We can't show yet that he's our Anton, the mason."
F['GR']['450'][1]="Her marriage in 1776 names Hartmann as her father. The doubt is whether she was Franz Wilhelm's mother."
save()
edit('src/old/page.html',("The shoemaker bought the lot next door and shared 661 with a neighbor, and by 1875 each of them had built a somewhat wider house.","The shoemaker bought number 662 next door and split 661 with a neighbor, and in 1875 each of them built a somewhat wider house."),("<p>All of this is on one page of the parish family book.","<p>Nearly all of this is on one page of the parish family book."),("family book A, volume I, page 167</a></small></div></article><article id=\"story-1880a\">","family book A, volume I, page 167</a>, and the marriage of 1844</small></div></article><article id=\"story-1880a\">"))
s=open('data/app.json',encoding='utf-8').read();a='"1874-10-fire-house-661-fulda",';assert s.count(a)==1
ln=[l for l in s.split('\n') if a in l][0];ind=ln[:len(ln)-len(ln.lstrip())]
open('data/app.json','w',encoding='utf-8').write(s.replace(a,a+'\n'+ind+'"1844-06-20-marriage-fischer-kircher",'))
edit('data/land.json',("in an index of public records. It gives 1979 to 2010, but lists like that can keep an old address going for years.","in an index of public records. For Bob it gives 1979 to 2010, but lists like that can keep an old address going for years. Our notes have no years for Barbara."),("so we can't say when she lived here.","so we can't say when she lived here, or whether she did."),("by an index of public records. That was just after the divorce.","by an index of public records. The divorce was final in January 1992."),("Stig and Britta Annestrand's home in 1972, when he applied to be a citizen.","Stig Annestrand's address in 1972, when he applied to be a citizen. Britta must have been here too, but the page doesn't name her."))
