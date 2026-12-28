"Fixes from the claim checker, first pass. Run once."
import sys;sys.path.insert(0,'scripts')
from records import *
for r in R:
    for g in r['regions']:
        if "Hannah was Caroline and Harriet's mother" in g['note']:
            print(r['file'],'|',g['note']);g['note']=g['note'].replace("Hannah was Caroline and Harriet's mother","By the will, Hannah was very likely Caroline and Harriet's mother")
F['Q']['ე'][0]=F['Q']['ე'][0].replace('page 63','page 62')
for s in S:
    if s['key']=='ე':s['name']=s['name'].replace('page 63','page 62');print(s['name'])
    if s['key']=='ь':print('NOTE',s['note'],s['facts'])
save()
edit('src/old/page.html',("Henry had left them all to his daughter Melinda, in trust, so that her husband couldn't lose them to his debts.","Henry had left Hannah and her three children in trust for his daughter Melinda, to go to her after Agnes died. The trust kept them out of reach of her husband's debts."))
P='research/runs/2026-12-28-overnight/bischoff/plan.md'
edit(P,("- Three others are spelled Clara: a dressmaker (or tailor) at Freisinger Strasse 3 and a teacher at Bamberger Strasse 16, both also W 30, and a Clara Bischof, one f, with a dairy shop at Rigaer Strasse 102, O 34.","- No Bischoff is spelled Clara. There is one Clara Bischof, one f, with a dairy shop at Rigaer Strasse 102, O 34. (The book prints a surname once and then dashes. Two other Claras near there belong to other surnames.)"),
 ("It's only a guess.\n","But she could also have been divorced or living apart from her husband. It's only a guess.\n- If our Klara was living with her parents or as a lodger, she might not be in it either.\n"))
