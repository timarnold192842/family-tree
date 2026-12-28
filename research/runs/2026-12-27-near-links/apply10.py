"Second round from the claim checker. Run once."
def sub(p,*xy):
    s=open(p,encoding='utf-8').read()
    for x,y in xy:
        assert s.count(x)==1,(p,s.count(x),x);s=s.replace(x,y)
    open(p,'w',encoding='utf-8').write(s)
sub('src/old/page.html',("That makes Christoph, very likely, one more brother of old Gall the miller.","Old Gall had a brother Jacob, who once owned half the mill, and this was very likely the same man. If so, Christoph was one more brother."),("shortly before he died he left Jacob 700 gulden. A page of 1617 says so.","shortly before he died he left Jacob 700 gulden, 150 of it to be passed on to the school and the town's common chest. A page of 1617 says so."))
sub('data/family.json',(" Jacob had a son who is called Jobst in a court book of 1630,"," Jacob of Borna, very likely Gall's brother, had a son who is called Jobst in a court book of 1630,"))
sub('capture/sources/sources.json',("Of that, 100 gulden were to go to the school and 50 to the poor chest or the school. The page says it both ways.","Of that, 100 gulden were to go to the school building and 50 to the town's common chest. Another page says the 50 were for the school too."))
sub('data/story_trees.json',("came to court. Borna calls him Joseph","came to court. Probably the Joseph of the Borna page"))
sub('capture/period/period.json',("The harbor of Bahia, now called Salvador, from the water.","A harbor from the water, probably Bahia, now called Salvador."),('"The harbor at Bahia, Brazil"','"A harbor in Brazil, probably Bahia"'),("The Bagbys helped start a Baptist church in this city in 1882.","The Bagbys helped start a Baptist church in Salvador in 1882."),("It was printed in 1886 across two pages, put side by side here, so a little is lost in the fold.","It was printed in a book of 1886. This is from the 1962 reprint, where it runs across two pages, so a little is lost in the fold."),('"Early 1700s, printed 1886"','"No date, probably about 1700. Printed 1886"'),("By the car, it was about 1940.","By the look of the car, it was probably about 1940."),("This is what a German fireman wore two years after it.","This is what a Munich fireman wore two years after it."))
