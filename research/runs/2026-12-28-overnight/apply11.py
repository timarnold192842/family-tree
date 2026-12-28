"Pausa and Borna. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys(3);NO="The archive doesn't allow its pages to be shown without permission. The link opens the book."
AR='https://www.archiv.sachsen.de/archiv/bestand.jsp?guid=%s#digitalisat';PB='Saxon State Archive, Dresden, 12613 Gerichtsbücher, '
card(k[0],"Pausa town book no. 001: Fabian Düntzsch buys a house, 1593",PB+'GB AG Pausa Nr. 001, folio 397','1593',AR%'7e558242-b956-4e45-96f5-e41dc4649065',
 ["Fabian Düntzsch bought a house in Pausa for 79 gulden and paid it off by September 1593.","It stood between the houses of Anders Koch and Lorenz Nagler.","The seller's first name was Jobst. His surname is hard to read: Nöltel or Nebel.","Part of the money went straight to the seller's creditors.",NO],['24614','24628'])
card(k[1],"Pausa town book no. 002: Fabian Düntzsch and the heirs of Zacharias Juffa, 1610",PB+'GB AG Pausa Nr. 002, folios 228 to 230','1610-08-16',AR%'3a14c52d-4b32-45d5-a0bf-b95ae2a2739c',
 ["Zacharias Juffa, a town councilman, had died. On August 16, 1610 his heirs sold his land to his widow, Maria.","The heirs are called his nearest kin and stepbrothers. Among them were Georg Düntzsch of Ebersgrün and Fabian Düntzsch of Pausa.","The page doesn't say which of them were the stepbrothers, or that Georg and Fabian were brothers. Two readers agree on both names.","Some other names, Juffa's among them, are hard to read.",NO],['24614'])
card(k[2],"Borna town books nos. 097 and 099: Christoph Undeutsch, 1567 to 1586",'Saxon State Archive, 12613 Gerichtsbücher, GB AG Borna Nr. 097 and 099','1567 to 1586',AR%'bea55f65-af82-47ad-96bb-c7a8d8366bc7',
 ["No. 097 has a heading for business between Christoph Undeutsch and Heinrich Spindler. It's crossed out, and nothing was written under it. The entries around it are from 1567 and May 1568.","In 1585 a couple sold two meadows to \"their two dear brothers-in-law,\" Christoph Undeutsch and Nickel Rühling.","That same spring the two men bought land that had been the late Wolf Schrey's, whom the page calls their dear father. They had very probably married his daughters.",NO.replace("opens the book","opens no. 097")],['12288'])
def note(i,a,b):
    for r in F['P']:
        if str(r[0])==i:assert r[4].count(a)==1,(i,a);r[4]=r[4].replace(a,b);return
    raise SystemExit(i)
note('24614','He left three children.','By 1593 he had bought a house in Pausa, next door to Lorenz Nagler, another of our ancestors. In 1610 he and a Georg Düntzsch of Ebersgrün, probably his brother, were among the heirs of a town councilman, Zacharias Juffa. He left three children.')
note('24628','from his father-in-law, Caspar Seusel, in 1585.','from his father-in-law, Caspar Seusel, in 1585. In 1593 Fabian Düntzsch had the house next door.')
note('12288','who was town judge of Borna and left Jacob 700 gulden.','who was at Borna by 1567 or 1568, became town judge there and left Jacob 700 gulden.')
F['E']['24614'][1]+=k[0]+k[1];F['E']['24628'][1]+=k[0];F['E']['12288'][1]+=k[2]
save()
edit('src/old/page.html',("The Mühltroff court books in Dresden mention Jobst often and might say so.","We've now looked through most of the Mühltroff and Pausa court books of those years that are online, and no page we've seen names the brothers' father. The best hope left is in Dresden: the archive lists two tax registers for the Vogtland for 1583, one from spring and one from late August (10040 Obersteuerkollegium, nos. 0751/01 and 0752/01). They aren't online. The earlier one might still have Jobst, and the later one might say \"Jobst's sons.\""))
print(k)
