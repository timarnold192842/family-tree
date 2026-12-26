"Hillman and Butler finds in open newspapers and libraries. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
N='research/runs/2026-12-26-proven-links/newspapers/';k1,k2,k3=free_keys()[:3]
record(k1,'1915-09-02-joseph-hillman-teacher-neely','1915-09-02','Joseph Hillman, teacher at Neely','Newspaper',
 "The Baptist Record of Mississippi listed what the graduates of Clarke Memorial College were doing. In the class of 1914-15 is \"Jos. L. Hillman, Teacher, Neely, Miss.\" Bud Hillman was 22. Neely was home, and he taught school for years.",
 ['h8'],'Neely, Greene County, Mississippi','"Clarke Memorial College Alumni," The Baptist Record (Mississippi), September 2, 1915, page 3',
 'https://archive.org/details/19150902_201709',parts=[(N+'1915-09-02-baptist-record-p3-detail.jpg',.29,.07,1,1)],
 regions=[('Joseph L. Hillman','Teacher at Neely.',0,.33,.72,.9,.765)],unsure="No parents or age are given. The name, the work and the place all fit him.",width=1100,licence='Published 1915, in the public domain in the United States. Page image from the Internet Archive.',publisher='Internet Archive')
record(k2,'1852-03-31-sheriff-sale-george-s-butler','1852-03-31',"A girl named Marth, to be sold for a debt",'Newspaper',
 "The sheriff of Elbert County, Georgia, announced a sale. Among the things to go was \"one Negro Girl by the name of MARTH, as the property of George S. Butler,\" to pay a debt he owed Martin Deadwyler. The line comes after store goods, a buggy and a sofa that belonged to another man. The notice doesn't say how old she was, and we don't know if she was sold or to whom.",
 ['h36'],'Elbert County, Georgia','Elbert County sheriff\'s sales, Daily Chronicle & Sentinel (Augusta, Georgia), March 31, 1852, page 3',
 'https://gahistoricnewspapers.galileo.usg.edu/lccn/sn82015215/1852-03-31/ed-1/seq-3/',parts=[(N+'1852-03-31-daily-chronicle-elbert-sheriff-sale-george-s-butler.jpg',.03,0,.86,.93)],
 regions=[('Marth','To be sold for George S. Butler\'s debt.',0,.04,.76,.84,.93)],unsure="This is probably our George Snellings Butler, who was born in Elbert County and was 43 or 44. But another George S. Butler there isn't ruled out.",width=1000,licence='Published 1852, public domain. Page image from Georgia Historic Newspapers.',publisher='Georgia Historic Newspapers')
card(k3,'Ruth White and Sue Cain, Hezekiah Byrd and Descendants, page 28, no. 188','Pascagoula Public Library, on the Internet Archive','No date','https://archive.org/details/byrd_20240508',
 ['Joseph L. "Bud" Hillman, December 23, 1892, to January 12, 1972, was the son of Charles and Virginia Hillman.','He married Carrie Harvison, who was born January 27, 1897, and died February 11, 1920.','Her parents were John C. Harvison, a Confederate veteran wounded at Atlanta, and his second wife, Jane Byrd.','Both are buried at Washington Church Cemetery, Neely.','A typed family history. It gives no source for this entry.'],['h8','h16','h17'])
G=F['GR'];E=F['E']
for p in F['HP']:
    if p[0]=='h8':
        a='He was principal of the school at Avera';assert a in p[4]
        p[4]=p[4].replace(a,"He finished at Clarke Memorial College, a Baptist school, in 1915, and was teaching at Neely that fall. By a typed family history he was first married to Carrie Harvison, who died on February 11, 1920, at 23. He married Agnes in 1922. "+a)
    if p[0]=='h36':p[4]+=" He was probably the George S. Butler whose debt was to be paid in 1852 by the sale of a girl named Marth."
G['h16']=[3,"A typed family history calls Joseph L. \"Bud\" Hillman the son of Charles and Virginia Hillman, with his exact dates and his grave at Neely. Jimmye's own book calls Charles Hillman his grandpa. The typed history gives no source.","The 1900 census of Greene County, with Joseph, about seven, in Charles's house."]
G['h17']=[3,"The same typed history names her as Joseph's mother. She was Charles's wife by the family genealogy and the memorials.","The 1900 census of Greene County, with Joseph, about seven, in Charles's house."]
E['h8'][1]+=k1+k3;E['h16'][1]+=k3;E['h17'][1]+=k3;E['h36'][1]+=k2
save()
