"Michigan censuses. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-26-keystones/michigan/';K=iter(free_keys(12));G=F['GR'];E=F['E']
rows={str(p[0]):p for p in F['P']}
def note(i,*pairs,add=''):
    p=rows[i]
    for a,b in pairs:
        assert p[4].count(a)==1,(i,a,p[4]);p[4]=p[4].replace(a,b)
    if add:p[4]=(p[4].rstrip()+' '+add).strip()
def src(i,*keys):
    if not E.get(i):E[i]=[2,'']
    for k in keys:
        if k not in E[i][1]:E[i][1]+=k
L_='U.S. census. Public record. Film of the National Archives, on the Internet Archive.';A='https://archive.org/details/';C=' U.S. census, '
def cen(id,date,title,text,people,place,source,item,parts,unsure=''):
    k=next(K);record(k,id,date,title,'Census',text,people,place,source,A+item,parts=[(D+p,0.05,0,.95,1) for p in parts],unsure=unsure,width=2400,licence=L_,publisher='Internet Archive');return k
a=cen('1900-census-draves-beaver','1900','Alma Draves, two years old',"Herman Draves, 29, was farming in Beaver Township with his wife, Matilda, and three small children: Amos, Alma and Otto. Alma was born in July 1897. Matilda had borne three children, and all three are there. She'd come from Germany in 1891, and Herman the year before.",['9','18','19'],'Beaver Township, Michigan','1900'+C+'Beaver Township, Bay County, Michigan, family 208','12thcensusofpopu701unit',['1900-beaver-draves-herman-alma-crop.jpg'],"Matilda's name is spelled Mytalda.")
b=cen('1910-census-draves-kraft-beaver','1910','Alma at twelve, and her grandmother next door',"Alma, 12, was working on her father's farm and going to school. She was the second of seven children. On the next farm were Edward Kraft, 69, and his wife, 67, both married for the second time, 12 years before. She was very probably Herman's mother, Caroline.",['9','18','19','37'],'Beaver Township, Michigan','1910'+C+'Beaver Township, Bay County, Michigan, families 91 and 92','13thcensus1910po636unit',['1910-beaver-draves-herman-alma-and-kraft-crop.jpg'],"Mrs. Kraft's first name is hard to read here and looks like Pauline. In 1900 it looks like Caroline.")
c=cen('1910-census-arndt-merritt','1910','Nine-year-old Arthur Arndt','Carl Arndt, 58, owned his farm in Merritt Township with no debt on it. He and his wife, called Augusta here, had had twelve children, and nine were living. Arthur, 9, was the youngest.',['10','20','21'],'Merritt Township, Michigan','1910'+C+'Merritt Township, Bay County, Michigan, family 252','13thcensus1910po636unit',['1910-merritt-arndt-carl-arthur-crop.jpg'],'The years Carl and Augusta had been married could be 30 or 35.')
d=cen('1920-census-arndt-merritt','1920','Arthur Arndt at nineteen',"Carl Arndt, 67, was a widower. Arthur, 19, worked on the farm. This page says where the family came from: Carl from Brandenburg, and the children's mother from West Prussia.",['10','20','21'],'Merritt Township, Michigan','1920'+C+'Merritt Township, Bay County, Michigan, family 267','14thcensusofpopu754unit',['1920-merritt-arndt-carl-arthur-crop.jpg'])
e=cen('1900-census-grigg-merritt','1900','Ernest Grigg at home','William Grigg, born in England in September 1841, was farming in Merritt Township. He and Martha had four children at home, and a nephew. Ernest, 24, worked on the farm.',['22','44','45'],'Merritt Township, Michigan','1900'+C+'Merritt Township, Bay County, Michigan, family 51','12thcensusofpopu701unit',['1900-merritt-grigg-ernest-with-parents-crop.jpg'],"Martha's age and birth year are written over.")
g=cen('1910-census-grigg-merritt','1910','Mabel, five, at her grandparents\' farm','Ernest Grigg was a widower, back on the farm with his parents, William and Martha. Two grandchildren were there as well: Harold, 7, and Mabel, 5. Emma, Ernest\'s wife, had died two years before.',['11','22','44','45'],'Merritt Township, Michigan','1910'+C+'Merritt Township, Bay County, Michigan, family 12','13thcensus1910po636unit',['1910-merritt-grigg-william-ernest-crop.jpg','1910-merritt-grigg-harold-mable-crop.jpg'],"The census calls Mabel William's granddaughter. It doesn't say which of his children was her parent. The family runs over two sheets.")
h=cen('1880-census-pomerening-ecorse','1880','A Matilda Pomerening who may not be ours','August Pomerening, 55, was farming at Ecorse, near Detroit, in 1880. He had a daughter Matilda, 17. Our Matilda was born in November 1867, so she would have been 12, and she said she came to America in the 1890s.',['19','38','39'],'Ecorse, Michigan','1880'+C+'Ecorse, Wayne County, Michigan, family 331',"10thcensus0609unit",['1880-ecorse-pomerening-august-matilda-17-crop.jpg'],"The wife's name looks like Phillomen, not Wilhelmine.")
G['18']=[4,"The 1900 and 1910 censuses both list Alma as Herman's daughter, at 2 and at 12.",''];src('18',a,b)
G['19']=[4,"In 1900 Matilda had borne three children and all three were in the house, Alma among them. In 1910 Alma, 12, is there again.",''];src('19',a,b,h);src('9',a,b)
rows['19'][4]="Mother of Alma. She was born in Germany in November 1867 and came to America in 1891 or 1893. She married Herman about 1894, and they had at least seven children. By the tree's dates, she lived to about 95."
for i in('38','39'):
    G[i]=[1,"The online tree gives this link. Its American record is the 1880 census of Ecorse, where August Pomerening's daughter Matilda is 17. Ours would have been 12, and she told the census she came in the 1890s. They may be two different women.","Herman Draves and Matilda's marriage record, Bay County, about 1894, naming her parents."];src(i,h)
G['20']=[4,"The 1910 and 1920 censuses both list Arthur as Carl Arndt's son, at 9 and at 19.",''];src('20',c,d)
G['21']=[3,"In 1910 Arthur, 9, was with Carl and his wife, Augusta, in the first marriage of both. The census gives his relation to Carl only. The tree calls her Florentine Augusta.","Arthur's birth or marriage record, naming his mother."];src('21',c,d);src('10',c,d)
note('20',add='The 1900, 1910 and 1920 censuses all fit a birth in 1852, not 1850. He came to America in 1872, from Brandenburg.')
G['44']=[4,"The 1880 and 1900 censuses both list Ernest as William Grigg's son, at 4 and at 24.",''];src('44',e,g);src('45',e,g)
G['22']=[3,"In 1910 Mabel, 5, was a granddaughter in William Grigg's house, and Ernest, his widowed son, was living there. The census doesn't say she was Ernest's.","A record that calls Mabel Ernest's daughter."];src('22',e,g);src('11',g)
src('37',b);note('37',add="She very probably married again, to Edward Kraft, about 1898. In 1910 they had the farm next to Herman's. That would be why her death certificate says Kraft.")
save()
