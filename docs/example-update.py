# An example, not to be run as it is. It shows how the 1903 death record and one person were added.
import sys;sys.path.insert(0,'scripts')
from records import *
k=free_keys()[0];D='research/deutschkreutz/crops/'
b=lambda *p:box(1800,2761,*p)
record(k,'1903-09-17-death-stefan-boehm','1903-09-17','Pneumonia, seven in the morning','Death record',
 'What the record says, in plain words.',['26','27','52','53'],'Németkeresztúr, Hungary, now Deutschkreutz, Austria',
 '"Hungary, Civil Registration, 1895-1980", Németkeresztúr deaths, 1903, no. 99','https://www.familysearch.org/ark:/61903/1:1:6JY5-4SLD',
 parts=[(D+'DK_StefanBohm_death_crop.jpg',*b(500,190,1420,2440))],
 regions=[('Cause of death','Tüdőgyulladás: pneumonia.',0,*b(580,1625,1375,1665))],
 original='The words on the page, in Hungarian.',english='The translation.',unsure='What we are not sure of.')
person(52,'Böhm','Stefan Böhm','died before 1903','Father of Stefan. A smallholder in Deutschkreutz.',3,k,3,"His son's death record names him.","Stefan's baptism in 1870.",born='Austria',work='Farming')
life(52,(1870,'deutschkreutz','lived'))
save()
