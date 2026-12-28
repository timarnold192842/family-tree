"Fixes from claims-8. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
rec={r['file'][:-4]:r for r in R}
def rr(f,q,*prs):
    for a,b in prs:assert rec[f][q].count(a)==1,(f,a);rec[f][q]=rec[f][q].replace(a,b)
def note(i,*prs):
    for r in F['P']+F['KP']:
        if str(r[0])==i:
            for a,b in prs:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b)
            return
    raise SystemExit(i)
rr('1873-03-03-bark-marco-polo-michael-zoellmann','text',("The bark Marco Polo reached New York from Bremen on March 3, 1873.","The bark Marco Polo reached New York from Bremen on March 1, 1873. This is her passenger list, dated March 3."))
note('66',("He landed in New York on June 23, 1853, aged 46, on a ship called the Harburg. That was ten days after his future son-in-law, John G. Arnold.","He came to New York on a ship called the Harburg in June 1853, aged 46. Her passenger list was sworn on June 23, ten days after the one for John G. Arnold, his future son-in-law."))
f='1853-06-new-york-herald-celle-harburg'
rr(f,'text',("The New York papers printed every ship that came in.","The New York papers printed lists of the ships that came in."))
rr(f,'unsure',("The county history of 1905 says John's trip took nine weeks. It may be counting from home, but that's a guess.","The county history of 1905 says the ship was on the ocean for nine weeks. The papers were printed at the time."),("Some of the small figures are worn.","Some of the small figures are worn, and the Tribune's longitude for the Harburg is hard to read."))
f='1873-03-marco-polo-103-days'
rr(f,'text',("Gales drove her south as far as the Azores, where she put in at Fayal for food and water, and it was 43 more days from there.","Gales drove her far to the south, and she put in at Fayal, in the Azores, for food and water. It was 43 more days from there."),("Michael Zoellmann, 46, was on that ship, and Andres, 16, is next to him on the list.","A Michael Zoellmann, very probably ours, was on that ship. The list makes him 47, and ours was a month or so short of that. Andres, 16, is next to him."))
f='1943-12-17-liberty-home-william-undeutsch'
rr(f,'text',("In December 1943 the Liberty Home association in Hamilton, Ohio, elected William Undeutsch its vice president. The members met at Seventh and Walnut streets. They voted money to the Salvation Army and bought $300 in war bonds.","By December 17, 1943 the Liberty Home association in Hamilton, Ohio, had elected William Undeutsch its vice president. It was at Seventh and Walnut streets. The members voted money to the Salvation Army and the Victory Canteen, and voted to buy $300 in war bonds."))
note('12',("In December 1943 a William Undeutsch, very probably this one, was elected","By December 17, 1943 a William Undeutsch, very probably this one, had been elected"))
f='1860-census-independence-massey-countryman'
rr(f,'text',("By 1860 he was in Independence County, Arkansas, with his wife, Margaret. A. W. Countryman was close by with his wife, Jane,","In 1860 an Anderson Massey, very probably the same man, was in Independence County, Arkansas, with Margaret, probably his wife. A. W. Countryman was 31 houses away on the census taker's round, with Jane"))
rr(f,'text',("with Jane and seven children","with Jane, probably his wife, and seven children"))
rr(f,'unsure',("The faint first names are read with doubt.","The 1860 census doesn't say how people were related. The faint first names are read with doubt."))
rr('1846-05-27-sheriff-sale-james-m-yarbrough','text',("Six years later Henry's will gave him nothing more.","Six years later Henry's will said that son-in-law, James Madison Yarborough, was to have no further part in the estate."))
note('24628',("He gave his brother Johann 7 gulden toward the losses from a fire. He was alive in December 1614. His children divided what he left in April 1615.","Lorenz also had a brother Johann, a pastor, and gave him 7 gulden toward the losses from a fire. Lorenz was alive in December 1614 and dead by April 1615, when his children divided what he left."))
k,m=free_keys(2)
record(k,'1880-census-van-buren-john-countryman','1880','A weak lead: a John Countryman in Arkansas','Census',
 "A John Countryman, 43, born in Georgia, was farming in Van Buren County, Arkansas, in June 1880, with a wife, Allis, 24, four small children and his mother, Mary P., 75, a widow. Could he be Margaret's missing husband, John F.? Probably not. His middle initial looks more like an H than an F, he's about four years too young, and we don't know of anybody his mother could be. We keep the page because we have nothing better.",
 ['k100'],'Griggs Township, Van Buren County, Arkansas','1880 U.S. census, Griggs Township, Van Buren County, Arkansas, dwelling 422. National Archives','https://archive.org/details/10thcensus0058unit/page/n437',
 [('research/runs/2026-12-28-overnight/soundex/1880-van-buren-ar-census-john-f-countryman-and-mother-mary-crop.jpg',.04,.17,.97,.88)],
 [('John H. or F.','43, farmer, born in Georgia.',0,.045,.19,.965,.29),('Mary P.','75, mother, a widow, born in South Carolina.',0,.09,.755,.965,.85)],
 original='Dwelling 422, family 422\nCountryman John H [or F] | w | m | 43 | [married] | Farmer | Georgia | Georgia | S C\n—— Allis | w | f | 24 | Wife | [married] | Keeping house | Georgia | Tenn | Tenn\n—— John H | w | m | 9 | Son | Georgia | GA | GA\n—— Lewis H | w | m | 4 | Son | Arkansas | GA | GA\n—— Leve [?] O | w | f | 1 | Daughter | Arkansas | GA | GA\n—— Mary E | w | f | 2/12, Mar | Daughter | Arkansas | GA | GA\n—— Mary P | w | f | 75 | Mother | [widowed] | At home | S Carolina | S C | S C',
 unsure="We first read his initial as F. A second reader, who didn't know what we hoped for, read H. Of the two cards made later to index this family, one looks like H and the other like F.",licence='U.S. census. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, on the Internet Archive',width=2400)
F['E']['k100'][1]+=k
record(m,'1873-03-03-marco-polo-list-died-on-the-voyage','1873','Died on the voyage','Passenger list',
 "The passenger list of the Marco Polo has a column headed \"Died on the voyage,\" and it's filled in 29 times. Just after Michael Zoellmann and Andres come Wilhelm and Catharine Preuss with Paul, 6, and Maria, nine months old. Maria died on November 19, the day the papers say the ship left Bremen. In all, 362 people sailed, two babies were born and 29 people died, so 335 came ashore. Most of the dead were small children. No cause is given for anyone.",
 ['42'],'New York','Passenger list of the bark Marco Polo, New York, March 3, 1873, list 157. National Archives microfilm M237, reel 372','https://archive.org/details/passengerlistsof0372unit/page/n87',
 [('research/runs/2026-12-28-overnight/marcopolo/crop-lines-176-190.jpg',.02,.03,.97,.97)],
 [('Michael and Andres','47 and 16.',0,.03,.155,.45,.265),('Maria Preuss','Nine months old. "Died Nov. 19."',0,.03,.425,.84,.49)],
 original="176 Anton Schaps [?] | 31 | m | labourer | Germany | U. S. of Am | steerage\n177 Anton Reich [?] | 36 | m | do\n178 Michael Zoellmann | 47 | m | labourer\n179 Andres do | 16 | m\n180 Wilhelm Preuss | 34 | m | labourer\n181 Catharine do | 24 | f\n182 Paul \" | 6 | m\n183 Maria \" | — | 9 [months] | f | died Nov. 19\n184 Michael Chemansky [?] | 40 | m | labourer\n185 Franz Liedke | 16 | m | servant\n186 Michael Bock [?] | 63 | m | labourer\n187 Christine \" | 60 | f\n188 Christine \" | 22 | f\n189 Leonore Lewandowsky | 63 | f\n190 August Makowsky [?] | 27 | m | labourer\n191 Maria do | 20 | f\n192 Jacob Fuchs | 24 | m | tailor",
 unsure="The newspapers count 7 adults and 22 children among the dead. By the ages on the list it's 6 people of 15 and up and 23 children of 7 and under. A clerk's pencil total at the end says 336 landed; he seems to have missed one baby.",licence='Passenger list. Public record. Film of the National Archives, on the Internet Archive.',publisher='National Archives, on the Internet Archive',width=2300)
F['E']['42'][1]+=m
save()
edit('src/old/page.html',("A county history printed in 1905 says the trip took nine weeks. Two New York papers, the morning after the ship was sworn in, say 39 days. The nine weeks may count from home.","A county history printed in 1905 says the ship was tossed on the ocean for nine weeks. Two New York papers, the morning after the passenger list was sworn, say 39 days. The papers were printed at the time, and the book came 52 years later."),
 ("Ten days behind them came another ship,","About ten days behind them came another ship,"),
 ("There were 364 passengers when she came in on March 1, 1873.","She came in on March 1, 1873. The passenger list has 362 people who sailed."),
 ("Michael Zoellmann was on that ship. He was a laborer, almost 47, in steerage. The next name","A Michael Zoellmann was on that ship, and he was very probably ours. The list has him as a laborer of 47, in steerage. Ours would have been 47 that April. The next name"),
 ("There is no wife with them, and no daughters.</p>","There is no wife with them, and no daughters.</p><p>The names after theirs are Wilhelm and Catharine Preuss, with Paul, 6, and Maria, nine months old. A column on the list is headed \"Died on the voyage.\" Maria's says November 19, the day the ship left. She was the first.</p>"))
edit('capture/marks/marks.json',("The book says 1853 and nine weeks; the passenger list confirms the year.","The book says 1853 and nine weeks. The passenger list confirms the year, but two New York papers of June 14, 1853 say the ship took 39 days."))
p='data/app.json';raw=open(p,encoding='utf-8').read();i=raw.index('"1873": {');d='"1873-03-marco-polo-103-days"';j=raw.index(d,i)+len(d);raw=raw[:j]+',\n    "1873-03-03-marco-polo-list-died-on-the-voyage"'+raw[j:];json.loads(raw);open(p,'w',encoding='utf-8').write(raw)
edit('src/book.md',("A county history says nine weeks, which may count from home.[^book]","A county history of 1905 says nine weeks, but it was written 52 years later.[^book]"))
print(k)
