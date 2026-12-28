"The 1990 marriage license, on Tim's yes. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
Image.MAX_IMAGE_PIXELS=None
f='research/runs/2026-12-28-genealogybank/full/sa.png';k=free_keys(1)[0]
record(k,'1990-10-17-marriage-license-peter-annestrand-sharon-lee','1990-10-17','Peter Annestrand & Sharon Lee','Marriage license list',
 "The San Antonio Light printed the names of couples who got marriage licenses on Monday, October 15, 1990. \"Peter Annestrand & Sharon Lee\" are among them, very probably Kelly's parents.",['k2','k3'],'San Antonio, Texas','San Antonio Light, October 17, 1990, page B4','https://www.genealogybank.com/',
 parts=[(f,.338,.362,.496,.4535),(f,.503,.060,.640,.3035)],regions=[('Peter and Sharon','Peter Annestrand & Sharon Lee.',1,.503,.0822,.625,.0878)],
 original="MARRIAGES\nLicenses issued Monday:\n[The list starts under this heading and goes on at the top of the next column, where this is the fifth line.]\nPeter Annestrand & Sharon Lee",
 unsure="The part of the list with their names has no heading of its own. We read it as the rest of the marriage licenses: that list stops at the foot of the column before, and here nearly every couple has two surnames, while nearly every couple in the divorce list below has one. A license isn't a wedding, and this doesn't give the date they married.",
 licence='Newspaper page from 1990, probably still in copyright. Private copy saved by Tim from GenealogyBank. It names relatives who may be living, so check before publishing.',publisher='GenealogyBank')
for i,a,b in(('k2','He and Sharon divorced.','He and Sharon very probably got their marriage license in San Antonio on October 15, 1990. They later divorced.'),('k3','She and Peter divorced.','She and Peter very probably got their marriage license in San Antonio on October 15, 1990. They later divorced.')):
    F['E'][i][1]+=k;r=next(x for x in F['KP'] if x[0]==i);assert r[4].count(a)==1;r[4]=r[4].replace(a,b)
save()
edit('research/runs/2026-12-28-genealogybank/notes.md',('- San Antonio Light, October 17, 1990: "Peter Annestrand & Sharon Lee" in a list of couples with no heading on that part of the page. Left off: it doesn\'t say what the list is, and they may be living. Tim decides.\n','- San Antonio Light, October 17, 1990, page B4: **now on the site, on Tim\'s yes.** The whole page shows the list is the marriage licenses of Monday, October 15, carried over from the column before. The typed notes had missed that.\n'),('nine records','ten records'))
