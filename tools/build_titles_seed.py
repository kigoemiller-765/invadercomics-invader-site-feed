#!/usr/bin/env python3
"""Builds titles.json: ONE record per Invader print title (the listing a shopper sees, cover variants merged).
Seeded 2026-12-18 from catalog.py, new_products.py, build_new_2026_12_18.py, themes.py, lunar_invader.py,
isbn-and-page-counts.md and build_catalog.py. From now on titles.json in the GitHub repo
kigoemiller-765/invadercomics-invader-site-feed is the source of truth: the daily task edits it with titles_tool.py
(dates from Lunar, new titles), and the retailer catalog, the store status block, hub pages, newsletters and blog
posts read it. Status lines are never stored: pages compute them from foc/instore and today's date.
House rules: no em or en dashes; Naughty List is always "Invader Comics Presents: The Naughty List".
"""
import json, sys, datetime, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lunar_invader import BY_CODE

SITE = 'https://www.invadercomics.com'
LC = 'https://media.lunardistribution.com/images/covers/large/'
CDN = 'https://images.squarespace-cdn.com/content/v1/61d3b988d4d786087dbcddaf/'
HUB = 'illustrated novels'

def iso(mdy):
    if not mdy: return ''
    m, d, y = map(int, mdy.split('/'))
    return f'{y:04d}-{m:02d}-{d:02d}'

T = []
def add(id, title, series, format, credits, lead, genres, retail, pages=None, isbn='', upc='', lunar=(), foc='', instore='',
        stock='in stock', pitch='', themes='', cover='', sheet=None, parts=None, covers=None, store_price=None, note='', ipg=False):
    lunar = list(lunar)
    if lunar and not foc:
        L = BY_CODE[lunar[0]]; foc, instore = iso(L['foc']), iso(L['instore'])
    T.append(dict(id=id, title=title, series=series, format=format, credits=credits, lead=lead, pitch=pitch, themes=themes,
                  genres=genres, retail=retail, store_price=store_price, pages=pages, isbn=isbn, upc=upc, lunar=lunar,
                  covers=covers or [], parts=parts or [], foc=foc, instore=instore,
                  store=f'{SITE}/store/p/{id}', cover=cover or (LC + lunar[0] + '.jpg' if lunar else ''),
                  direct=stock, channels=['lunar', 'universal'] + (['ipg'] if ipg else []), note=note, sheet=sheet))

def cv(*rows):  # cover options: (label, code, price)
    return [dict(label=l, code=c, price=p) for l, c, p in rows]

# ------------------------------------------------------------------ CURRENT AND UPCOMING (sell sheets)
add('invader-comics-presents-the-naughty-list', 'Invader Comics Presents: The Naughty List #1 (of 4)', 'The Naughty List', 'Single issue',
    'Written by Shawn Lewis. Art and cover by Ben Perkins.',
    'Issue #1 of 4, from Invader\'s Gory Books line. A massacre at the North Pole, and Santa takes the fall.', ['horror'], '5.99', 32,
    upc='78503495781900111', lunar=['1026MP1017'],
    pitch='The festive world begins to bleed out when a horrific massacre comes to the North Pole. Blamed as the sole perpetrator, a grizzled, jaded Santa Claus is locked away in a maximum-security asylum for the mythologically iconic and insane. But when a deadly jailbreak unleashes a pantheon of deranged holiday icons onto a defenseless world, Santa Claus is the only one capable of hunting down a rogue gallery of psychotic holiday legends.',
    themes='Christmas horror, a dark Santa Claus, an asylum for mythological icons, a holiday slasher jailbreak. For readers of Krampus, Violent Night and holiday horror comics.',
    sheet=dict(order=1, spec='Single issue, 32 pages, $5.99. Gory Books line. Four-issue series.'))

add('mijwr8xpfjhu1q964jp1xqpesvq09c', 'This Land Is Old and Dark #1 to #3 (of 3)', 'This Land Is Old and Dark', 'Single issues',
    'Written by Ryan Crowe. Art by Abel Garcia. Colors by Middleton.',
    'Colonial horror beyond the walls of Fort Courage, developed with mentorship from Scott Snyder. A complete three-issue series.', ['horror'], '5.99', 24,
    upc='78503495778900111', lunar=['0626MP0995', '0626MP0996', '0626MP0997', '0826MP1119', '0826MP1120', '0826MP1121', '1026MP1036', '1026MP1037', '1026MP1038'],
    parts=[dict(label='#1', code='0626MP0995', id='mijwr8xpfjhu1q964jp1xqpesvq09c', foc='2026-06-29', instore='2026-08-26'),
           dict(label='#2', code='0826MP1119', id='this-land-is-old-and-dark-2', foc='2026-08-31', instore='2026-10-28'),
           dict(label='#3', code='1026MP1036', id='this-land-is-old-and-dark-3', foc='2026-11-02', instore='2027-01-20')],
    foc='2026-11-02', instore='2027-01-20', cover=LC + '1026MP1036.jpg',
    pitch='Beloved by the people. Feared by the council. Hunted by something primeval. Jacques Du Lac is the most adored man in Fort Courage, and that makes him the most dangerous. When the corrupt leadership council decides his popularity threatens their grip on the settlement, they cast him beyond the fort\'s impenetrable walls and into the howling dark, where monsters wear the faces of the dead and the wilderness itself remembers every footprint. In #3, the finale, the walls that kept The Vast out finally give.',
    themes='colonial folk horror, an isolated frontier settlement run by a corrupt council, monsters that wear the faces of the dead. For readers of The Witch, The Terror and supernatural frontier comics. A complete three-issue series.',
    sheet=dict(order=2, spec='Single issues, 24 pages, $5.99 each, three-issue series. Cover B and Cover C on every issue; the #1 and #3 Cover C are 1:5 retailer incentives.'))

add('evocation-1', 'Invader Comics Presents: Evocation #1', 'Evocation', 'Single issue',
    'Written by Sam Moore. Art and cover by J.R. Harris. Cover B by Michael Nelsen.',
    'A standalone dark fantasy one-shot and the first tale of a new universe.', ['weird'], '5.99', 32,
    upc='78503495782600111', lunar=['1226MP0956', '1226MP0957'],
    covers=cv(('Cover A by J.R. Harris', '1226MP0956', '5.99'), ('Cover B 1:5 incentive by Michael Nelsen', '1226MP0957', '9.99')),
    pitch='Evocation follows a mysterious figure known only as the story merchant, who wanders the lands telling tales and bestowing magic on those who hear them. Dangerous monsters and cunning spirits lurk around every corner in sagas that speak of hope, loss, and the mystical nature of our world. This is the first standalone tale in a new universe.',
    themes='a wandering storyteller who grants magic through his tales, folklore monsters and cunning spirits, dark fantasy with an anthology feel. For readers of The Sandman, Hellboy\'s folk tales and Over the Garden Wall. A standalone one-shot.',
    sheet=dict(order=3, spec='Single issue one-shot, 32 pages, $5.99. Cover A by J.R. Harris; Cover B is a 1:5 retailer incentive by Michael Nelsen.'))

DIG = ('In 1930s Veracruz, Mexico, along the Gulf Coast, locals make money guiding tourists and treasure hunters. One name is spoken only in whispers, '
       'the one man the guides stay away from: The Digger. The Kid has not heard the rumors, and does not know the man with the eyes of the devil always comes back alone. '
       'He only knows he needs money for his sick grandmother, that the man has money, and that he knows where the Olmec ruins are. '
       'What begins as guide and treasure hunter turns into cat and mouse.')
DIG_TH = 'pulp adventure, treasure hunting, 1930s Mexico, hidden Olmec ruins, a villain as the lead. For readers who want Indiana Jones told from the bad guy\'s side, and adventure comics with a horror edge.'
add('the-digger-eyes-of-the-devil-tp', 'The Digger: Eyes of the Devil TP', 'The Digger', 'Trade paperback',
    'Written by T.S. Luther. Art by Sam Gudilin. Cover by Sam Gudilin and Michael Nelsen.',
    'Trade paperback collecting The Digger #1 to #4, the sold-out indie hit. Funded on Kickstarter in December 2026.', ['weird'], '22.99', 128,
    isbn='9798896607083', lunar=['0127MP1053'], pitch=DIG + ' Collects The Digger #1 to #4.', themes=DIG_TH + ' Collects the complete four-issue series.', ipg=True,
    sheet=dict(order=4, spec='Trade paperback, 128 pages, $22.99. Collects The Digger #1 to #4. The single issues sold out at the distributor level in first printing.'))

add('father-figure-1', 'Father Figure #1 (of 4)', 'Father Figure', 'Single issue',
    'Written by Tom Breyfogle. Art by Juan Romera. Cover A by Daniel Hillyard; Covers B and C by Michael Nelsen.',
    'Issue #1 of 4 of a new series: a double-size, 48-page first issue.', ['weird'], '7.99', 48,
    upc='78503495783300111', lunar=['0127MP1057', '0127MP1058', '0127MP1059'],
    covers=cv(('Cover A by Daniel Hillyard', '0127MP1057', '7.99'), ('Cover B by Michael Nelsen', '0127MP1058', '7.99'), ('Cover C 1:5 incentive by Michael Nelsen', '0127MP1059', '9.99')),
    pitch='Raising a kid is hard. Planning a heist is harder. A millennial father and the kleptomaniac son he just found out he has travel the Midwest in secret, pulling elaborate and sometimes disturbing robberies on every morally bankrupt millionaire in their path, all to help their crumbling hometown in Ohio. But their double lives on the road are catching up with them.',
    themes='a heist road trip across the Midwest, a father and the son he just learned he had, robbing corrupt millionaires to save an Ohio hometown, crime comedy with a dark streak. For readers of heist stories and road-trip comics.',
    sheet=dict(order=5, spec='Single issue, 48 pages, double-size, $7.99. Cover A by Daniel Hillyard, Cover B by Michael Nelsen, Cover C 1:5 retailer incentive by Michael Nelsen. Four-issue series.'))

add('nosferatu-graphic-novel', 'Nosferatu: Behind the Horror and Death (Trade Paperback)', 'Nosferatu', 'Illustrated book',
    'Created, written and illustrated by Marco Fontanili.',
    'An illustrated history of the classic German Expressionist film Nosferatu: its birth, near destruction, and resurrection.', ['horror'], '22.99', 176,
    isbn='9798902145257', lunar=['1026MP1020'], cover=CDN + '7c4cbfe8-38aa-4ccb-8cf0-9bee52bec16e/Nosferatu+-+new+cover.png', ipg=True,
    pitch='Italian artist Marco Fontanili\'s illustrative exploration of the history, life, death, and legacy of one of the most important horror films of all time. 176 pages of evolving art telling the tragic story behind the film: from its birth, its assassination and near extermination, to its eventual resurrection.',
    themes='silent film history, the 1922 Nosferatu, German Expressionism, the lawsuit that nearly erased the film, vampire cinema. An illustrated art book for readers of film history and horror.',
    sheet=dict(order=6, spec='Illustrated book, trade paperback, 176 pages, sideways format. $22.99 retail.'))

add('invader-comics-field-guide-to-legendary-creatures-vol-1-the-northeast', 'Field Guide to Legendary Creatures of the United States #1: The Northeast',
    'Field Guide to Legendary Creatures', 'Single issue',
    'Written by Michael Perkins. Art by Asher Benson, Pete Collins and artists from across the Northeast. Cover by Michael Nelsen.',
    'Issue #1 of 4. One creature from each state, each drawn by a comic artist from that state.', ['horror', 'weird'], '3.99', 28,
    upc='78503495780200111', lunar=['0926MP0978'],
    pitch='This guide compiles eyewitness reports, articles, and artist renderings of creatures, legends, oddities, and mysteries from around the United States, offered in the hope that if you encounter any of these creatures, you will be armed with the information you need to survive. Be warned, be prepared, and most importantly, be curious. The first of a four-volume set.',
    themes='American folklore, cryptids and legendary creatures by state, a field guide format, one artist per state. For readers of cryptid guides and regional monster lore. Volume 1 covers the Northeast.',
    sheet=dict(order=7, spec='Single issue, 28 pages, $3.99. One creature per state, one artist per state. Volume 1 of 4: the Northeast.'))

add('first-wave-vol-2', 'First Wave Vol. 2: The Invader Anthology', 'First Wave', 'Anthology',
    'Various creators. Cover by Michael Nelsen.',
    'Invader\'s quarterly anthology, Volume 2: first issues, teasers, covers and exclusive shorts. 100 pages, black and white, manga-sized.', ['weird'], '6.99', 100,
    isbn='9798896607113', lunar=['0926MP0979'],
    pitch='First Wave is Invader\'s quarterly anthology offering a first look at our best books: 100 pages of black-and-white first issues, teasers, covers, and exclusive shorts in a smaller, manga-inspired format. For lovers of sci-fi, horror, adventure, young adult, mystery and thriller.',
    themes='an anthology sampler: first issues, teasers and covers from several Invader series in one 100-page book. For readers who want to try a few series before buying the full runs.',
    sheet=dict(order=8, spec='Anthology trade paperback, 100 pages, black and white, manga-sized. $6.99.'))

add('witchmasterofnorway', 'The Witchmaster of Norway: An Illustrated Novel (Trade Paperback)', 'The Witchmaster of Norway', 'Illustrated novel',
    'Written by Keith Foster. Illustrations and cover by Marco Fontanili.',
    'A full-length illustrated novel of Scandinavian cosmic horror, Keith Foster\'s novel debut, with 16 interior illustrations.', ['horror', 'weird'], '19.99', 248,
    isbn='9798896607151', lunar=['0826MP1134'], store_price='30.00', cover=CDN + 'e68a73b2-d7ec-4a92-b43f-642b40b26a20/Witchmaster+Cover+spread.jpg', ipg=True,
    pitch='In the frozen shadows of Vardø, Norway, where the sun vanishes for a month and legends never sleep, journalist Mitchell Thomsen returns home to confront a haunting from his past. As he digs into the writings of a Sámi man named Arvid Poulsen, the centuries-old Vardø witch trials resurface, and reality begins to slip. An illustrated novel (Invader calls them hybrid novels) is a full prose novel with original art throughout, so it reads like a novel and looks like a comic.',
    themes='Scandinavian folklore, the Vardø witch trials, cosmic horror, a town in polar night. A full-length illustrated novel for readers of Lovecraft, The Ritual, and the illustrated editions from Beehive Books and Suntup. Sometimes searched as The Witch Master of Norway.',
    sheet=dict(order=9, spec='Illustrated novel, trade paperback, 248 pages, 16 interior illustrations. $19.99 retail in shops (Lunar / IPG).'))

add('devils-class-cvr-a', 'Devil\'s Class', 'Devil\'s Class', 'Single issue',
    'Written, drawn and lettered by Eli Powell. Cover B by Mike Nelsen.',
    'An 80-page horror mystery one-shot in hand-drawn black and white.', ['horror', 'weird'], '9.99', 80,
    upc='78503495779600111', lunar=['0726MP1066', '0726MP1067'],
    covers=cv(('Cover A by Eli Powell', '0726MP1066', '9.99'), ('Cover B by Mike Nelsen', '0726MP1067', '9.99')),
    pitch='Mr. Smith begins a new assignment, teaching at a strange private school. But what happens after class is much worse than detention. From Eli Powell, who previously brought us Ravage and Still, comes his newest horror mystery: a chilling, haunting combination of Children of the Corn and Shutter Island.',
    themes='a strange private school, a new teacher who learns too late, slow-building dread in hand-drawn black and white. For readers of Children of the Corn and Shutter Island, and anyone looking for a standalone horror comic set at a boarding school.',
    sheet=dict(order=10, spec='Single issue one-shot, 80 pages, $9.99. Cover A and Cover B. Hand-drawn black and white.'))

add('the-digger-issue-1', 'The Digger #1 to #4 (of 4), Second Printings', 'The Digger', 'Single issues',
    'Written by T.S. Luther. Art by Sam Gudilin. Second printing covers by Sam Gudilin and Michael Nelsen.',
    'Invader\'s best-selling series: an evil Indiana Jones adventure in 1930s Mexico. The first printings sold out at the distributor level.', ['weird'], '6.99', 32,
    upc='73238825954000112', lunar=['0626MP8002', '0626MP8003', '0626MP8004', '0626MP8005'], stock='second printings in stock',
    parts=[dict(label='#1', code='0626MP8002', id='the-digger-issue-1', foc='2026-06-29', instore='2026-08-26'),
           dict(label='#2', code='0626MP8003', id='thedigger2', foc='2026-06-29', instore='2026-08-26'),
           dict(label='#3', code='0626MP8004', id='thedigger3', foc='2026-06-29', instore='2026-08-26'),
           dict(label='#4', code='0626MP8005', id='thedigger3-zpyzm', foc='2026-06-29', instore='2026-08-26')],
    pitch=DIG, themes=DIG_TH + ' A complete four-issue series.', note='Collected in The Digger: Eyes of the Devil TP (Lunar 0127MP1053).',
    sheet=dict(order=11, status='SECOND PRINTINGS OUT NOW :: #1 to #4', spec='Single issues, $6.99, four-issue series, new covers on the second printings. The first printings sold out at the distributor level.'))

add('devilintheherd', 'The Devil in the Herd', 'The Devil in the Herd', 'Single issue',
    'Written, drawn and lettered by Katelyn Windels.',
    'A supernatural horror western one-shot, funded on Kickstarter. Invader\'s best-selling single book of 2026.', ['horror', 'weird'], '7.99', 48,
    upc='78503495777200111', lunar=['0326MP0870', '0326MP0871'],
    covers=cv(('Cover A by Katelyn Windels', '0326MP0870', '7.99'), ('Cover B by Katelyn Windels', '0326MP0871', '7.99')),
    pitch='In the unforgiving deserts of the American Southwest, a faceless man with burning red eyes trails a cattle drive: silent, patient, and unseen by all but one. Jedidiah is no stranger to hardship, but he knows something is wrong long before the others do. The thing stalking them is not here for the herd. It is here for a soul.',
    themes='a supernatural western, a cattle drive stalked by something that is not a man, sin and survival in the desert. For readers of The Sixth Gun, Pretty Deadly and Blood Meridian. A complete story in one issue.',
    sheet=dict(order=12, spec='One-shot graphic novel, 48 pages, $7.99. Cover A and Cover B.'))

# ------------------------------------------------------------------ BACKLIST (catalog table, hub pages)
def bl(id, title, series, format, credits, lead, genres, retail, pages, isbn, stock, themes, lunar=(), cover='', upc='', store_price=None, ipg=True, note=''):
    add(id, title, series, format, credits, lead, genres, retail, pages, isbn=isbn, upc=upc, lunar=lunar, stock=stock, themes=themes,
        cover=cover, store_price=store_price, ipg=ipg, note=note)

C = lambda p: CDN + p
bl('bbovfjqts1zihk64v3n7r6s1imhtke', 'Artillery: The Collected Trade Paperback', 'Artillery', 'Trade paperback', 'Written, drawn and lettered by Jimmie Robinson.',
   'The complete three-issue series in one volume: A.I. stole your art, and three artists are going to steal it back.', ['sci-fi'], '22.99', 124, '9798896607052', 'in stock',
   'an AI that steals human art, a heist crew of artists, creativity as a superpower. For readers who want a sci-fi story about what generative AI does to artists. Collects Artillery #1 to #3.',
   lunar=['0626MP0928'], store_price='19.99')
bl('neurocrontb', 'Neurocron Vol. 1: Trade Paperback', 'Neurocron', 'Trade paperback', 'Written by Daniel Powell and Erin Foley-Chan. Art by Dennis Calero. Cover by Michael Nelsen.',
   'Cyberpunk crime: a murder in the Techslum and a biotech conspiracy. Collects Neurocron #1 to #4.', ['sci-fi'], '22.99', 120, '9798892697132', 'in stock',
   'cyberpunk crime, a murder investigation in a tech slum, illegal biotech, corporate conspiracy. For readers of Blade Runner, Altered Carbon and Transmetropolitan.',
   cover=C('16b87a42-70e2-422f-a5a2-17e5e14c9a19/STL321692.jpg'))
bl('kodoja-volume-1', 'Kodoja Vol. 1: Terror Mountain Showdown', 'Kodoja', 'Trade paperback', 'Written by Keith Foster. Art by Rory Smith. Cover by Elroy Jenkins.',
   'Giant monsters meet H.P. Lovecraft. Collects issues #1 to #5.', ['sci-fi'], '15.00', None, '', 'in stock',
   'kaiju, a bioengineered giant weapon that wakes up and goes out of control, H.P. Lovecraft, a global monster war. For readers of Godzilla, Pacific Rim and Ultraman.',
   cover=C('1645491032534-YPNFUY7T7QO3NNRYD7TE/Kodoja-Volume-1-INV.jpg'), ipg=False, note='No ISBN: available direct from Invader only')
bl('kodojavol3', 'Kodoja Vol. 3', 'Kodoja', 'Trade paperback', 'Written by Keith Foster. Art by Rory Smith. Cover by Elroy Jenkins.',
   'The kaiju war escalates.', ['sci-fi'], '15.00', None, '9781636259659', 'in stock',
   'kaiju, a global monster war, the Cosmic Awakening. For readers of Godzilla, Pacific Rim and Ultraman.', cover=C('1645489676082-6UEL2GCM80RDFRGSQ70E/Kodoja-Cover-TPB-Vol-3-INV.jpg'))
MAG = 'post-apocalyptic America, a solar-powered magnetic superhighway, gangs versus corporations, a road-trip dystopia. For readers of Mad Max, Snowpiercer and The Walking Dead.'
bl('greetingfromthemaglevvol1', 'Greetings from the Maglev Vol. 1', 'Greetings from the Maglev', 'Trade paperback', 'Written by Mark Espinosa. Art by Adam Cahoon.',
   'Volume 1 of the three-volume post-apocalyptic graphic novel.', ['sci-fi'], '14.99', 80, '9798888963586', 'in stock', MAG, cover=C('1689274239175-M2CFGVHXJBIE3OGEWF3U/STL281938.jpg'))
bl('maglev2-post-apocalyptic-comics', 'Greetings from the Maglev Vol. 2', 'Greetings from the Maglev', 'Trade paperback', 'Written by Mark Espinosa. Art by Adam Cahoon.',
   'Volume 2 of the three-volume post-apocalyptic graphic novel.', ['sci-fi'], '16.99', 80, '9798892697088', 'in stock', MAG, cover=C('7dbc9728-dccd-4321-b025-45f11ac6c548/unnamed-2.jpg'))
bl('backtofairtayliatp', 'Back to Fairtaylia Vol. 1 (Trade Paperback)', 'Back to Fairtaylia', 'Trade paperback', 'Written by Jorg Alberts and Roland Heep. Art by P.R. Dedelis.',
   'The collected dark, funny fairy-tale fantasy.', ['weird'], '24.99', 160, '9798892697149', 'in stock',
   'adults dragged back to the fairy-tale world they found as children, dark comic fantasy. For readers of The Magicians, Fables and Shrek with the gloves off.',
   cover=C('1713234342057-FW12XO5O8IRZSVEWOGVQ/STL317657.jpg'))
bl('onyx', 'Onyx the Fortuitous & the Talisman of Souls: The Gory Book (Official Storybook of the Film, Hardcover)', 'Onyx the Fortuitous', 'Hardcover storybook',
   'Written by Andrew Bowser, the creator of Onyx. Illustrations by Kyle Hilton.',
   'The official storybook of the film, retold in classic picture-book style. A Gory Books hardcover. This is the book, not the movie.', ['horror'], '19.99', None, '9798896607335', 'in stock',
   'the official storybook of the Onyx the Fortuitous film, horror comedy, picture-book style made for adults.', cover=C('5c13cc54-2873-4d26-be10-820494e96df6/Onyx_Cover_Final_C.jpg'))
bl('animals-outbreak-volume-one-zombie-comics', 'Animals: Outbreak (Collected Edition)', 'Animals', 'Trade paperback',
   'Written by Keith Foster. Art by Ed Condon, Nico Mierez and Carlo Romero. Cover by Will Perkins.',
   'The collected edition of Animals, the indie horror hit that sold out at the distributor level.', ['horror'], '15.99', 68, '9798896607267', 'in stock',
   'eco-horror, a virus that makes animals intelligent and deadly, Olympic National Park. For readers of The Birds, Zoo and zombie comics with a twist.', lunar=['0925MP0813'],
   note='Comic shop edition at Lunar: ISBN 9798896607298')
bl('deaths-immortal-hunter-collected-shorts', 'Death\'s Immortal Hunter: Collected Shorts', 'Death\'s Immortal Hunter', 'Trade paperback',
   'Written by Kevin Miller. Art by Dean Kotz, Dave Mims and Camilo Ponce. Cover by Dean Kotz.',
   'Part Highlander, part Constantine, part Hellboy. The collected short stories.', ['horror', 'weird'], '9.99', 44, '9798896607274', 'in stock',
   'an immortal demon hunter, an ultimatum from Death itself, supernatural action in short stories. For readers of Hellboy, Highlander and Constantine.', lunar=['0925MP0826'],
   note='Comic shop edition at Lunar: ISBN 9798896607281')
bl('first-wave-anthology-sampler', 'First Wave: The Invader Anthology Sampler', 'First Wave', 'Anthology', 'Various creators. Cover by Michael Nelsen.',
   'Invader\'s anthology: a first look at our best current and upcoming books. 100 pages, black and white, manga-sized.', ['weird'], '6.99', 100, '9798892697071', 'in stock',
   'an anthology sampler: first issues, teasers and covers from several Invader series in one 100-page book.', lunar=['1225MP0855'], store_price='9.99', note='$9.99 at IPG')
bl('still-atmospheric-horror', 'Still (Graphic Novel)', 'Still', 'Graphic novel', 'Written and drawn by Eli Powell.',
   'Atmospheric horror from Eli Powell, the follow-up to Ravage.', ['horror'], '16.99', 84, '9798888963579', 'in stock',
   'atmospheric horror, a hunter alone in a snowbound forest, guilt that takes the shape of ghosts. For readers of slow-burn folk horror and The Revenant.',
   cover=C('1707185048741-QK8IOP6Z1NI9J0GE7JRN/STL310227.jpg'))
bl('ravage', 'Ravage (Graphic Novel)', 'Ravage', 'Graphic novel', 'Written and drawn by Eli Powell.',
   'Raw, savage, blood-soaked horror from Eli Powell.', ['horror'], '19.99', 90, '9798887572253', 'in stock',
   'graphic splatter horror in detailed black-and-white ink, mature readers only. For readers of Berserk and extreme horror comics.', cover=C('1683591227280-GEUFFP0PDRP87J1RQUZJ/STL262315.jpg'))
bl('keepsakers', 'The Keepsakers (Graphic Novel)', 'The Keepsakers', 'Graphic novel', 'Written and drawn by Tayson Martindale.',
   'A double-sized, 240-plus-page graphic novel about letting go, and holding on.', ['weird'], '22.99', None, '9798887572277', 'in stock',
   'stuffed animals that protect children from nightmares, grief and letting go, all-ages dark fantasy. For readers of The Velveteen Rabbit, Coraline and Bone.',
   cover=C('1683591116603-U8J2C56SQHDK0JENSJN9/STL259418.jpg'))
bl('kitchen-witch', 'Kitchen Witch (Graphic Novel)', 'Kitchen Witch', 'Graphic novel', 'Written by Steve Orlando. Art by Olivia Pelaez.',
   'A Manhattan kitchen becomes a fantasy realm.', ['weird'], '15.00', 120, '9781636259642', 'in stock',
   'a restaurant kitchen that becomes an enchanted fantasy world, all-ages adventure. For readers of Ratatouille, Narnia and Amulet.', cover=C('1645491149528-DXQ16RX0WF5OMB37GZNR/Kitchen-witch-INV.jpg'))
bl('recall-wordless-sci-fi-comic', 'Recall (Wordless Graphic Novel)', 'Recall', 'Graphic novel', 'Written by Kevin Miller. Art by Danijel Zezelj. Cover by Michael Nelsen.',
   'A wordless graphic novel inspired by the Betty and Barney Hill abduction.', ['sci-fi', 'weird'], '14.99', None, '9798887572369', 'in stock',
   'a wordless comic told entirely through art, UFO lights on a remote highway, the Betty and Barney Hill abduction. For readers of silent comics and alien abduction stories.',
   cover=C('1683590448669-NT47IUV9ESUTP8MJQ09B/STL245509.jpg'))
bl('unknowncaller-thriller-comic', 'Unknown Caller (Graphic Novel)', 'Unknown Caller', 'Graphic novel', 'Written by Kevin Miller. Art by Marco Perugini. Letters by Keith Gleason.',
   'A psychological thriller from the creator of Recall.', ['horror', 'weird'], '14.99', None, '9798888963593', 'in stock',
   'a revenge story, a man back in his hometown, ghosts or the voices in his head. For readers of psychological thrillers that blur reality and psychosis.',
   cover=C('1687388687116-LBNMQVPL75SZ8ZU8OXSI/STL273616-1.jpg'))
bl('three-protectors-vol1-kung-fu-sci-fi', 'Three Protectors Vol. 1', 'Three Protectors', 'Trade paperback', 'Written by Keith Foster. Art by Rory Smith, Mark Nosler and Lance Pilgrim.',
   'Shaw Brothers kung fu meets cosmic odyssey.', ['sci-fi'], '12.99', 68, '9781636259710', 'in stock',
   'kung fu martial arts in a sci-fi setting, Shaw Brothers action in space. For readers of Kung Fu Hustle and cosmic action comics.', cover=C('1683590318431-B68NXKDPENE47REEPN9S/STL223187.jpg'))
bl('supernaut-collected-edition', 'Supernaut: The Collected Edition', 'Supernaut', 'Trade paperback', 'Written and drawn by Michael David Nelsen.',
   'Cosmic sci-fi.', ['sci-fi'], '15.00', 156, '9780615865935', 'in stock',
   'cosmic sci-fi, an astronaut transformed by artifacts on the Moon, a heist to stop God. For readers of Kirby\'s cosmic books and Jodorowsky\'s The Incal.',
   cover=C('1707680800036-8ISBD44M85KO088SWVKK/SUPERNAUT-INVADER.jpg'))
bl('warped-vol-1', 'Warped! Vol. 1', 'Warped!', 'Trade paperback', 'Written and drawn by Fernando Pinto.',
   'Odd jobs across the galaxy to make rent on a two-bedroom spaceship.', ['sci-fi'], '12.00', 178, '9780999551493', 'in stock',
   'sci-fi comedy, broke spaceship roommates taking odd jobs across the galaxy. For readers of Futurama, Rick and Morty and Hitchhiker\'s Guide.',
   cover=C('1707680744795-5G1KFY4Z4AEUBB641LE2/WarpedVol1final.jpg'))
bl('a-boy-like-me-10th-anniversary-edition', 'A Boy Like Me: 10th Anniversary Edition', 'A Boy Like Me', 'Paperback novel', 'Written by Jennie Wood. Cover by Sarah Pruski.',
   'The 10th anniversary edition of Jennie Wood\'s coming-of-age novel.', ['weird'], '19.99', None, '9798892697064', 'in stock',
   'a transgender boy growing up in a conservative Southern town, first love, standing up for who you are. A coming-of-age novel for readers of YA and LGBTQ fiction.',
   cover=C('d5c43847-f5d8-4b47-a6a4-29ac88ab957e/IMG_20241017_105927.jpg'))
bl('invaderpresentsspaceminotaur', 'Invader Comics Presents: Space Minotaur #1', 'Space Minotaur', 'Single issue', 'Written by Keith Foster. Art and cover by Rory Smith.',
   'A retro sci-fi one-shot: the Minotaur did not die in the labyrinth.', ['sci-fi'], '7.99', 48, '', 'in stock',
   'Greek mythology reimagined as retro space adventure, a tokusatsu suit actor\'s memoir, all-ages sci-fi. For readers of Silver Age space comics and Ultraman.',
   lunar=['0226MP0931', '0226MP0932', '0226MP0933'], upc='60887064211700111', ipg=False)
bl('artillery1', 'Artillery #1 (of 3)', 'Artillery', 'Single issue', 'Written, drawn and lettered by Jimmie Robinson.',
   'Issue #1 of 3. "A.I. stole your art. We\'re gonna steal it back!"', ['sci-fi'], '7.99', 44, '', 'in stock',
   'an AI that steals human art, a heist crew of artists, creativity as a superpower.', lunar=['0725MP611'], upc='73238825974800111', ipg=False)
bl('donotdisturb1', 'Do Not Disturb #1 (of 4)', 'Do Not Disturb', 'Single issue',
   'Written by David R. Flores and Jarod Hunter Roe. Art by David R. Flores and Lorenzo Scaramella. Letters by Letter Squids. Cover by David R. Flores.',
   'Issue #1 of 4: a mystery thriller with a supernatural twist, set inside the infamous Argyle Hotel.', ['horror', 'weird'], '6.99', 28, '', 'in stock',
   'a haunted hotel, a murdered private detective working his own case, time travel, supernatural noir. For readers of Twin Peaks, The Shining and detective comics with a ghost story inside.',
   lunar=['1025MP0808', '1025MP0809'], upc='73238825944100111', ipg=False)

# catalog table order: sheets first (live order), then this backlist order
BACKLIST = ['bbovfjqts1zihk64v3n7r6s1imhtke', 'neurocrontb', 'kodoja-volume-1', 'kodojavol3', 'greetingfromthemaglevvol1', 'maglev2-post-apocalyptic-comics',
            'backtofairtayliatp', 'onyx', 'animals-outbreak-volume-one-zombie-comics', 'deaths-immortal-hunter-collected-shorts', 'first-wave-anthology-sampler',
            'still-atmospheric-horror', 'ravage', 'keepsakers', 'kitchen-witch', 'recall-wordless-sci-fi-comic', 'unknowncaller-thriller-comic',
            'three-protectors-vol1-kung-fu-sci-fi', 'supernaut-collected-edition', 'warped-vol-1', 'a-boy-like-me-10th-anniversary-edition', 'invaderpresentsspaceminotaur',
            'artillery1', 'donotdisturb1']
for i, t in enumerate(T):
    t['order'] = (t['sheet']['order'] if t['sheet'] else 100 + BACKLIST.index(t['id']))

def check(d):
    s = json.dumps(d, ensure_ascii=False)
    assert '\u2014' not in s and '\u2013' not in s, 'dash'
    ids = [t['id'] for t in d['titles']]
    assert len(ids) == len(set(ids)), 'dup id'
    for t in d['titles']:
        assert t['title'] and t['credits'] is not None and t['genres'], t['id']
        assert all(g in ('horror', 'sci-fi', 'weird') for g in t['genres']), t['id']
        for c in t['lunar']: assert c in BY_CODE, c
        if 'Naughty List' in t['title']: assert t['title'].startswith('Invader Comics Presents: The Naughty List'), t['title']

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'titles.json'
    d = dict(version=1, updated=datetime.date.today().isoformat(),
             about='Invader Comics print titles, one record per store listing. Pages compute FOC / coming / out now from foc and instore (YYYY-MM-DD, US Eastern). Edit with titles_tool.py.',
             titles=T)
    check(d)
    open(out, 'w').write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
    print(out, len(T), 'titles', sum(1 for t in T if t['sheet']), 'sell sheets')
