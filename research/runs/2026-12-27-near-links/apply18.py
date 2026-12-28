"Full text and translation for 20 records that had only a summary, and stories that didn't show their own source. Run once."
import json
def load(p):return json.load(open(p,encoding='utf-8'))
T={}
def t(k,o,e,u=''):T[k]=(o.strip(),e.strip(),u)
t('1775-07-11-marriage-anton-fischer-dehler-fulda',"""11 hujus tribus proclamationibus factis, nulloque detecto impedimento, a P. Chiliano, matrimonio conjuncti fuere Antonius Fischer, Martini Fischer p. m. et Mariae Annae p. m. conjugum in platea Eisfeldiana filius: et Anna Catharina, Caspari Dehler p. m. et Annae Catharinae p. m. conjugum in dicta platea filia. Testes fuere Valentinus Schäfer, tibialium reticulator am Graben, et Martinus Fischer, lapicida tränckianus. Postea eis ex ritu S. Matris Ecclesiae [benedixit].""","""On the 11th of this month, after the banns were called three times and no obstacle was found, Father Chilian joined in marriage Anton Fischer, son of the late Martin Fischer and the late Maria Anna, a married couple in Eichsfeld street, and Anna Catharina, daughter of the late Caspar Dehler and the late Anna Catharina, a married couple in the same street. The witnesses were Valentin Schäfer, a stocking knitter on the Graben, and Martin Fischer, a stonecutter of the Tränke. Afterward he [blessed] them by the rite of our holy mother the Church.""","The last word is cut off below the picture. \"Tränckianus\" seems to mean a quarter of the town, the Tränke.")
t('1776-09-24-marriage-anton-fischer-jahn-fulda',"""[Eo]dem die post trinam proclamationem et acceptas literas testimoniales à Curato praesidii Milit. à P. Raphaële Matrimonio Conjuncti fuêre Antonius Fischer viduus in platea Eichsfeldiana et Maria Catharina Jahn, Hartmanni Jahn p. m. et Evae Catharinae in Ditershahn Conjugum Filia. Testes erant Martinus Fischer Mercenarius Eichsfeldianus et Joannes Adamus Kraemer ex Ditershahn.""","""On the same day, after three calls of the banns and a certificate received from the chaplain of the garrison, Father Raphael joined in marriage Anton Fischer, a widower in Eichsfeld street, and Maria Catharina Jahn, daughter of the late Hartmann Jahn and Eva Catharina, a married couple in Dietershan. The witnesses were Martin Fischer, a laborer of Eichsfeld street, and Johann Adam Kraemer of Dietershan.""","Later records call the mason's mother Katharina Krämer, not Jahn. One of the witnesses here was a Kraemer from the bride's own village. Perhaps that's where the name came from, but it's only a guess.")
t('1784-04-18-baptism-franz-wilhelm-fischer-fulda',"""18. Hujus natus eodemque à me baptizatus est Franciscus Wilhelmus, Antonii Fischer Murarii in platea Eichsfeld et Elisabethae Jahnin conjugum Filius. Patrinus fuit Franciscus Wilhelmus Arnd Scriniarius.
[In the margin:] Obiit 10. Aprilis 1851.""","""On the 18th of this month Franz Wilhelm was born, and on the same day baptized by me, son of the married couple Anton Fischer, a mason in Eichsfeld street, and Elisabetha Jahn. The godfather was Franz Wilhelm Arnd, a joiner.
[In the margin:] He died on April 10, 1851.""")
t('1787-01-09-marriage-ullmiger-dach-fulda',"""[9.] hujus factis tribus proclamationibus nulloque detecto impedimento per P. Raphaelem matrimonio conjuncti fuere viduus et [Murarius, struck out] Mercenarius in Coetu Sup. Joannes Adamus Ullmiger et Margretha Dachin ex Monte S. Petri, Joannis Michaelis Dach p. m. et M. Elisabethae Rohnin ex eodem monte ibidemque copulatorum conjugum Filia. Testes erant Valentinus Kohler et Michael Ullmiger, Joes Adam Rohn.""","""On the [9th] of this month, after three calls of the banns and with no obstacle found, Father Raphael joined in marriage Johann Adam Ullmiger, a widower and [mason, struck out] laborer in the upper ward, and Margretha Dach of Petersberg, daughter of the late Johann Michael Dach and M. Elisabetha Rohn, a couple of the same place who had been married there. The witnesses were Valentin Kohler, Michael Ullmiger and Johann Adam Rohn.""","The names Rohn and Kohler are hard to read. The day is just outside the picture.")
t('1806-08-19-marriage-kircher-dimmerling-marbach',"""19. Dammersbach. Die 19na Augusti Matrimonium contraxerunt honestus Adolescens Valentinus Kircher, Christophori Kircher et Annae Mariae Barth p. m. in Dammersbach filius legitimus, et honesta virgo Maria Josepha Dimerling, Conradi Dimerling â Kothen et Evae natae Koch in Horas filia legitima. Copulati sunt in Horas â R. D. Ignatio Hillenbrand, Alumno Clerico fuldensi. Testibus Conrado Dümerling et Philippo Jahn, ex Horas.""","""19. Dammersbach. On August 19 the honorable young man Valentin Kircher, legitimate son of Christoph Kircher and the late Anna Maria Barth in Dammersbach, and the honorable maiden Maria Josepha Dimmerling, legitimate daughter of Conrad Dimmerling of Kothen and Eva, born Koch, in Horas, were married. The wedding was in Horas, by the Rev. Ignaz Hillenbrand, a cleric of the Fulda seminary. The witnesses were Conrad Dimmerling and Philipp Jahn, of Horas.""","\"Kothen\" and \"Hillenbrand\" are hard to read. \"The late\" could cover both of Valentin's parents, or only his mother.")
t('1810-12-18-marriage-franz-wilhelm-fischer-krah-fulda',"""18 hujus post obtentam tempore Sacrato dispensationem a trina proclamatione et factam manuum stipulationem de statu libertatis nullum palam factum est impedimentum. Quare a me matrimonio conjuncti sunt honestus adolescens Franciscus Wilhelmus Fischer murarius, Antonii Fischer murarii et Catharinae n. Krämer in platea Eichsfeld p. m. conjugum filius legitimus et Barbara Krah ibidem, Christophori Krah mercenarii et p. m. Margaritae n. Müller honestorum in Oberfeld conjugum filia legitima. Testes fuere Franciscus Wilhelmus Arnd in urbe hujate et Josephus Quell in platea Eichsfeld.""","""On the 18th of this month, after they were excused from the three calls of the banns, it being a holy season, and had pledged by handshake that they were free to marry, no obstacle came to light. So I joined in marriage the honorable young man Franz Wilhelm Fischer, a mason, legitimate son of the late couple Anton Fischer, a mason, and Catharina, born Krämer, in Eichsfeld street, and Barbara Krah of the same street, legitimate daughter of Christoph Krah, a laborer, and the late Margarita, born Müller, an honorable couple in Oberfeld. The witnesses were Franz Wilhelm Arnd of this city and Joseph Quell of Eichsfeld street.""","This is the fourth entry on the page. The holy season was Advent. Franz Wilhelm Arnd has the same name as the godfather of 1784.")
t('1845-10-26-baptism-adolph-fischer-fulda',"""435. Daselbst Dist. XIII. Nr. 661.
Vier und zwanzigster October, Nachts 11 Uhr.
Domkirche den 26. October.
Ehelicher Sohn: Adolph Fischer.
Franz Wilhelm Fischer, Maurer, und dessen 2te Ehefrau Anna Barbara Theresia geb. Kircher aus Dammersbach.
Adolph König, ledig, aus Dammersbach.
[Later note:] Starb am 5. März 1884.""","""435. In the same town, district XIII, no. 661.
[Born] the twenty-fourth of October, 11 o'clock at night.
[Baptized] in the cathedral on October 26.
Legitimate son: Adolph Fischer.
[Parents:] Franz Wilhelm Fischer, mason, and his second wife, Anna Barbara Theresia, born Kircher, of Dammersbach.
[Godfather:] Adolph König, single, of Dammersbach.
[Later note:] Died on March 5, 1884.""")
t('1847-05-16-baptism-maria-anna-reiz-fulda',"""579. Fulda District XVI No 865.
Fünfzehnter Mai, Morgens 4 Uhr.
Domkirche 16. Mai.
Maria Anna Reiz, eheliche Tochter.
Simon Reiz Taglöhner und Maria Anna, geborne Ullmicher.
Maria Anna Halbleib von Zirkenbach.
II. Kind.
[Later note:] Starb am 18. Dezemb. 1883.""","""579. Fulda, district XVI, no. 865.
[Born] the fifteenth of May, 4 o'clock in the morning.
[Baptized] in the cathedral, May 16.
Maria Anna Reiz, legitimate daughter.
[Parents:] Simon Reiz, day laborer, and Maria Anna, born Ullmicher.
[Godmother:] Maria Anna Halbleib of Zirkenbach.
Second child.
[Later note:] Died on December 18, 1883.""")
t('1851-04-10-death-franz-wilhelm-fischer-fulda',"""957. Fulda Distr. XIII No 661.
Franz Wilhelm Fischer, Maurergesell, Ehemann zuerst der † Barbara g. Krah, zuletzt der A. Barbara Therese g. Kircher.
Fulda 18. April 1784.
Zehnten April, Nachmittags 3 Uhr.
13. April.""","""957. Fulda, district XIII, no. 661.
Franz Wilhelm Fischer, journeyman mason, husband first of the late Barbara, born Krah, and last of A. Barbara Therese, born Kircher.
[Born] Fulda, April 18, 1784.
[Died] the tenth of April, 3 o'clock in the afternoon.
[Buried] April 13.""")
t('1875-03-05-death-johann-friedrich-krebs-bornheim',"""50. Krebs, Johann Friedrich, hiesiger Bürger und Metzger, — I. getraut dahier 4. Juni 1850 mit Louise Volz aus Lich, — geb. zu Frankfurt a/M 31. Januar 1818, — alt 57 J. 1 M. 5 T., — starb dahier Gelnhäuserstr. Nr. 55 Freitag den 5. März 1875, Mittags ½ 12 Uhr.
Grundlage des Eintrags: Erklärung des Sohnes Hermann Krebs und Zeugniß des Arztes Dr. med. de Bary.
Eingetragen Bornheim den 8. März 1875.
Zur Beglaubigung: Blecher.""","""50. Krebs, Johann Friedrich, citizen and butcher here. First married here on June 4, 1850, to Louise Volz of Lich. Born at Frankfurt am Main on January 31, 1818. Aged 57 years, 1 month and 5 days. Died here at Gelnhäuser Strasse no. 55 on Friday, March 5, 1875, at half past eleven, toward midday.
Basis of the entry: a statement by his son Hermann Krebs, and a certificate from the physician, Dr. de Bary.
Entered at Bornheim, March 8, 1875.
Certified: Blecher.""","The name of the clerk, Blecher, is our best reading.")
t('1883-12-18-death-maria-anna-reiz-fischer-fulda',"""1794. D. XVIII. No 928 in Mieth. Altenhöfer Mittelgemeinde.
Maria Anna Fischer, Ehefrau des Maschinenwärters Adolph Fischer, geborene Reiz.
Hier am 15. Mai 1847.
Den achtzehnten Dezember abends um halb vier Uhr.
Den ein und zwanzigsten.
Meningitis. Dr. Schneider.""","""1794. District XVIII, no. 928, rented. Altenhof [?], middle ward.
Maria Anna Fischer, born Reiz, wife of the machine attendant Adolph Fischer.
[Born] here on May 15, 1847.
[Died] the eighteenth of December, at half past three in the afternoon.
[Buried] on the twenty-first.
Meningitis. Dr. Schneider.""","The name before \"middle ward\" is hard to read. The page says \"abends,\" evening, for half past three.")
t('1884-03-05-death-adolph-fischer-fulda',"""1806. D. XVIII. No 928 in Mieth. Altenhöf. Mittelgemeinde.
Adolph Fischer, Heizer, Wittwer der verstorbenen Maria Anna geborenen Reiz.
Hier 24. October 1845.
Am fünften März nachmittags um zwei Uhr.
Den achten.
Lungenschwindsucht. Dr. Schneider.""","""1806. District XVIII, no. 928, rented. Altenhof [?], middle ward.
Adolph Fischer, stoker, widower of the late Maria Anna, born Reiz.
[Born] here October 24, 1845.
[Died] the fifth of March, at two o'clock in the afternoon.
[Buried] on the eighth.
Consumption of the lungs. Dr. Schneider.""","The name before \"middle ward\" is hard to read.")
t('1884-04-07-death-anna-maria-theresia-fischer-fulda',"""1813. D. XVII[I]. No 928 in Mieth. Altenhöf. Mittelgemeinde.
Anna Maria Theresia Fischer, eheliche Tochter der verstorbenen Eltern des Heizers Adolph Fischer und der Maria Anna geborenen Reiz.
Hier am 30. November 1883.
Den siebenten April morgens vier Uhr.
Den neunten.
Krämpfe.""","""1813. District XVII[I], no. 928, rented. Altenhof [?], middle ward.
Anna Maria Theresia Fischer, legitimate daughter of the deceased parents, the stoker Adolph Fischer and Maria Anna, born Reiz.
[Born] here on November 30, 1883.
[Died] the seventh of April, at four o'clock in the morning.
[Buried] on the ninth.
Convulsions.""","The hour, four, is hard to read.")
t('1901-06-29-marriage-marx-krebs-frankfurt',"""Nr. 1283. Frankfurt a/Main, am neun und zwanzigsten Juni tausend neunhundert eins.
Vor dem unterzeichneten Standesbeamten erschienen heute zum Zwecke der Eheschließung:
1. der Kaufmann Georg Jacob Marx, der Persönlichkeit nach bekannt, evangelischer Religion, geboren am neunten August des Jahres tausend acht hundert sechs und siebzig zu Frankfurt am Main, wohnhaft in Frankfurt am Main, Roßdorferstraße 5, Sohn des Wirths Jacob Heinrich Marx und seiner Ehefrau Margarethe geborenen Becker, wohnhaft in Frankfurt am Main;
2. die berufslose Ernestine Krebs, der Persönlichkeit nach bekannt, evangelischer Religion, geboren am drei und zwanzigsten Dezember des Jahres tausend acht hundert zwei und achtzig zu Frankfurt am Main, wohnhaft in Frankfurt am Main, Tochter des Kaufmanns Hermann Philipp Ludwig Friedrich Krebs und seiner Ehefrau Elisabethe geborenen Köhler, wohnhaft in Frankfurt am Main.
Als Zeugen waren zugezogen und erschienen:
3. der Techniker Wilhelm Helfrich, der Persönlichkeit nach bekannt, 25 Jahre alt, wohnhaft in Frankfurt am Main, Thurmstraße 23;
4. der Techniker Gustav Hörhold, der Persönlichkeit nach bekannt, 25 Jahre alt, wohnhaft in Frankfurt am Main, Roßdorferstraße 14.
Der Standesbeamte richtete an die Verlobten einzeln und nach einander die Frage: ob sie die Ehe mit einander eingehen wollen. Die Verlobten bejahten diese Frage und der Standesbeamte sprach hierauf aus, daß sie kraft des Bürgerlichen Gesetzbuchs nunmehr rechtmäßig verbundene Eheleute seien.
Vorgelesen, genehmigt und unterschrieben: Jacob Marx. Ernestine Marx geborene Krebs. Wilhelm Helfrich. Gustav Hörhold.
Der Standesbeamte: Gerny.""","""No. 1283. Frankfurt am Main, June 29, 1901.
Before the undersigned registrar there appeared today, in order to be married:
1. the merchant Georg Jacob Marx, known in person, of the Protestant religion, born on August 9, 1876, in Frankfurt am Main, living in Frankfurt am Main at Rossdorfer Strasse 5, son of the innkeeper Jacob Heinrich Marx and his wife Margarethe, born Becker, living in Frankfurt am Main;
2. Ernestine Krebs, without occupation, known in person, of the Protestant religion, born on December 23, 1882, in Frankfurt am Main, living in Frankfurt am Main, daughter of the merchant Hermann Philipp Ludwig Friedrich Krebs and his wife Elisabethe, born Köhler, living in Frankfurt am Main.
As witnesses there were called and appeared:
3. the technician Wilhelm Helfrich, known in person, 25 years old, living in Frankfurt am Main at Thurmstrasse 23;
4. the technician Gustav Hörhold, known in person, 25 years old, living in Frankfurt am Main at Rossdorfer Strasse 14.
The registrar asked the couple, one after the other, whether they wished to marry each other. They said yes, and the registrar then declared that by the Civil Code they were now lawfully joined as husband and wife.
Read aloud, approved and signed: Jacob Marx. Ernestine Marx, born Krebs. Wilhelm Helfrich. Gustav Hörhold.
The registrar: Gerny.""","The street of the first witness and the registrar's name are our best readings.")
t('1955-01-24-death-friedrich-fischer-frankfurt',"""Nr. 76/I. Frankfurt am Main, den 25. Januar 1955.
Der Bankangestellte Friedrich Adolf Karl Fischer, evangelisch, wohnhaft in Frankfurt am Main, Feldbergstraße 29, ist am 24. Januar 1955 um 4 Uhr 15 Minuten in Frankfurt am Main, in der Wohnung verstorben.
Der Verstorbene war geboren am 9. März 1902 in Frankfurt am Main (Standesamt II in Frankfurt am Main Nr. 176).
Vater: Alexander Wilhelm Fischer.
Mutter: Barbara Elisabeth Fischer geborene Daube, beide zuletzt wohnhaft in Frankfurt am Main.
Der Verstorbene war verheiratet mit Hermine Elisabeth geborenen Marx.
Eingetragen auf mündliche Anzeige des Kaufmanns Georg Schell, Frankfurt am Main, Radilostraße 11. Der Anzeigende ist dem Standesbeamten bekannt und erklärte, von dem Tode aus eigener Wissenschaft unterrichtet zu sein.
Vorgelesen, genehmigt und unterschrieben: Georg Schell.
Der Standesbeamte, in Vertretung: Stiller.
Todesursache: Herzinfarkt, Bluthochdruck.
Eheschließung des Verstorbenen am 9.11.25. in Ffm. (Standesamt II in Ffm. Nr. 311).""","""No. 76/I. Frankfurt am Main, January 25, 1955.
The bank employee Friedrich Adolf Karl Fischer, Protestant, living in Frankfurt am Main at Feldbergstrasse 29, died on January 24, 1955, at 4:15 in the morning, in Frankfurt am Main, at home.
The deceased was born on March 9, 1902, in Frankfurt am Main (registry office II in Frankfurt am Main, no. 176).
Father: Alexander Wilhelm Fischer.
Mother: Barbara Elisabeth Fischer, born Daube, both last living in Frankfurt am Main.
The deceased was married to Hermine Elisabeth, born Marx.
Entered on the spoken report of the merchant Georg Schell, Frankfurt am Main, Radilostrasse 11. The informant is known to the registrar, and stated that he knew of the death at first hand.
Read aloud, approved and signed: Georg Schell.
The registrar, by deputy: Stiller.
Cause of death: heart attack, high blood pressure.
The deceased was married on November 9, 1925, in Frankfurt (registry office II in Frankfurt, no. 311).""")
t('1854-family-book-fischer-house-661',"""167. Dist. XIII. Haus No 661. Straße Eichsfeld.
I.
[Großeltern:] Fischer Anton, Maurer, von hier. Kramer Katharina.
[Eltern:] Fischer Franz Wilhelm, Maurer, geb. 18. [Aug., struck out] April 1784, gest. 10. April 1851. 1. Copulirt 18. Dezemb. 1810.
[Großeltern:] Krah Christoph, Taglöhner. Müller Margarita.
Krah Barbara, geb. zu Oberfeld, gest. am 30. September 1842. 2. Copulirt 20 Juni 1844.
[Großeltern:] Kircher Valentin, Wirth in u. aus Dammersbach. Diemerling Josepha aus Horas.
† Kircher Anna Barbara Therese, geb. zu Dammersbach am 25. Juli 1815, gest. 10. Mai 1883.
[Kinder:]
1. Johann Christoph geb. 13. Juli 1812, † 30. Mai 1842.
2. Philipp geb. 11. Dezember 1813, † 12. Dezemb. 1813.
3. Johann Adam geb. 3. Februar 1815, † 12. Februar 1815.
4. Johann Georg, 5. Johann Adam, geb. 15. Dezemb. 1815, † 19. April 1816, † 16. April 1847.
II. Ehe
6. Adolph geb. 24. October 1845, cop. sieh Bd. B. S. 130. VI.
7. Johanna Juliana Gertrud geb. 6. Mai 1847, † 12. Januar 1848.
8. Konrad geb. 5. Juli 1849, cop. sieh Bd. B. S. 129. II.
9. Maria Margarita geb. 16. Juni 1851, cop. sieh Bd. B. S. 52[?] unten.
II.
Durch Concursverkauf 1853.""","""Page 167. District XIII. House no. 661. Eichsfeld street.
I.
[Grandparents:] Anton Fischer, mason, of this town. Katharina Kramer.
[Parents:] Franz Wilhelm Fischer, mason, born April 18, 1784, died April 10, 1851. First marriage, December 18, 1810.
[Her parents:] Christoph Krah, day laborer. Margarita Müller.
Barbara Krah, born at Oberfeld, died September 30, 1842. Second marriage, June 20, 1844.
[Her parents:] Valentin Kircher, innkeeper in and from Dammersbach. Josepha Diemerling of Horas.
Anna Barbara Therese Kircher, born at Dammersbach on July 25, 1815, died May 10, 1883.
[Children:]
1. Johann Christoph, born July 13, 1812, died May 30, 1842.
2. Philipp, born December 11, 1813, died December 12, 1813.
3. Johann Adam, born February 3, 1815, died February 12, 1815.
4. Johann Georg and 5. Johann Adam, both born December 15, 1815. They died April 19, 1816, and April 16, 1847.
Second marriage
6. Adolph, born October 24, 1845. For his marriage see volume B, page 130, VI.
7. Johanna Juliana Gertrud, born May 6, 1847, died January 12, 1848.
8. Konrad, born July 5, 1849. For his marriage see volume B, page 129, II.
9. Maria Margarita, born June 16, 1851. For her marriage see volume B, page 52[?], foot.
II.
By bankruptcy sale, 1853.""")
t('1874-10-fire-house-661-fulda',"""II.
Durch Concursverkauf 1853.
Sandmeister, Scribent.
III.
Breuning Johann, Schuhmacher, geb. Stadt[pf.] 14. [?] Juli 1811, gest. 11. Octob. 1883, kopul. in d. Stadt[pf.].
[Großeltern:] Krisch Christian, Plappert Elisabeth, Schuhmacher [?].
Krisch Maria Anna, geb. in d. Stadt[pf.] 30 Nov. [?] 1809.
[Kinder:]
9. Konrad geb. hier 2. Octob. 1851.
10. Katharina Margarita geb. 1. Sept. 1855, dahier [...].

Bei dem namhaften Brande im October 1874. brannen die Nr. 658. 659. 660. 661. und 662. fast ganz nieder. Breuning kauft Nr. 662 und theilt sein Nr. 661 mit Andreas Nock [?] so, daß beide etwas breitere Häuser aufbauen konnten, was in 1875 wie zu sehen geschehen ist.""","""II.
By bankruptcy sale, 1853.
Sandmeister, clerk.
III.
Johann Breuning, shoemaker, born in the town parish [?] July 14 [?], 1811, died October 11, 1883, married in the town parish [?].
[Her parents:] Christian Krisch, Elisabeth Plappert, shoemaker [?].
Maria Anna Krisch, born in the town parish [?] November 30 [?], 1809.
[Children:]
9. Konrad, born here October 2, 1851.
10. Katharina Margarita, born September 1, 1855, here [...].

In the great fire of October 1874, numbers 658, 659, 660, 661 and 662 burned almost to the ground. Breuning buys no. 662 and shares his no. 661 with Andreas Nock [?], so that both were able to build somewhat wider houses, which was done in 1875, as can be seen.""","The writing is small and faint, and Nock is our best reading of the neighbor's name. A reference after the last child can't be made out. The children count from 9, so the Breunings' other children may be on another page.")
t('1854-family-book-ulmicher-fulda',"""III.
[Großeltern:] Ulmicher Johann Adam, gest. 12. Juni 1831. Dach Margarita, 2te Frau, gest. 2[?]. Febr. 182[?]. Ehl. Obergemeinde.
Quell Niklas, Wehner Dorothea, Eheleute, Bronzell.
[Eltern:] † Ulmicher Heinrich, Zimmermann, zum hl. Geist, † 19. Dez. 1853. Kopul. 10. Octob. 1815.
Quell Anna Maria, gest. 6. Mai 1843.
[Kinder:] 1. Franz geb. 11. Juli 1817, † 19. Juli 1817. 2. Franz geb. 8. März 1819, † 12. Juli 1819. 3. Barbara geb. 1. Aug. 1820, cop. 4. Maria Anna geb. 8. Aug. 1824, † 10. Sept. 1865.
IV.
[Großeltern:] Ulmicher Joh. Adam, Dach Margarita, wie vorstehend bei III.
[Eltern:] † Ulmicher Franz, Zimmermann, hl. Geist, gest. 19. Aug. 1860. 1. kopul. 22. Januar 1820.
[Großeltern:] Haendler Philipp, Friedrich Anna Margarita, Ehl. Bachrain.
Haendler Margarita von Bachrain, gest. 26. Februar 1831. 2. kopul. 5. Juli 1831.
[Großeltern:] Schad Georg, Würzburger Bot. Schaefer Maria Anna.
Schad Maria Barbara, gest. 12. März 1851.
[Kinder:] I. Ehe. 1. Valentin geb. Stadtpf. 23. Sept. 1819, cop. 26. Sept. 184[?] mit Maria Katharina Schwarz, wohnt in d. Stadt [...]. 2. Maria Anna geb. 12. Juli 1821, cop. 3. Maria Anna genannt Theresa geb. 19. [?] Aug. 1823, † 11. Dezemb. 1863. 4. Elisabeth geb. 28. Octob. 1825, cop. 5. Elisabeth geb. 10. Juni 1829, † 12. April 1831.
II. Ehe. 6. Theresa geb. 23. Juni 1832, † 29. Aug. 1851. 7. Barbara Theresa geb. 4. Nov. 1833, cop. 8. Johann Adam geb. 17. Aug. 1837, cop. sieh unten VI. dies. S.""","""III.
[Grandparents:] Johann Adam Ulmicher, died June 12, 1831. Margarita Dach, his second wife, died February 2[?], 182[?]. A married couple of the upper ward.
Niklas Quell and Dorothea Wehner, a married couple, Bronnzell.
[Parents:] Heinrich Ulmicher, carpenter, at the Holy Ghost [ward], died December 19, 1853. Married October 10, 1815.
Anna Maria Quell, died May 6, 1843.
[Children:] 1. Franz, born July 11, 1817, died July 19, 1817. 2. Franz, born March 8, 1819, died July 12, 1819. 3. Barbara, born August 1, 1820, married. 4. Maria Anna, born August 8, 1824, died September 10, 1865.
IV.
[Grandparents:] Johann Adam Ulmicher and Margarita Dach, as above at III.
[Parents:] Franz Ulmicher, carpenter, Holy Ghost [ward], died August 19, 1860. First marriage, January 22, 1820.
[Her parents:] Philipp Haendler and Anna Margarita Friedrich, a married couple, Bachrain.
Margarita Haendler of Bachrain, died February 26, 1831. Second marriage, July 5, 1831.
[Her parents:] Georg Schad, the Würzburg messenger. Maria Anna Schaefer.
Maria Barbara Schad, died March 12, 1851.
[Children:] First marriage. 1. Valentin, born in the town parish September 23, 1819, married September 26, 184[?], to Maria Katharina Schwarz, lives in the town [...]. 2. Maria Anna, born July 12, 1821, married. 3. Maria Anna, called Theresa, born August 19 [?], 1823, died December 11, 1863. 4. Elisabeth, born October 28, 1825, married. 5. Elisabeth, born June 10, 1829, died April 12, 1831.
Second marriage. 6. Theresa, born June 23, 1832, died August 29, 1851. 7. Barbara Theresa, born November 4, 1833, married. 8. Johann Adam, born August 17, 1837, married, see below, VI, on this page.""",None)
t('1871-1875-baptisms-ruled-out-boehm-pultz',"""[1871] 45. 6. 6. István. Férfi. Törvényes. Böhm István lakó, és Heidenreich Erzsébet, mindkettő rom. katholikus. Németkeresztúr 248. Neubauer József gazda, és Weber Erzsébet neje, katholikusok. Ugyanaz.
[1873] 15. Február 1. 2. István. Férfi. Törvényes. Böhm István lakó, és Heidenreich Erzsébet, mindkettő rom. katholikus. Németkeresztúr 248. Neubauer József gazda, és Weber Erzsébet neje, rom. katholikusok. Limpp János segédlelkész.
1. 1875 Január 2. 3. István. Férfi. Törvényes. Böhm József főbérnökségi béres, és Kremsner Anna, mindkettő rom. katholikus. Németkeresztúr, Újmajor. Böhm István főbérnökségi béres, és Krenn Orsola neje, rom. katholikusok. Limpp János segédlelkész.
[1873] 64. 6. 7. Teréz. Nő. Törvényes. Pultz István lakó, és Strobel Anna, mindkettő rom. katholikus. Küllő 2. Huber György lakó, és Salmer Teréz özvegynő, rom. katholikusok. Limpp János segédlelkész.
[1875] 112. 26. 27. Teréz. Nő. Törvényes. Pultz Mátyás gazda, és Strehn Teréz, mindkettő rom. katholikus. Németkeresztúr 92. Pöltl József nőtelen, és Pöltl Mária hajadon, rom. katholikusok. Ugyanaz.""","""[1871] No. 45. Born the 6th, baptized the 6th. Stefan. Male. Legitimate. Stefan Böhm, cottager, and Elisabeth Heidenreich, both Roman Catholic. Németkeresztúr 248. [Godparents:] Josef Neubauer, farmer, and his wife, Elisabeth Weber, Catholics. The same priest.
[1873] No. 15. Born February 1, baptized the 2nd. Stefan. Male. Legitimate. Stefan Böhm, cottager, and Elisabeth Heidenreich, both Roman Catholic. Németkeresztúr 248. [Godparents:] Josef Neubauer, farmer, and his wife, Elisabeth Weber, Roman Catholics. Johann Limpp, curate.
No. 1. Born January 2, 1875, baptized the 3rd. Stefan. Male. Legitimate. Josef Böhm, farmhand on the leased estate, and Anna Kremsner, both Roman Catholic. Németkeresztúr, Újmajor. [Godparents:] Stefan Böhm, farmhand on the leased estate, and his wife, Ursula Krenn, Roman Catholics. Johann Limpp, curate.
[1873] No. 64. Born the 6th, baptized the 7th. Theresia. Female. Legitimate. Stefan Pultz, cottager, and Anna Strobel, both Roman Catholic. Küllő 2. [Godparents:] Georg Huber, cottager, and Theresia Salmer, a widow, Roman Catholics. Johann Limpp, curate.
[1875] No. 112. Born the 26th, baptized the 27th. Theresia. Female. Legitimate. Matthias Pultz, farmer, and Theresia Strehn, both Roman Catholic. Németkeresztúr 92. [Godparents:] Josef Pöltl, a bachelor, and Maria Pöltl, single, Roman Catholics. The same priest.""",None)
t('1902-06-21-passenger-list-anton-werstler',"""List or Manifest of Alien Immigrants for the Commissioner of Immigration. S.S. Fürst Bismarck, sailing from Hamburg 11 Juni 1902. Arriving at Port of New York June 21, 1902.
Line 4: Anton Werstler. Age 30. [Sex, ditto:] m. [Married or single: ditto marks and a check.] [Occupation, ditto:] laborer. [Able to read and write, ditto:] yes, yes. [Nationality, ditto:] Austrian. Last residence, Kolomea. [Written over:] Aberdeen, S.D. Ticket to final destination: no. Passage paid by [ditto] self. $42.00. Ever before in the United States: [ditto] no. Going to join: friend Georg Gross.""","","The destination is written over a word that may be Germany. We read the new one as Aberdeen, South Dakota.")
R=load('capture/records/records.json');S=load('capture/sources/sources.json');done=set()
for r in R:
    k=r['file'].rsplit('.',1)[0]
    if k in T:
        o,e,u=T[k];r['original']=o;r['english']=e;done.add(k)
        if u:r['unsure']=(r.get('unsure','')+' '+u).strip() if u not in r.get('unsure','') else r['unsure']
for s in S:
    k=(s.get('file') or '').rsplit('/',1)[-1].rsplit('.',1)[0]
    if k in T:s['original'],s['english'],s['unsure']=T[k][0],T[k][1],T[k][2] or '';done.add(k)
assert done==set(T),set(T)-done
for r in R:
    if r['file'].startswith('1874-10-fire'):
        r['text']="The rest of the page for house 661. It went in a bankruptcy sale in 1853 to a clerk named Sandmeister, and then to the shoemaker Johann Breuning. At the foot is a note about the great fire of October 1874, when numbers 658 to 662 burned almost to the ground. Breuning bought the lot next door, and by 1875 he and a neighbor had each built a somewhat wider house."
def dump(p,L):
    s=open(p,encoding='utf-8').read();ind=len(s.split('\n')[1])-len(s.split('\n')[1].lstrip());open(p,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=ind)+('\n' if s.endswith('\n') else ''))
dump('capture/records/records.json',R);dump('capture/sources/sources.json',S)
A=load('data/app.json')
A['story']['1874']['docs']=['1854-family-book-fischer-house-661','1874-10-fire-house-661-fulda','1876-munich-volunteer-fireman']
for k,v in {'1506':['1506-rent-book-unterreichenau','1541-rent-list-unterreichenau'],'1539':['1541-undeutsch-in-pausa'],'1687':['1908-dupuy-book-trabue'],'1700':['1700-09-20-ship-list-peter-and-anthony','1729-11-12-birth-olympia-dupuy','1730-07-17-birth-jak']}.items():A['story'][k]['docs']+=v
s=open('data/app.json',encoding='utf-8').read();ind=len(s.split('\n')[1])-len(s.split('\n')[1].lstrip());open('data/app.json','w',encoding='utf-8').write(json.dumps(A,ensure_ascii=False,indent=ind)+('\n' if s.endswith('\n') else ''))
def edit(p,*xy):
    s=open(p,encoding='utf-8').read()
    for a,b in xy:
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('src/old/page.html',("In October 1874 five houses in a row burned almost to the ground, and 661 was one of them. The parish priest wrote it all down on one page. Anna Barbara lived until 1883.","In October 1874 five houses in a row burned almost to the ground, and 661 was one of them. The shoemaker bought the lot next door and shared 661 with a neighbor, and by 1875 each of them had built a somewhat wider house.</p><p>All of this is on one page of the parish family book. Anna Barbara lived until 1883, and that's on it too."))
edit('scripts/build_app.py',("'url':e.get('url','')},p,e.get('group','Sources'))\n    SR[","'url':e.get('url',''),'original':e.get('original',''),'english':e.get('english',''),'unsure':e.get('unsure','')},p,e.get('group','Sources'))\n    SR["))
