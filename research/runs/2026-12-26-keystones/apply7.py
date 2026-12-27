"Cornwall: deaths, a farm and two baptisms. From typed transcripts in the Cornwall OPC Database. Run once, December 26, 2026."
import sys;sys.path.insert(0,'scripts')
from records import *
r={str(p[0]):p for p in F['P']};G=F['GR']
def note(i,*pairs,add=''):
    for a,b in pairs:
        assert r[i][4].count(a)==1,(i,a);r[i][4]=r[i][4].replace(a,b)
    if add:r[i][4]=r[i][4].rstrip()+' '+add
r['358'][3]='about 1769–1860';note('358',add="A transcript of the burial register has him buried on May 21, 1860, aged 90, of Tremain. That was the farm of his daughter Mary and her husband, Thomas Meager.")
r['179'][3]='1793–1871';note('179',add="A notice in the Royal Cornwall Gazette, by a transcript, says she died at Tredruston, St Breock, on January 22, 1871, aged 77.")
note('178',add="He was still living in 1871, when his wife died. He's very likely the Thomas Meager, farmer of St Breock, who died on December 9, 1875.")
r['355'][3]='1748–1819';note('355',("We don't know which one she was.","She was probably the younger one."),(" She was still living in January 1802, when her husband made his will."," Her husband named her in his will in January 1802. A Dorothy Coode, another spelling of Coad, was buried at St Stephen in Brannel on January 12, 1819, aged 71, which fits a birth in 1748."))
r['359'][3]='about 1770–1822';note('359',add="She was buried on July 1, 1822, aged 52. Two girls could be her: one baptized at Colan in January 1770, and one at St Stephen in Brannel in April 1769. Both were daughters of a George and an Ann.")
W="We think this is the right family, but there are two. An Ann, daughter of George and Ann Morrish, was baptized at Colan in 1770, and another at St Stephen in Brannel in 1769. The St Stephen family fits a little better."
note('718',("His daughter Anne was baptized in 1770 at Colan, the next parish to St Columb Major.","An Anne, daughter of George, was baptized in 1770 at Colan, the next parish to St Columb Major, and another in 1769 at St Stephen in Brannel."))
note('719',("named on the 1770 baptism at Colan. We don't have her maiden name.","named on the baptism at Colan and on the one at St Stephen in Brannel. If it was the St Stephen family, she may have been Ann Cloke, who married a George Morrish at St Ewe in 1758."))
for i in('718','719'):G[i]=[2,W,"George Morish's will, St Columb Major, 1785 (AP/M/2909), if it names his wife and daughters."]
note('716',add="He farmed at Ruthoes, and Thomas later held a lease there.")
save()
