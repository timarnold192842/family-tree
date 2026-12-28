"Fixes from claims-6. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-28-overnight/elizabeth/'
rec={r['file'][:-4]:r for r in R};src={s['key']:s for s in S}
def rr(f,q,*prs):
    for a,b in prs:assert rec[f][q].count(a)==1,(f,a);rec[f][q]=rec[f][q].replace(a,b)
def note(i,*prs):
    for r in F['HP']:
        if r[0]==i:
            for a,b in prs:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
            return r
    raise SystemExit(i)
def key(doc):return next(s['key'] for s in S if s.get('doc')==doc)
K=key('1850-07-31-census-warren-luther');B=key('1813-benedict-baptists-polhill')
CG=next(s for s in S if s['name'].startswith('The Colonial Records of the State of Georgia, volumes 2, 8 and 9'))
k=free_keys(1)[0]
A='research/runs/2026-12-26-proven-links/luther/1894-arnold-warren-marriages-luther.jpg'
card(k,'James N. Arnold, Vital Record of Rhode Island, volume 6, Warren, page 29: marriages, Luther','Internet Archive','1839','https://archive.org/search?query=arnold+vital+record+of+rhode+island+bristol+county',['Joseph H. Luther and Catherine Barton were married at Warren on November 3, 1839.','Printed in 1894 from the town records.'],['h92','h93'])
for i in('h46','h47'):F['TR'][i]['n']=6
note('h47',("Of the five children recorded for her, three died small","Of the five children on her memorial, three died small"),("and a son, John, 6.","and a sixth child, John, 6."))
F['GR']['h47']=[3,"The 1880 census has Anne M. as John Luther's wife and Anne, 21, as his daughter. It gives South Carolina as the birthplace of Anne's mother, and Anne M. was born there. A Missouri biography says he married Benjamin Jaudon's daughter, and the family's memorial lists Anne Ellen among her children. No record we've read calls Anne her daughter in so many words.","A record that names Matilda and her daughter Anne together, such as Anne's death record from Brazil."]
g=F['GR']['h381'];g[1]="A genealogy of 1931 names her, and cites no record. A family record printed in 1943 also seems to call Thomas the only son of Thomas and Rachel Polhill, but we've seen only a line of it."
g=F['GR']['h380'];a="A book of 1874 names three";assert g[1].count(a)==1;g[1]=g[1].replace(a,"A family record printed in 1943 seems to say the same, but we've seen only a line of it. Against it, a book of 1874 names three")
note('h380',("None of the books gives that man's name.","None of the books we've read gives that man's name."))
note('h1452',("By 1730 he was holding people in slavery: the parish register records a child named Jak born in his household that July.","By 1725 he was holding people in slavery. The parish register names three children in his household: Marie, who died that February, Jack, born in 1727, and Jak, born in 1730."))
r=note('h1520',("but he put off going until 1735.","but he put off going until 1735. A Baptist history says he preached, though he wasn't ordained."));r[3]='died 1736 or 1737'
g=F['GR']['h1520'];g[1]+=" In 1760 he calls himself his father's son and heir, so an older brother had probably died.";g[2]="A will or church record that names father and son. We've seen the letter of 1736 and the council's minutes of 1760 only in print."
F['E']['h1520'][1]+=B;F['E']['h92'][1]+=k;F['E']['h93'][1]+=k+K
note('h46',("and became president of Baylor Female College. The 1880 census has him as president of a college at Independence, Texas, very likely the same one before it moved to Belton in 1886.","and became president of Baylor Female College, first at Independence, Texas, where the 1880 census has him, and then at Belton."))
f='1725-1754-register-dupuy-enslaved'
rr(f,'unsure',("The entries around it are from 1751 to 1753.","Most entries around it are from 1750 to 1753. Dick's January 1747 is probably 1748 by our calendar, because the entries before it are from November 1747."))
rr(f,'text',("The register doesn't use the word enslaved. It's very probably what this means.","These entries don't use the word enslaved. On another page the clerk wrote that a Black girl \"belongs to\" a man, and that's very probably what \"to\" means here."))
f='1813-benedict-baptists-polhill'
rr(f,'text',("Rev. Thomas Polhill was her only living child. He was alive when this was printed, and had written to the author.","By the time this was printed, Rev. Thomas Polhill was her only living child. He had written to the author."))
rr(f,'unsure',("The river parting is Thomas's story, or his mother's.","The river parting is probably Thomas's story, or his mother's."))
f='1850-07-31-census-warren-luther'
rr(f,'text',("Ten years later a Catherine, 44, was married to a fisherman, Nathan Munro, with three Luther children in the house, two of them named Frances and Joseph H.","Ten years later a Catherine Munro, 44, probably the same woman, was in the house of a fisherman, Nathan Munro, with three Luther children, two of them named Frances and Joseph H."))
rr(f,'unsure',("The film of 1850 is faint.","Joseph H. is 2 in 1850 and 14 in 1860, two years too many. The film of 1850 is faint."))
f='1737-09-01-wesley-polhill-burial'
rr(f,'original',("[Note to page 19:] This the majority","[Note to page 19:] To this grand jury on Monday, the 22nd, Mr. Causton gave a long and earnest charge \"to beware of spiritual tyranny, and to oppose the new, illegal authority which was usurped over their consciences.\"\nMrs. Williamson's affidavit was read, after which Mr. Causton delivered to the grand jury a paper entitled: \"A list of grievances, presented by the Grand Jury for Savannah this —— day of August, 1737.\" This the majority"))
rr(f,'text',("Twelve of the jurors disagreed.","Some of the jurors disagreed."))
CG['facts'].insert(1,"July 1735: leave for Nathaniel Polhill to stay six months longer in England (volume 2, page 109). In August 1735 he was on board ship for Savannah (volume 29, page 80).")
for s in S:
    if s['key']==B:
        s['name']=s['name'].replace('pages 183 and 184','pages 172 and 183 to 185');F['Q'][B][0]=s['name']
    if s['key']=='ᐫ':
        s['name']=s['name'].replace('pages 155, 156 and 201','pages 153, 155, 156 and 201');F['Q']['ᐫ'][0]=s['name'];s['facts'].append('Rev. Thomas Polhill married Rachel Patton on June 13, 1782. Their son Thomas was born in Savannah on March 17, 1783, and she died on March 29. He married three times in all.')
save()
P='src/old/page.html'
edit(P,("Then he lost his nerve. It was 1735 before he sailed.","Then he put off going. In July 1735 he was still asking to stay longer in England, but he sailed that summer."),
 ("the minister, a difficult young man named John Wesley, who later founded Methodism.","the minister, John Wesley, who later founded Methodism."),
 ("Twelve jurors stood up for Wesley. Polhill was a Baptist, they said, and hadn't wanted that service. And Wesley was probably out of town.","Some of the jurors stood up for Wesley. Polhill was a Baptist, they said, and hadn't wanted that service. And they believed Wesley was away when he was buried. Polhill's grandson later doubted he'd been a Baptist at all."),
 ("He left Georgia for good that December.","Wesley left Georgia for good that December."),
 ("The younger son became a preacher himself. In 1761 he set out","The younger son was very probably the Nathaniel who became a preacher. In 1761 he set out"),
 ("when a whirlwind came down the river. The story his family told was that the water parted","when a whirlwind struck. The story in a Baptist history of 1813, probably from his son, was that the water parted"),
 ("Her house was open to any traveling preacher. When she died in 1780 her only living child was Thomas. He may be","Her house was a home for preachers. She died in 1780, and by 1813 Thomas was the only one of her children still living. He may be"),
 ("There was another side to their good living.","There was another side to all this."),
 ("Dick, January 22, 1747,","Dick, January 22, 1747, probably 1748 by our calendar,"),("It never names a mother.","None of these entries names a mother."),
 ("A grown man called Dik is on","A Dik, 16 or older and very probably enslaved, is on"),
 ("The tax list of 1731 shows that Dupre was a different man from John James Dupuy.","The tax list of 1733 has both him and John James Dupuy, so he was a different man."),
 ("The villagers said Hans and Caspar Sack had two sheep farms where their father had one,","The villagers said Hans Sack, perhaps the same man or a son, and his brother Caspar had two sheep farms where their father had one,"))
edit('src/book.md',("and became president of Baylor Female College. The 1880 census already has him as president of a college at Independence, Texas, very likely the same one before it moved to Belton in 1886.[^hwlm]","and became president of Baylor Female College, first at Independence, Texas, and then at Belton.[^hwlm]"),
 ("Of the five children recorded for him and Matilda, three died small.","Of the six children we know of, three died small."),("who came to Savannah in 1735 and was dead by September 1737","who sailed for Savannah in 1735 and was dead by September 1737"),("volume 2 (1813), pages 172, 183 and 184,","volume 2 (1813), pages 172 and 183 to 185,"))
print(k)
