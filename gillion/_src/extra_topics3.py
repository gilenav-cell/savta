# Batch 4: more kinds of Closest question, plus a few more one-off Rare topics.
KGROUP.update({'k-len-state': 'wordlen', 'k-len-country': 'wordlen', 'k-len-elem': 'wordlen', 'k-len-pres': 'wordlen'})
def letters_n(s): return len(re.sub(r'[^A-Za-z]', '', s))
fmt_let = lambda v: f'{int(v)} letters'
closest("Name a US state whose name has closest to 13 letters (spaces don't count)", ST, 'k-len-state', 'state', 13, '13 letters',
        {i: [letters_n(s_['name'])] for i, s_ in enumerate(states)}, fmt_let, 'abs', 8)
closest("Name a country whose name has closest to 15 letters (spaces don't count)", GEO, 'k-len-country', 'country', 15, '15 letters',
        {i: [letters_n(c['names'][0])] for i, c in enumerate(countries)}, fmt_let, 'abs', 9)
closest('Name a chemical element whose name has closest to 13 letters', SCI, 'k-len-elem', 'elem', 13, '13 letters',
        {i: [letters_n(e)] for i, e in enumerate(efame)}, fmt_let, 'abs', 8)
closest('Name a US president whose last name has closest to 10 letters', PR, 'k-len-pres', 'pres', 10, '10 letters',
        {i: [letters_n(last(p))] for i, p in enumerate(pres)}, fmt_let, 'abs', 6)

nbc = {}
for i, c in enumerate(countries):
    nb = [x for x in c['nb'] if x in ISO_IDX and {c['iso'], x} != {'US', 'CU'}]
    nbc[i] = [len(nb)]
closest('Name a country that shares a land border with closest to 7 other countries', GEO, 'k-borders', 'country', 7, '7 neighbors', nbc,
        lambda v: f'{int(v)} neighbors', 'abs', 7)

TVS = {'Friends': 10, 'The Office': 9, 'Seinfeld': 9, 'Game of Thrones': 8, 'Breaking Bad': 5, 'Lost': 6, 'How I Met Your Mother': 9,
       'The Big Bang Theory': 12, 'Modern Family': 11, 'Parks and Recreation': 7, 'The Sopranos': 6, 'Mad Men': 7, 'The Wire': 5, 'Cheers': 11,
       'Frasier': 11, 'M*A*S*H': 11, 'Full House': 8, 'The Fresh Prince of Bel-Air': 6, 'Scrubs': 9, '30 Rock': 7, 'Gilmore Girls': 7,
       'Gossip Girl': 6, 'One Tree Hill': 9, 'The O.C.': 4, 'Dexter': 8, 'Glee': 6, 'Suits': 9, 'House': 8, 'ER': 15, 'The West Wing': 7,
       'Sex and the City': 6, 'The Walking Dead': 11, 'Succession': 4, "Schitt's Creek": 6, 'Brooklyn Nine-Nine': 8, 'New Girl': 7,
       'Community': 6, 'Entourage': 8, 'Desperate Housewives': 8, 'Prison Break': 5, 'Buffy the Vampire Slayer': 7, "Dawson's Creek": 6,
       "That '70s Show": 8, 'Everybody Loves Raymond': 9, 'Will & Grace': 11, 'The X-Files': 11, 'The Golden Girls': 7, 'Home Improvement': 8,
       'Boy Meets World': 7, 'This Is Us': 6, 'Ozark': 4, 'The Crown': 6, 'Jersey Shore': 6, 'Arrested Development': 5, 'Stranger Things': 5}
TI = _idx('tvshow'); assert all(k in TI for k in TVS), [k for k in TVS if k not in TI]
for t in [4, 7, 10, 13]:
    closest(f'Name a finished hit TV show that ran for closest to {t} seasons', POP, 'k-tvseasons', 'tvshow', t, f'{t} seasons',
            {TI[k]: [v] for k, v in TVS.items()}, lambda v: f'{int(v)} seasons', 'abs', 8)

JER = numlist('jersey', """
Michael Jordan|jordan|mj;23
LeBron James|lebron;23,6
Tom Brady|brady;12
Kobe Bryant|kobe;24,8
Wayne Gretzky|gretzky;99
Babe Ruth;3
Patrick Mahomes|mahomes;15
Stephen Curry|steph curry|curry|steph;30
Derek Jeter|jeter;2
Jackie Robinson;42
Peyton Manning;18
Shaquille O'Neal|shaq;34,32
Magic Johnson|magic;32
Larry Bird|bird;33
Lionel Messi|messi;10
Cristiano Ronaldo|ronaldo;7
Pele;10
Jerry Rice;80
Barry Sanders;20
Walter Payton;34
Emmitt Smith;22
Joe Montana|montana;16
Dan Marino|marino;13
Brett Favre|favre;4
Aaron Rodgers|rodgers;12,8
Drew Brees|brees;9
Mickey Mantle|mantle;7
Lou Gehrig;4
Hank Aaron;44
Willie Mays;24
Ken Griffey Jr.|griffey|ken griffey;24
Kevin Durant|durant|kd;35,7
Tim Duncan|duncan;21
Dirk Nowitzki|dirk;41
Allen Iverson|iverson;3
Kareem Abdul-Jabbar|kareem;33
Bill Russell;6
Wilt Chamberlain|wilt;13
Giannis Antetokounmpo|giannis;34
Nikola Jokic|jokic;15
Luka Doncic|luka;77
Sidney Crosby|crosby;87
Alex Ovechkin|ovechkin;8
Mario Lemieux|lemieux;66
Lawrence Taylor;56
Ray Lewis;52
Rob Gronkowski|gronk;87
Travis Kelce|kelce;87
Deion Sanders|deion;21
Mike Trout|trout;27
Shohei Ohtani|ohtani;17
Aaron Judge|judge;99
David Ortiz|big papi|ortiz;34
Cal Ripken Jr.|cal ripken|ripken;8
Randy Moss|moss;84
Terrell Owens;81
Eli Manning;10
Josh Allen;17
Lamar Jackson|lamar;8
Joe Burrow|burrow;9
Jalen Hurts|hurts;1
Caitlin Clark;22
Tony Romo|romo;9
Dak Prescott|dak;4
Russell Wilson;3
Cam Newton;1
Michael Vick|vick;7
John Elway|elway;7
Troy Aikman|aikman;8
Ben Roethlisberger|roethlisberger|big ben;7
Joe Namath|namath;12
Jim Brown;32
Adrian Peterson;28
Marshawn Lynch;24
Derrick Henry;22
Odell Beckham Jr.|odell beckham|obj|odell;13
Reggie White;92
Bruce Smith;78
J.J. Watt|jj watt|watt;99
Aaron Donald;99
Dwyane Wade|wade|dwayne wade;3
Chris Paul|cp3;3
Paul Pierce;34
Scottie Pippen|pippen;33
Dennis Rodman|rodman;91
Charles Barkley|barkley;34
Hakeem Olajuwon|hakeem;34
Patrick Ewing|ewing;33
David Robinson;50
Karl Malone;32
John Stockton|stockton;12
Steve Nash;13
Kawhi Leonard|kawhi;2
Jayson Tatum|tatum;0
Russell Westbrook|westbrook;0
Damian Lillard|lillard|dame;0
Ja Morant;12
Victor Wembanyama|wemby|wembanyama;1
Derrick Rose;1
Vince Carter;15
Ichiro Suzuki|ichiro;51
Barry Bonds|bonds;25
Mark McGwire|mcgwire;25
Sammy Sosa|sosa;21
Alex Rodriguez|a rod|arod;13
Albert Pujols|pujols;5
Mariano Rivera|rivera;42
Roberto Clemente|clemente;21
Ted Williams;9
Joe DiMaggio|dimaggio;5
Nolan Ryan;34
Pete Rose;14
Mookie Betts;50
Bobby Orr;4
Gordie Howe;9
Connor McDavid|mcdavid;97
Mia Hamm;9
Alex Morgan;13
Tony Gwynn;19
Carmelo Anthony|carmelo|melo;15,7
Kevin Garnett|garnett|kg;21,5
""", SP)
for t in [20, 40, 50, 75, 90]:
    closest(f'Name a famous athlete whose jersey number is closest to {t}', SP, 'k-jersey', 'jersey', t, f'No. {t}', JER, lambda v: f'No. {int(v)}', 'abs', 25)

MT = numlist('mountain', """
Mount Everest|everest;29032
Mount Kilimanjaro|kilimanjaro;19341
Denali|mount mckinley|mckinley;20310
K2;28251
Mount Fuji|fuji;12388
Matterhorn|the matterhorn;14692
Mount Rainier|rainier;14411
Mount St. Helens|mt st helens|st helens;8363
Pikes Peak;14115
Mont Blanc;15777
Mount Olympus|olympus;9570
Mount Rushmore|rushmore;5725
Mount Vesuvius|vesuvius;4203
Mount Washington;6288
Mount Whitney|whitney;14505
Mount Hood;11249
Mauna Kea;13803
Mount Etna|etna;11000
Mount Mitchell;6684
Aconcagua;22837
Mount Elbrus|elbrus;18510
Mount Shasta|shasta;14179
Half Dome;8839
Mount Sinai|sinai;7497
Ben Nevis;4413
Mount Kenya;17057
Mount Ararat|ararat;16854
Mount Logan;19551
Mount Cook|aoraki;12218
Mount Katahdin|katahdin;5269
Mount Rogers;5729
Mount Elbert;14440
Annapurna;26545
Kangchenjunga;28169
Lhotse;27940
Table Mountain;3558
Stone Mountain;1686
Mauna Loa;13679
Mount Kosciuszko|kosciuszko;7310
Vinson Massif|mount vinson|vinson;16050
""", MIX)
for t, s in [(6000, '6,000 feet'), (14000, '14,000 feet'), (20000, '20,000 feet')]:
    closest(f'Name a famous mountain about {s} high (closest wins)', MIX, 'k-mountain', 'mountain', t, s, MT, lambda v: f'about {v:,.0f} ft', 'ratio', 2.5)

WAR = numlist('war', """
World War II|ww2|wwii|world war 2|second world war;1945
Civil War|american civil war|the civil war;1865
World War I|ww1|wwi|world war 1|first world war;1918
Vietnam War|vietnam;1975
Revolutionary War|american revolution|the revolution|war of independence|revolution;1783
Iraq War|iraq;2011
War in Afghanistan|afghanistan|afghanistan war;2021
Korean War|korea;1953
War of 1812;1815
Gulf War|desert storm|persian gulf war|operation desert storm;1991
Cold War;1991
Spanish-American War|spanish american war;1898
Mexican-American War|mexican american war|mexican war;1848
""", MIX)
for t in [1830, 1900, 1930, 1985]:
    closest(f'Name a war the United States was part of that ended closest to {t}', MIX, 'k-war', 'war', t, str(t), WAR, lambda v: f'ended {int(v)}', 'abs', 60)

add_ds('continent', [('Asia', []), ('Africa', []), ('Europe', []), ('North America', []), ('South America', []), ('Australia', ['oceania', 'australia and oceania']), ('Antarctica', [])])
C_AREA = [44.6, 30.4, 10.2, 24.7, 17.8, 8.5, 14.2]
C_POP = [4800, 1500, 745, 610, 440, 46, None]
for t, s in [(20, '20 million km²'), (40, '40 million km²')]:
    closest(f'Name the continent with a land area closest to {s}', GEO, 'k-cont-area', 'continent', t, s, {i: [v] for i, v in enumerate(C_AREA)},
            lambda v: f'about {v:g}M km²', 'ratio', 4)
for t, s in [(1000, '1 billion'), (50, '50 million')]:
    closest(f'Name the continent with a population closest to {s} people', GEO, 'k-cont-pop', 'continent', t, s, {i: [v] for i, v in enumerate(C_POP) if v},
            lambda v: (f'about {v/1000:g} billion' if v >= 1000 else f'about {v:g} million'), 'ratio', 5)

add_ds('hpbook', [("Sorcerer's Stone", ['philosophers stone', 'harry potter and the sorcerers stone', 'sorcerers stone', 'the sorcerers stone', 'book 1']),
                  ('Chamber of Secrets', ['the chamber of secrets', 'harry potter and the chamber of secrets', 'book 2']),
                  ('Prisoner of Azkaban', ['the prisoner of azkaban', 'azkaban', 'harry potter and the prisoner of azkaban', 'book 3']),
                  ('Goblet of Fire', ['the goblet of fire', 'harry potter and the goblet of fire', 'book 4']),
                  ('Order of the Phoenix', ['the order of the phoenix', 'harry potter and the order of the phoenix', 'book 5']),
                  ('Half-Blood Prince', ['the half blood prince', 'half blood prince', 'harry potter and the half blood prince', 'book 6']),
                  ('Deathly Hallows', ['the deathly hallows', 'harry potter and the deathly hallows', 'book 7'])])
closest('Name the Harry Potter book first published closest to 2002', POP, 'k-hpbook', 'hpbook', 2002, '2002',
        dict(enumerate([[1997], [1998], [1999], [2000], [2003], [2005], [2007]])), fmt_yr, 'abs', 8)
closest('Name the Harry Potter movie released closest to 2006', POP, 'k-hpmovie', 'hpbook', 2006, '2006',
        dict(enumerate([[2001], [2002], [2004], [2005], [2007], [2009], [2010, 2011]])), fmt_yr, 'abs', 8)

RVA = numlist('rvacity', """
New York|nyc|new york city;286
Los Angeles|la;2280
Chicago;617
Houston;1159
Phoenix;1956
Philadelphia|philly;207
San Antonio;1332
San Diego;2251
Dallas;1139
Jacksonville;554
Austin;1264
Columbus;342
Charlotte;247
Indianapolis|indy;493
San Francisco|sf;2435
Seattle;2350
Denver;1487
Washington, D.C.|washington|dc|washington dc;95
Nashville;524
Oklahoma City|okc;1121
El Paso;1690
Boston;474
Portland;2369
Detroit;443
Las Vegas|vegas;2071
Memphis;719
Louisville;455
Baltimore;128
Albuquerque;1627
Milwaukee;668
Tucson;1922
Sacramento;2373
Atlanta;469
Miami;829
Omaha;1017
Raleigh;139
Kansas City;933
Virginia Beach;95
Tampa;724
Minneapolis;965
Cleveland;354
New Orleans;894
Honolulu;4825
Orlando;663
Cincinnati;397
Pittsburgh;241
Fort Worth;1168
San Jose;2414
Tulsa;1027
""", GEO)
for t, s in [(250, '250'), (500, '500'), (1000, '1,000'), (2000, '2,000')]:
    closest(f'Name a major US city about {s} miles from Richmond, Virginia, in a straight line (closest wins)', GEO, 'k-rva', 'rvacity', t, f'{s} miles', RVA,
            lambda v: f'{v:,.0f} miles', 'ratio', 2.5)

# ── A few more one-off Rare topics ──
simple('sandwich', """
BLT
Grilled cheese
Peanut butter and jelly|pb&j|pbj|pb and j
Club|club sandwich
Reuben
Philly cheesesteak|cheesesteak
Turkey|turkey sandwich
Ham and cheese|ham
Tuna|tuna salad|tuna melt
Chicken|chicken sandwich|fried chicken sandwich
Italian sub|italian|sub|hoagie
Meatball sub|meatball
Egg salad
French dip
Cuban|cubano
Hamburger|burger|cheeseburger
Pulled pork|barbecue|bbq
Po' boy|po boy|poboy
Banh mi
Chicken salad
Roast beef
Sloppy joe
Monte Cristo
Gyro
Panini
Lobster roll
Pastrami|pastrami on rye
Patty melt
Muffuletta
Fluffernutter
Croque monsieur
Bologna|baloney
Caprese
Falafel
Torta
""", ['Name a kind of sandwich'], FOOD)
simple('soup', """
Chicken noodle
Tomato
Clam chowder|chowder
Minestrone
French onion
Broccoli cheddar|broccoli cheese
Potato|loaded potato|baked potato
Vegetable|veggie
Chili
Ramen
Pho
Miso
Tortilla|chicken tortilla
Lentil
Split pea|pea
Beef stew|stew|beef
Gumbo
Wonton
Egg drop
Butternut squash|squash
Italian wedding|wedding
Cream of mushroom|mushroom
Gazpacho
Matzo ball
Lobster bisque|bisque
Black bean
Hot and sour
Borscht
Corn chowder
Chicken and rice
Pozole
Tom yum
Menudo
Vichyssoise
Mulligatawny
""", ['Name a kind of soup'], FOOD)
simple('color', """
Red
Blue
Green
Yellow
Purple
Orange
Pink
Black
White
Brown
Gray|grey
Teal
Turquoise
Maroon
Navy|navy blue
Gold
Silver
Violet
Indigo
Magenta
Lavender
Beige
Tan
Burgundy
Cyan
Lime|lime green
Olive
Coral
Salmon
Peach
Mint|mint green
Crimson
Scarlet
Aqua
Fuchsia
Periwinkle
Mauve
Chartreuse
Khaki
Ivory
Cream
Plum
Rose
Amber
Emerald
Sky blue|baby blue
Royal blue
Forest green
Hot pink
Burnt orange
Mustard
Charcoal
Taupe
Sienna|burnt sienna
Cerulean
Vermilion
Ochre
""", ['Name a color'], MIX)
simple('tree', """
Oak
Maple
Pine
Palm
Birch
Willow|weeping willow
Cherry|cherry blossom
Apple
Redwood
Christmas tree|fir|douglas fir|fraser fir
Cedar
Elm
Dogwood
Magnolia
Spruce
Sequoia
Aspen
Walnut
Hickory
Ash
Cypress
Poplar|tulip poplar
Sycamore
Beech
Pecan
Chestnut
Eucalyptus
Olive
Banyan
Baobab
Hemlock
Juniper
Mahogany
Teak
Ginkgo
Crape myrtle|crepe myrtle
Holly
Redbud
Locust
Cottonwood
Sassafras
Joshua tree
Bonsai
Mangrove
Larch
Yew
Alder
Linden
""", ['Name a kind of tree'], MIX)
simple('insect', """
Ant
Bee|honeybee|bumblebee
Fly|housefly
Mosquito
Butterfly
Ladybug
Grasshopper
Cockroach|roach
Beetle
Wasp
Moth
Dragonfly
Cricket
Firefly|lightning bug
Flea
Termite
Praying mantis|mantis
Stink bug
Hornet
Cicada
Caterpillar
Gnat
Bed bug|bedbug
Yellow jacket
Fruit fly
June bug
Locust
Earwig
Aphid
Weevil
Lice|louse
Silverfish
Katydid
Stick bug|walking stick
Mayfly
Horsefly
Lanternfly|spotted lanternfly
Dung beetle
Monarch|monarch butterfly
""", ['Name an insect'], MIX)
simple('dino', """
T. rex|tyrannosaurus rex|tyrannosaurus|t rex|trex
Triceratops
Velociraptor|raptor
Stegosaurus
Brontosaurus
Pterodactyl
Brachiosaurus
Spinosaurus
Ankylosaurus
Diplodocus
Apatosaurus
Allosaurus
Dilophosaurus
Iguanodon
Parasaurolophus
Giganotosaurus
Mosasaurus
Archaeopteryx
Pachycephalosaurus
Carnotaurus
Compsognathus|compy
Gallimimus
Utahraptor
Therizinosaurus
Baryonyx
Pteranodon
Argentinosaurus
Styracosaurus
Oviraptor
Deinonychus
Megalosaurus
Protoceratops
Plesiosaurus|plesiosaur
""", ['Name a dinosaur (famous prehistoric reptiles count)'], SCI)
simple('organ', """
Heart
Brain
Lungs|lung
Liver
Kidneys|kidney
Stomach
Skin
Intestines|small intestine|large intestine|intestine|colon
Eyes|eye
Pancreas
Bladder
Spleen
Gallbladder
Appendix
Esophagus
Thyroid
Tongue
Ears|ear
Uterus
Ovaries|ovary
Prostate
Trachea|windpipe
Diaphragm
Adrenal glands|adrenal gland|adrenals
Pituitary gland|pituitary
Thymus
Larynx|voice box
Testes|testicles
""", ['Name an organ in the human body'], SCI)
simple('subject', """
Math|mathematics
English
Science
History
Art
Music
Gym|pe|physical education|p e
Biology
Chemistry
Physics
Spanish
Algebra
Geometry
Social studies
Reading
Geography
Computer science|computers|coding
French
Calculus
Health
Drama|theater|theatre
Economics|econ
Government|civics
Psychology
Band
Choir|chorus
Home economics|home ec
Shop|woodshop|wood shop
Latin
Literature
Writing
Statistics|stats
Trigonometry|trig
Anatomy
Earth science
Typing|keyboarding
Driver's ed|drivers ed|drivers education
Philosophy
German
Astronomy
Journalism
Spelling
""", ['Name a school subject'], MIX)
simple('cardgame', """
Poker|texas hold em|texas holdem
Blackjack|21
Solitaire
Uno
Go Fish
War
Spades
Hearts
Rummy|gin rummy|gin
Crazy Eights
Bridge
Old Maid
Euchre
Speed
Slapjack
Cribbage
Spoons
Pinochle
Canasta
BS|bullshit|cheat|i doubt it
Egyptian Rat Screw|ers|egyptian ratscrew
Phase 10
Skip-Bo|skip bo
Baccarat
Kings in the Corner
Garbage|trash
Nertz|nerts
Snap
Golf
Pitch
Rook
President|scum
Exploding Kittens
Cards Against Humanity
Magic: The Gathering|magic the gathering|magic
Hand and Foot
Mao
""", ['Name a card game'], MIX)
simple('dance', """
Ballet
Salsa
Hip hop|hip-hop
Tap
Waltz
Tango
Ballroom
Swing
Jazz
Line dancing|line dance
Breakdancing|breaking|break dancing
Macarena
Square dancing|square dance
Cha-cha|cha cha|cha cha slide
Electric Slide
Twerking|twerk
Foxtrot
Polka
Disco
Belly dancing|belly dance
Moonwalk
The Twist|twist
Contemporary
Modern
Country two-step|two step|two-step
Samba
Rumba
Merengue
Bachata
Flamenco
Irish step dance|irish dancing|river dance|riverdance
Hula
Charleston
Jitterbug
Quickstep
Conga|conga line
Cupid Shuffle
The Worm|worm
The Robot|robot
Floss|the floss
Limbo
Chicken Dance
Hokey Pokey
Dougie|the dougie
Running Man
Lindy Hop
Mambo
Zumba
Pole dancing?
""".replace("Pole dancing? \n", ""), ['Name a dance or dance style'], MIX)
