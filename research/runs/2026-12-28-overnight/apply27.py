"James F. Countryman and Andrew W. in 1860; a weak lead for k100 in the open question. Run once. (First version trusted a misread initial and was taken back before any commit.)"
import sys;sys.path.insert(0,'scripts')
from records import *
D='research/runs/2026-12-28-overnight/soundex/';CEN='U.S. census. Public record. Film of the National Archives, on the Internet Archive.';NA='National Archives, on the Internet Archive'
k=['']+free_keys(2)
record(k[1],'1860-census-st-clair-james-f-countryman','1860','James F. Countryman and his neighbor John T.','Census',
 "James F. Countryman, 58, and John T. Countryman, 29, were next-door neighbors in St. Clair County, Alabama. John was probably James's son. He had a wife, Mahala, and three small children, so he isn't the John F. who married Margaret Crow in Georgia. James F. is probably the man of that name who was near Andrew Countryman in Habersham County, Georgia, in 1830. Could he be our John's father? If he already had a John, almost the same age, that isn't likely.",
 ['k100'],'St. Clair County, Alabama','1860 U.S. census, St. Clair County, Alabama, dwellings 175 and 176. National Archives','https://archive.org/details/populationschedu023unit/page/n123',
 [(D+'1860-st-clair-al-census-james-f-and-john-f-countryman-crop.jpg',.05,.12,.93,.84)],
 [('James F.','58, farmer, born in South Carolina.',0,.065,.135,.76,.225),('John T.','29, farmer, born in Georgia, with Mahala, 24.',0,.065,.455,.76,.62)],
 original='175 | 173 | James F. Countryman | 58 | M | Farmer | 335 | South Carolina\nNacissa " | 52 | F | Housewife | "\nMartha " | 18 | F | Housekeeper | Alabama\nHenry " | 14 | M | "\n176 | 174 | John T. Countryman | 29 | M | Farmer | 100 | Georgia\nMahala " | 24 | F | Housewife | Alabama\nJohn T. " | 4 | M | "\nMartha " | 2 | F | "\nSarah P. " | 11/12 | F | "',
 unsure="The 1860 census doesn't say how people were related. We first read John's initial as F. Enlarged, it's a T.",licence=CEN,publisher=NA,width=2200)
record(k[2],'1860-census-independence-massey-countryman','1860','Old neighbors in Arkansas','Census',
 "Anderson Massey had lived next door to Andrew Countryman in Georgia in 1830 and again in 1840. By 1860 he was in Independence County, Arkansas, with his wife, Margaret. A. W. Countryman was close by with his wife, Jane, and seven children, all born in Georgia. He was very probably the Andrew W. Countryman whose estate was settled in 1880.",
 ['k100'],'Pleasant Plains, Independence County, Arkansas','1860 U.S. census, Independence County, Arkansas, post office Pleasant Plains, dwellings 1670 and 1701. National Archives','https://archive.org/details/populationschedu043unit/page/n253',
 [(D+'1860-independence-ar-census-a-w-countryman-crop.jpg',.1,.12,.91,.37),(D+'1860-independence-ar-census-a-w-countryman-crop.jpg',.08,.76,.9,.98),(D+'1860-independence-ar-census-anderson-massey-crop.jpg',.09,.065,.91,.125)],
 [('A. W. Countryman','42 or 45, farmer, born in South Carolina.',0,.115,.135,.76,.18),('Anderson Massey','60, farmer, born in South Carolina, with Margaret.',2,.11,.07,.9,.122)],
 original='1701 | 1690 | A W Countryman | 42 [or 45] | m | Farmer | 1200 | 350 | S. Carolina\nJane Countryman | 38 | f | Ala.\nJohn | 16 | m | Farmer | Georgia\nMartha | 14 | f | Georgia\nIndependence [?] | 12 | m | Georgia\n[Next page] Mary J | 10 | f | Georgia\nMelvis [?] | 8 | f | Georgia\nWilliam | 6 | m | Georgia\nSamuel | 2 | m | Georgia\n\n1670 | 1659 | Anderson Massey | 60 | m | Farmer | 80 | 600 | S Carolina\nMargaret Massey | 56 [or 50] | f | S. Carolina',
 unsure="The faint first names are read with doubt.",licence=CEN,publisher=NA,width=2200)
F['E']['k100'][1]+=''.join(k)
save()
edit('src/old/page.html',("We've found no grave, no estate and no war record that's clearly his.","We've found no grave, no estate and no war record that's clearly his. There's one weak lead. In 1880 a John Countryman, 43, born in Georgia, was in Van Buren County, Arkansas, with a young wife, Allis, and his widowed mother, Mary P., 75. But he was about four years too young, and his middle initial looks more like an H than an F."))
print(k)
