# Batch 8: more Closest kinds, plus alternate targets so a subject that comes back in a later cycle asks a different number.
EV = numlist('eventyear', """
Moon landing|apollo 11|first moon landing|man on the moon|moon walk;1969
Titanic sinks|titanic|sinking of the titanic;1912
September 11 attacks|9/11|911|september 11|sept 11|9 11;2001
Declaration of Independence signed|declaration of independence|july 4 1776|independence day;1776
JFK assassinated|jfk assassination|kennedy assassination|jfk shot|jfk;1963
Pearl Harbor attacked|pearl harbor;1941
Columbus reaches the Americas|columbus|columbus sailed|columbus discovers america;1492
Berlin Wall falls|berlin wall|fall of the berlin wall;1989
Wright brothers' first flight|wright brothers|first flight|kitty hawk|first airplane flight;1903
Stock market crash|wall street crash|black tuesday|great depression begins|great depression;1929
COVID-19 pandemic begins|covid|covid 19|pandemic|coronavirus;2020
Lincoln assassinated|lincoln assassination|lincoln shot;1865
"I Have a Dream" speech|i have a dream|march on washington|mlk speech|i have a dream speech;1963
D-Day|d day|normandy|normandy invasion;1944
Hiroshima bombed|hiroshima|atomic bomb dropped|atomic bomb|hiroshima and nagasaki;1945
Woodstock;1969
Hurricane Katrina|katrina;2005
Challenger disaster|challenger|challenger explosion;1986
Nixon resigns|watergate|nixon resignation;1974
Obama elected|obama election|obama elected president|obama wins;2008
Boston Tea Party;1773
Mayflower lands at Plymouth|mayflower|pilgrims|plymouth rock|pilgrims land;1620
Jamestown founded|jamestown;1607
California Gold Rush|gold rush;1849
Women win the vote (19th Amendment)|19th amendment|womens suffrage|women get the vote|women get the right to vote;1920
Prohibition begins|prohibition;1920
Hindenburg disaster|hindenburg;1937
Chernobyl|chernobyl disaster;1986
Y2K|year 2000|new millennium;2000
O.J. Simpson trial|oj simpson trial|oj trial|oj|oj simpson;1995
Brown v. Board of Education|brown v board|brown vs board of education|brown vs board;1954
Disneyland opens|disneyland;1955
Sputnik launched|sputnik;1957
Queen Elizabeth II crowned|queen elizabeth coronation|coronation|queen elizabeth crowned;1953
Jackie Robinson breaks the color barrier|jackie robinson;1947
Cuban Missile Crisis;1962
First Super Bowl|super bowl i|super bowl 1;1967
Roe v. Wade|roe vs wade;1973
Three Mile Island;1979
Miracle on Ice;1980
Mount St. Helens erupts|mount st helens|mt st helens;1980
Soviet Union collapses|fall of the soviet union|ussr collapse|soviet union|collapse of the soviet union;1991
Princess Diana dies|death of princess diana|diana died|diana death|princess diana;1997
Financial crisis (Great Recession)|financial crisis|great recession|housing crash|2008 recession;2008
Bin Laden killed|osama bin laden killed|bin laden;2011
Salem witch trials|salem;1692
US Constitution written|constitution|constitutional convention|constitution signed;1787
French Revolution begins|french revolution|storming of the bastille|bastille;1789
Louisiana Purchase;1803
Lewis and Clark set out|lewis and clark;1804
The Alamo|alamo|battle of the alamo;1836
Emancipation Proclamation;1863
Gettysburg Address|gettysburg;1863
Transcontinental railroad finished|transcontinental railroad|golden spike;1869
Great Chicago Fire|chicago fire;1871
Statue of Liberty dedicated|statue of liberty;1886
Eiffel Tower opens|eiffel tower;1889
San Francisco earthquake;1906
Model T goes on sale|model t;1908
Panama Canal opens|panama canal;1914
Lindbergh flies the Atlantic|lindbergh|spirit of st louis;1927
Magna Carta;1215
The Black Death|black death|plague|bubonic plague;1347
Gutenberg prints the Bible|gutenberg bible|printing press|gutenberg;1455
Luther's 95 Theses|95 theses|protestant reformation|reformation|martin luther;1517
Great Fire of London|fire of london;1666
Alaska Purchase|sewards folly;1867
Brooklyn Bridge opens|brooklyn bridge;1883
Exxon Valdez oil spill|exxon valdez;1989
Tiananmen Square protests|tiananmen square|tiananmen;1989
Oklahoma City bombing;1995
Deepwater Horizon oil spill|bp oil spill|deepwater horizon;2010
Hurricane Sandy|superstorm sandy|sandy;2012
Fall of Saigon|saigon;1975
Iran hostage crisis;1979
Space Shuttle Columbia disaster|columbia disaster;2003
""", HIST if 'HIST' in globals() else MIX)
for _t in (1955, 1900, 1800, 1985):
    closest(f"Name a famous event in history that happened closest to {_t} (wars don't count)", HIST if 'HIST' in globals() else MIX, 'k-eventyear', 'eventyear',
            _t, str(_t), EV, lambda v: f'{int(v)}', 'abs', 60)
CO = numlist('console', """
Nintendo Switch|switch;2017
PlayStation 5|ps5;2020
Xbox 360|360;2005
Wii;2006
PlayStation 2|ps2;2000
NES|nintendo entertainment system|nintendo|original nintendo;1985
Nintendo 64|n64;1996
PlayStation|ps1|playstation 1|psx|original playstation;1995
Xbox|original xbox;2001
Game Boy|gameboy;1989
PlayStation 4|ps4;2013
Super Nintendo|snes|super nes;1991
GameCube|nintendo gamecube;2001
Sega Genesis|genesis|sega;1989
PlayStation 3|ps3;2006
Xbox One;2013
Xbox Series X|series x|xbox series s|series s;2020
Atari 2600|atari;1977
Nintendo DS|ds;2004
Wii U;2012
Game Boy Advance|gba;2001
Game Boy Color;1998
Sega Dreamcast|dreamcast;1999
PSP|playstation portable;2005
Nintendo 3DS|3ds;2011
Switch 2|nintendo switch 2;2025
Sega Saturn|saturn;1995
Sega Game Gear|game gear;1991
Steam Deck;2022
PS Vita|vita|playstation vita;2012
Virtual Boy;1995
Sega Master System|master system;1986
Meta Quest|oculus quest|quest|oculus;2019
Atari Jaguar|jaguar;1993
Atari Lynx|lynx;1989
TurboGrafx-16|turbografx|turbografx 16;1989
3DO;1993
Magnavox Odyssey|odyssey;1972
ColecoVision|coleco;1982
Intellivision;1980
Atari 5200;1982
Atari 7800;1986
""", POP)
for _t in (1998, 2009, 1987):
    closest(f'Name a video game console that came out in the US closest to {_t}', POP, 'k-console', 'console', _t, str(_t), CO, lambda v: f'{int(v)}', 'abs', 25)
SC = numlist('scoville', """
Jalapeno;5000
Habanero;200000
Ghost pepper|bhut jolokia;1000000
Carolina Reaper|reaper;1600000
Bell pepper|sweet pepper|green pepper|red pepper;1
Tabasco sauce|tabasco;3500
Sriracha;2200
Cayenne;40000
Serrano;15000
Frank's RedHot|franks red hot|franks|franks hot sauce;450
Poblano|ancho;1500
Banana pepper;500
Chipotle;5000
Scotch bonnet;200000
Thai chili|birds eye chili|thai pepper|birds eye;75000
Pepperoncini;300
Texas Pete;750
Tapatio;3000
Louisiana Hot Sauce|louisiana;450
Pepper spray;2000000
Pure capsaicin|capsaicin;16000000
Pepper X;2690000
Trinidad Scorpion|scorpion pepper|scorpion;1500000
Anaheim;1500
Fresno;5000
Hatch chile|hatch green chile|hatch;2000
Paprika;500
Shishito;100
Pimento;300
Guajillo;4000
Chile de arbol|arbol;20000
Aji amarillo;40000
Pasilla;1500
Cherry pepper;3000
Cubanelle;500
Piri piri|peri peri;100000
Datil;200000
Red Savina;500000
Dragon's Breath|dragons breath;2480000
""", FOOD)
def fmt_sc(v): return '0' if v <= 1 else f'about {int(v):,}'
for _t, _s in ((10000, '10,000'), (100000, '100,000'), (1000, '1,000')):
    closest(f'Name a pepper or hot sauce with heat closest to {_s} Scoville units (a jalapeno is about 5,000)', FOOD, 'k-scoville', 'scoville', _t, _s, SC, fmt_sc, 'ratio', 100)
CN = numlist('container', """
Soda can|can of soda|can|beer can|can of beer|can of coke|coke can;12
Water bottle|bottle of water;16.9
Gallon of milk|gallon|milk jug|gallon jug;128
Two-liter bottle|2 liter|two liter|2 liter bottle|two liter bottle;67.6
Wine bottle|bottle of wine;25.4
Shot glass|shot;1.5
Pint glass|pint;16
Red Solo cup|solo cup;18
Beer bottle|bottle of beer|longneck;12
Coffee mug|mug;11
Keg|half barrel;1984
Starbucks Grande|grande;16
Starbucks Venti (hot)|venti;20
Starbucks Tall|tall;12
Starbucks Trenta|trenta;30
Big Gulp;30
Forty|40|40 ounce|forty ounce;40
Stanley tumbler|stanley cup|stanley;40
Nalgene bottle|nalgene;32
Quart|quart of milk;32
Half gallon;64
Growler;64
Tallboy|tall boy;16
Gatorade bottle|gatorade;20
Bottle of soda (20 oz)|bottle of soda|soda bottle|bottle of coke|20 ounce bottle;20
Red Bull can|red bull;8.4
Monster can|monster;16
Juice box;6.75
Capri Sun;6
Baby bottle;8
Measuring cup|cup;8
Wine glass (a standard pour)|wine glass|glass of wine;5
Champagne flute|flute;6
Fifth of liquor|fifth;25.4
Handle of liquor|handle;59.2
Mini liquor bottle|mini bottle|airplane bottle|nip|shooter;1.7
Magnum;50.7
Liter bottle|liter;33.8
Beer stein (one liter)|stein|beer stein;33.8
Bomber bottle|bomber;22
Yard glass|yard of ale|yard;48
Pony keg|quarter barrel;992
Water cooler jug|5 gallon jug|water jug|five gallon jug;640
Hip flask|flask;8
Starbucks Short|short;8
""", FOOD)
for _t in (30, 100, 6):
    closest(f'Name a drink container or cup size that holds closest to {_t} fluid ounces', FOOD, 'k-container', 'container', _t, f'{_t} fl oz', CN, lambda v: f'{v:g} fl oz', 'ratio', 12)
SP_ = numlist('scoreplay', """
Touchdown|td|pick six|pick-six;6
Three-pointer|three pointer|3 pointer|three point shot|three|3 point shot;3
Field goal (football)|field goal|fg;3
Home run|homer|solo home run|run;1
Goal (soccer or hockey)|goal|hockey goal|soccer goal;1
Free throw|foul shot;1
Layup or dunk|layup|dunk|basket|jump shot|two pointer|2 pointer|slam dunk;2
Safety;2
Extra point|pat|point after;1
Two-point conversion|2 point conversion|two point conversion|conversion;2
Grand slam;4
Strike (bowling)|strike;10
Bullseye (darts)|bullseye|bulls eye;50
Try (rugby)|try|rugby try;5
Four-point play|4 point play|four point play;4
And-one (three-point play)|and one|three point play|3 point play|and 1;3
Golden Snitch (Quidditch)|golden snitch|snitch;150
Spare;10
Six (cricket)|cricket six|six;6
Four (cricket)|cricket four|boundary|four;4
Takedown (wrestling)|takedown;3
Escape (wrestling)|escape;1
Reversal (wrestling)|reversal;2
Pin (wrestling, team points)|pin|fall;6
Triple 20 (darts)|triple 20|treble 20|triple twenty;60
Bag in the hole (cornhole)|cornhole|bag in the hole|in the hole;3
Bag on the board (cornhole)|woody|on the board;1
Ringer (horseshoes)|ringer|horseshoe ringer;3
Drop goal (rugby)|drop goal|rugby penalty|penalty goal;3
Goal (Aussie rules)|aussie rules goal|australian rules goal;6
Behind (Aussie rules)|behind;1
Rouge (Canadian football)|rouge|single;1
Quaffle goal (Quidditch)|quaffle|quidditch goal;10
""", SP)
for _t in (4, 40):
    closest(f'Name a scoring play in any sport or game worth closest to {_t} points (runs and goals count as points)', SP, 'k-scoreplay', 'scoreplay', _t, f'{_t} points', SP_,
            lambda v: f'{int(v)} point' + ('' if v == 1 else 's'), 'abs', 12 if _t < 10 else 60)
CV = numlist('civics', """
Supreme Court justices|supreme court|justices;9
States|us states|50 states;50
Senators|us senators|senate;100
Members of the House|house of representatives|representatives|house|congressmen|house members;435
Stars on the flag|stars;50
Stripes on the flag|stripes;13
Original colonies|colonies|13 colonies|thirteen colonies;13
Amendments to the Constitution|amendments|constitutional amendments;27
Amendments in the Bill of Rights|bill of rights;10
Electoral votes|electoral college|electors;538
Electoral votes needed to win|270|270 to win;270
Branches of government|branches;3
Years in a president's term|presidential term|president term|term;4
Faces on Mount Rushmore|mount rushmore|rushmore;4
Cabinet departments|cabinet|executive departments;15
Signers of the Declaration of Independence|signers of the declaration|declaration signers|declaration of independence;56
Signers of the Constitution|constitution signers|framers;39
Guns in a presidential salute|21 gun salute|gun salute;21
Years in a senator's term|senate term|senator term;6
Years in a House term|house term|representative term;2
Senators per state;2
Members of Congress|congress;535
People who have been president|presidents;45
Federal holidays|holidays;11
Articles of the Constitution|articles;7
The Federalist Papers|federalist papers;85
Federal Reserve districts|federal reserve banks|fed districts|federal reserve;12
Federal appeals circuits|circuit courts|appeals courts|circuits;13
Joint Chiefs of Staff|joint chiefs;8
Military branches|branches of the military|armed forces|military;6
Inhabited US territories|territories;5
Digits in a ZIP code|zip code;5
Digits in a Social Security number|social security number|ssn;9
""", HIST if 'HIST' in globals() else MIX)
for _t in (30, 60, 8):
    closest(f'Name something in American government that comes in a set number (like the 3 branches), closest to {_t}', HIST if 'HIST' in globals() else MIX, 'k-civics', 'civics',
            _t, str(_t), CV, lambda v: f'{int(v)}', 'abs', 60 if _t > 10 else 20)
_GO = 'alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho sigma tau upsilon phi chi psi omega'.split()
GK = {i: [_GO.index(e['d'].lower()) + 1] for i, e in enumerate(DS['greekletter'])}
assert len(GK) == 24
def ordinal(n): return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
for _t in (18, 8, 13):
    closest(f'Name the Greek letter that comes closest to {ordinal(_t)} in the Greek alphabet', MIX, 'k-greekorder', 'greekletter', _t, ordinal(_t), GK,
            lambda v: f'No. {int(v)}', 'abs', 16)
TM = numlist('temperature', """
Water boils|boiling point|boiling water|boiling;212
Water freezes|freezing point|freezing|ice;32
Normal body temperature|body temperature|body temp|human body|body;98.6
Room temperature|room temp;70
A fever|fever;100.4
Oven for baking cookies|baking cookies|oven|baking;350
Absolute zero;-459.67
Surface of the Sun|the sun|sun;10000
Paper burns (Fahrenheit 451)|paper burns|fahrenheit 451|paper;451
Freezer;0
Refrigerator|fridge;37
Hot tub|jacuzzi;104
Lava;2000
Baby's bath water|baby bath|bath water|bath;100
Sauna;175
Hottest air temperature on record (Death Valley)|death valley record|death valley|hottest temperature on earth|hottest day ever;134
Coldest temperature on record (Antarctica)|coldest temperature on earth|antarctica record|vostok|antarctica;-128.6
Safely cooked chicken|chicken|cooked chicken;165
Medium-rare steak|medium rare steak|medium rare|steak;135
Dry ice;-109
Liquid nitrogen;-321
Where Fahrenheit and Celsius match|minus 40|-40|fahrenheit equals celsius|negative 40;-40
Heat stroke|heatstroke;104
Hypothermia;95
Deep fryer|frying oil|fryer;350
Pizza oven|wood fired pizza oven;800
Chocolate melts|melting chocolate|chocolate;90
Butter melts|butter;95
Lightning|lightning bolt;50000
Earth's core|earths core|core of the earth;10800
Surface of Venus|venus;870
Average on Mars|mars;-80
Swimming pool|pool;80
Water heater setting|hot water heater|water heater;120
Hot coffee|coffee;160
Self-cleaning oven|self cleaning oven;900
Broiler|broil;500
""", SCI)
def fmt_tm(v): return f'{v:g}°F' if abs(v) < 1000 else f'about {int(v):,}°F'
for _t in (100, 200, 0):
    closest(f'Name something with a well-known temperature in Fahrenheit (like water freezing at 32), closest to {_t} degrees', SCI, 'k-temperature', 'temperature',
            _t, f'{_t}°F', TM, fmt_tm, 'abs', 150)

# Alternate targets for the kinds written earlier (same lists, a different number for a later cycle).
closest('Name something with a well-known minimum age in the US (like voting or driving), closest to age 19', MIX, 'k-legalage', 'legalage', 19, 'age 19', LA, lambda v: f'age {v:g}', 'abs', 30)
closest('Name something with a well-known minimum age in the US (like voting or driving), closest to age 45', MIX, 'k-legalage', 'legalage', 45, 'age 45', LA, lambda v: f'age {v:g}', 'abs', 30)
_fsn = lambda v: f'{int(v):,}' if v >= 10000 else f'{int(v)}'
closest('Name a well-known song with a number in its title, closest to 10', MUS, 'k-songnum', 'songnum', 10, '10', SN, _fsn, 'abs', 20)
closest('Name a well-known song with a number in its title, closest to 75', MUS, 'k-songnum', 'songnum', 75, '75', SN, _fsn, 'abs', 60)
closest('Name a kind of alcohol or liquor that is typically closest to 10% alcohol', FOOD, 'k-abv', 'abv', 10, '10%', AB, lambda v: f'about {v:g}%', 'abs', 40)
closest('Name a kind of alcohol or liquor that is typically closest to 30% alcohol', FOOD, 'k-abv', 'abv', 30, '30%', AB, lambda v: f'about {v:g}%', 'abs', 40)
closest('Name something the adult human body has an exact number of (like 10 fingers), closest to 8', SCI, 'k-bodycount', 'bodycount', 8, '8', BC, lambda v: f'{int(v)}', 'abs', 20)
closest('Name something the adult human body has an exact number of (like 2 eyes), closest to 15', SCI, 'k-bodycount', 'bodycount', 15, '15', BC, lambda v: f'{int(v)}', 'abs', 30)
closest('Name a game with a number of pieces, cards, tiles or spaces closest to 25', POP, 'k-gamecount', 'gamecount', 25, '25', GC, lambda v: f'{int(v)}', 'ratio', 6)
closest('Name a game with a number of pieces, cards, tiles or spaces closest to 100', POP, 'k-gamecount', 'gamecount', 100, '100', GC, lambda v: f'{int(v)}', 'ratio', 6)
closest('Name a pro league or series whose regular season has closest to 25 games or races per team', SP, 'k-seasonlen', 'seasonlen', 25, '25', SL, lambda v: f'{int(v)} a season', 'ratio', 5)
closest('Name a pro league or series whose regular season has closest to 100 games or races per team', SP, 'k-seasonlen', 'seasonlen', 100, '100', SL, lambda v: f'{int(v)} a season', 'ratio', 5)
closest('Name a unit of length closest to 10 feet', SCI, 'k-unitlen', 'unitlen', 10, '10 feet', UL, fmt_ft, 'ratio', 50)
closest('Name the gift from "The Twelve Days of Christmas" that arrives on the day closest to the 4th', MIX, 'k-twelve', _tw, 4, 'day 4', TW, lambda v: f'day {int(v)}', 'abs', 10)
closest('Name a famous movie with a running time closest to 2 hours', TV_, 'k-runtime', 'runtime', 120, '2 hours', RT, fmt_rt, 'abs', 90)
closest('Name a famous movie with a running time closest to 90 minutes', TV_, 'k-runtime', 'runtime', 90, '90 minutes', RT, fmt_rt, 'abs', 90)
closest("Name a word that stands for an exact number (like 'trio' for 3), closest to 60", MIX, 'k-numword', 'numword', 60, '60', NW, fmt_nw, 'abs', 80)
closest("Name a word that stands for an exact number (like 'dozen' for 12), closest to 5", MIX, 'k-numword', 'numword', 5, '5', NW, fmt_nw, 'abs', 12)
closest('Name an animal whose pregnancy lasts closest to 1 month (humans go about 9)', SCI, 'k-gestation', 'gestation', 30, '1 month', GE, lambda v: f'about {int(v)} days', 'ratio', 8)
closest('Name an animal whose pregnancy lasts closest to a full year (humans go about 9 months)', SCI, 'k-gestation', 'gestation', 365, '1 year', GE, lambda v: f'about {int(v)} days', 'ratio', 8)
closest('Name the UFC weight class with an upper limit closest to 200 pounds', SP, 'k-ufc', 'ufc', 200, '200 lb', UF, lambda v: f'{int(v)} lb', 'abs', 120)
closest('Name the UFC weight class with an upper limit closest to 130 pounds', SP, 'k-ufc', 'ufc', 130, '130 lb', UF, lambda v: f'{int(v)} lb', 'abs', 120)
closest('Name a US coin or bill worth closest to 7 dollars', MIX, 'k-uscash', 'uscash', 7, '7 dollars', UC, fmt_uc, 'ratio', 30)
closest('Name a US coin or bill worth closest to 3 cents', MIX, 'k-uscash', 'uscash', 0.03, '3 cents', UC, fmt_uc, 'ratio', 30)
closest('Name a string instrument with closest to 9 strings', MUS, 'k-strings', 'strings', 9, '9 strings', STR, lambda v: ('about ' if v > 100 else '') + f'{int(v)} strings', 'abs', 12)
closest('Name a test or game where the highest possible score is closest to 30', MIX, 'k-maxscore', 'maxscore', 30, '30', MX, lambda v: f'max {v:g}', 'ratio', 6)
closest('Name a test or game where the highest possible score is closest to 1,000', MIX, 'k-maxscore', 'maxscore', 1000, '1,000', MX, lambda v: f'max {v:g}', 'ratio', 6)
closest('Name the traditional wedding anniversary gift for the year closest to the 8th', MIX, 'k-anniv', 'anniv', 8, '8th', AN, lambda v: f'year {int(v)}', 'abs', 12)
closest('Name the traditional wedding anniversary gift for the year closest to the 45th', MIX, 'k-anniv', 'anniv', 45, '45th', AN, lambda v: f'year {int(v)}', 'abs', 30)
closest('Name the zodiac sign whose season starts closest to Halloween', MIX, 'k-zodiacdate', 'zodiac', doy(10, 31), 'October 31',
        {ZI[k]: [doy(*v)] for k, v in ZD.items()}, lambda v: 'starts ' + fmt_doy(v), 'abs', 100)
closest("Name the zodiac sign whose season starts closest to Valentine's Day", MIX, 'k-zodiacdate', 'zodiac', doy(2, 14), 'February 14',
        {ZI[k]: [doy(*v)] for k, v in ZD.items()}, lambda v: 'starts ' + fmt_doy(v), 'abs', 100)
closest('Name a standard running race distance closest to 20 miles (track or road)', SP, 'k-racedist', 'racedist', 20, '20 miles', RD,
        lambda v: f'{v:.1f} miles' if v >= 1 else f'{v:.2f} mile', 'ratio', 8)
closest('Name a standard running race distance closest to 0.4 miles (track or road)', SP, 'k-racedist', 'racedist', 0.4, '0.4 miles', RD,
        lambda v: f'{v:.1f} miles' if v >= 1 else f'{v:.2f} mile', 'ratio', 8)
closest('Name the Roman numeral letter worth closest to 700', MIX, 'k-roman', 'roman', 700, '700', RO, lambda v: f'{int(v):,}', 'ratio', 50)
closest('Name the Roman numeral letter worth closest to 30', MIX, 'k-roman', 'roman', 30, '30', RO, lambda v: f'{int(v):,}', 'ratio', 50)
