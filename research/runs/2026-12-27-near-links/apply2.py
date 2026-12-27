"Fixes from the claim checker, Kelly's side, the stories and the book. Run once, December 27, 2026."
import sys,json;sys.path.insert(0,'scripts')
from records import *
C=json.load(open('research/runs/2026-12-27-near-links/claims-kelly/claims.json'))
page=open('src/old/page.html',encoding='utf-8').read();book=open('src/book.md',encoding='utf-8').read();rows={str(r[0]):r for t in('P','KP') for r in F[t]}
NEW={15:"In every census we have after Callie married, the two lived near each other: next door in 1910, two doors apart in 1920 and 1940, and next door again in 1950, when Laura was 89.",
 1:"Bob had married again by 2000. That year his second wife, Rosa, filed for divorce, but the case was dropped, and she was still his wife when he died in 2020. Barbara had died in 2012, at 73.",
 25:"",28:"Stig Annestrand grew up on a farm in Husby, Sweden. His obituary said it was still working.",35:"",45:"It was a bad time to grow cotton in Georgia."}
OLD={}
SPECIAL={0,4,8,9,11,18,19,21,32,46,47,48,49,50,51,52,53,54}
done=0
for i,c in enumerate(C):
    if i in SPECIAL:continue
    a=c['now'];b=NEW.get(i,c['replace_with']);n=0
    if c['where'].startswith('k'):
        r=rows[c['where'].split(',')[0].split(' ')[0]];assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);n=1
    elif c['where'].startswith('book'):
        assert book.count(a)==1,(i,book.count(a),a);book=book.replace(a+' ',b+' ' if b else '') if not b and a+' ' in book else book.replace(a,b);n=1
    else:
        assert page.count(a)==1,(i,page.count(a),a);page=page.replace(a,b);n=1
    done+=n
def bk(a,b):
    global book,done
    assert book.count(a)==1,(book.count(a),a);book=book.replace(a,b);done+=1
bk("His daughter [[19|Matilda]] married [[18|Herman Draves]], whose people came from the same part of Pomerania, by the tree's account. In 1917 their daughter","The family's online tree says his daughter [[19|Matilda]] married [[18|Herman Draves]], and for a while we said so too. But August's Matilda was 17 in 1880 and ours was 12, so she was probably somebody else's daughter. By the tree, Herman's people came from the same part of Pomerania. In 1917 Herman and Matilda's daughter")
bk("[[384|Karl Heinrich Undeutsch]] was a carpenter in the town of Pausa","[[384|Karl Heinrich Undeutsch]] was a cabinetmaker in the town of Pausa")
bk("His daughter [[k23|Gunhilda]], who was 18 or so, was living at home, and so was her new baby.","[[k23|Gunhilda]], who was 18 or so and probably his daughter, was living in the house, and so was her new baby.")
bk("He'd been born in South Carolina two months after the Civil War began. He was a week past 16 when he married [[k49|Celia Posey]] in the next county in June 1877.[^posey]","By his gravestone listing he'd been born in South Carolina two months after the Civil War began, and was a week past 16 when he married [[k49|Celia Posey]] in the next county in June 1877.[^posey] Later censuses make him older.")
bk("She was very likely the daughter of [[k102|George Yarbrough]], who'd lost his wife and his farm by the time she was seven.[^yarb]","She was very likely the daughter of [[k102|George Yarbrough]]. In 1860 he had a wife and a farm worth $5,000. When she was seven he was a farm hand, with no wife in the house and no property listed.[^yarb]")
bk("Edward had grown up in the same county, on the farm of his father, [[k52|Pete]].[^pete]","At 17 Edward was working in the same county, on the farm of [[k52|Pete Powell]], who was probably his father.[^pete]")
bk("Ten years later the U.S. Air Force sent [[k6|Bob Lee]] to that same airfield.","About ten years later the U.S. Air Force sent [[k6|Bob Lee]] to that same airfield.")
bk("His wife and 12-year-old Robert are both listed as farm laborers.[^lee30]","His wife and 12-year-old Robert are both listed as farm laborers.[^lee30] We don't know what they grew, or why they had left Aragon.")
def cut(i,a):
    global done
    assert rows[i][4].count(a)==1,(i,a);rows[i][4]=rows[i][4].replace(a,'');done+=1
cut('k18',"At 17 he was a farmhand at Nordviken. ");cut('k42',"At 15 he was a farmhand at Vålunda, in the next parish. ")
for i in('k34','k35'):F['GR'][i][1]="The index to the 1890 census lists Anna Erika as a daughter in the house of Erik Jansson and Anna Andersdotter at Örängarna. It's a typed index. We haven't seen the page."
for i in('k38','k39'):F['GR'][i]=[3,"The index to the 1890 census lists Anna Maria, born 1877, as a daughter in the house of Karl Gustafsson and Lovisa Jansdotter at Svinö. In 1910 the farmhand on her farm fits her youngest brother. It's a typed index. We haven't seen the page.","Anna Maria's birth entry, 1877, Husby."]
done+=4;m=0
for c in S:
    if c['key']=='3':c['facts'].append("She also did some temporary work in a hospital in China, during their years of travel.");m+=1
    if c['key']=='j':c['facts'].append("Her family remembered her German cooking, her crochet, the daily Jumble, and carnations, her favorite flower.");m+=1
    if c['key']=='r':c['note']=(c['note']+" The page wouldn't open for us when we went back on December 27. Our first notes call him a Vietnam veteran. The garden, the bowling and \"Amazing Grace\" came from it too, but we hold no copy to check.").strip();m+=1
    if c['key']=='s':c['note']=(c['note']+" The page wouldn't open for us when we went back on December 27. The weekly tennis, Mount Hood and the neighbor's memory came from this or from the Academy's tribute, but we hold no copy to check.").strip();m+=1
assert m==4
a,b=free_keys(2)
card(a,'1870 census, Dade County, Georgia, dwelling 103: the Guinns','National Archives microfilm M593, reel 146, on the Internet Archive','1870','https://archive.org/details/populationschedu0146unit',["Covington C. Guinn, 59, a farmer born in Tennessee, with Evaline, 45, and ten children. One is \"Lorrah,\" 9, born in Georgia.","Laura Slaton was born in January 1861, so the age fits. Laura's parents are down as born in Georgia, though, not Tennessee.","No page we've read calls Laura Slaton a Guinn. The name comes from an online tree, where her daughter is Callie Guinn Slaton."],['k55'])
card(b,'An index entry for Karl Gunnar Annestrand','Found on Ancestry in 2026. We hold only our note of it','1925 to 1984','',["Karl Gunnar Annestrand, born in Husby on November 20, 1925, died on November 4, 1984.","Nothing we've read says how he was related to Stig."],['k8'])
F['E']['k55'][1]+=a;F['E']['k8'][1]+=b
open('src/old/page.html','w',encoding='utf-8').write(page);open('src/book.md','w',encoding='utf-8').write(book);save();print('changed',done)
