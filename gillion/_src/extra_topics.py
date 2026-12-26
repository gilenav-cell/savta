GROUP = {'country': 'world', 'capital': 'world', 'state': 'usa', 'statecap': 'usa'}
KGROUP = {}
# Stage 2 content: new one-off topics, new Closest families, and a variety-first scheduler.
NEW_START = len(PROMPTS)

simple('hp', """
Harry Potter|harry
Hermione Granger|hermione
Ron Weasley|ron
Albus Dumbledore|dumbledore
Lord Voldemort|voldemort|tom riddle
Severus Snape|snape
Rubeus Hagrid|hagrid
Draco Malfoy|draco|malfoy
Sirius Black|sirius
Dobby
Ginny Weasley|ginny
Neville Longbottom|neville
Luna Lovegood|luna
Minerva McGonagall|mcgonagall
Fred Weasley|fred
George Weasley|george
Hedwig
Bellatrix Lestrange|bellatrix
Remus Lupin|lupin
Dolores Umbridge|umbridge
Cedric Diggory|cedric
Lucius Malfoy|lucius
Molly Weasley|molly
Mad-Eye Moody|moody|alastor moody|mad eye
Peter Pettigrew|pettigrew|wormtail
Gilderoy Lockhart|lockhart
Dudley Dursley|dudley
Vernon Dursley|vernon
Petunia Dursley|petunia
Cho Chang|cho
Nymphadora Tonks|tonks
Argus Filch|filch
Moaning Myrtle|myrtle
Kreacher
Fleur Delacour|fleur
Viktor Krum|krum
Seamus Finnigan|seamus
Arthur Weasley
Percy Weasley|percy
Horace Slughorn|slughorn
Sybill Trelawney|trelawney
Quirinus Quirrell|quirrell|professor quirrell
Nearly Headless Nick
Buckbeak
Crookshanks
Fawkes
Lily Potter|lily
James Potter
Oliver Wood
Cornelius Fudge|fudge
Rita Skeeter
Narcissa Malfoy|narcissa
Dean Thomas
Lavender Brown
Bill Weasley
Charlie Weasley
Griphook
Aragog
Nagini
""", ['Name a character from Harry Potter'], POP)
simple('marvel', """
Spider-Man|spiderman|peter parker
Iron Man|ironman|tony stark
Captain America|steve rogers
Thor
Hulk|incredible hulk|bruce banner
Black Widow|natasha romanoff
Black Panther|tchalla
Wolverine|logan
Deadpool
Doctor Strange|dr strange
Hawkeye|clint barton
Ant-Man|antman|scott lang
Captain Marvel|carol danvers
Scarlet Witch|wanda|wanda maximoff
Vision
Star-Lord|starlord|peter quill
Groot
Rocket Raccoon|rocket
Gamora
Drax
Falcon|sam wilson
Winter Soldier|bucky|bucky barnes
War Machine|rhodey
Wasp
Storm
Cyclops
Professor X|professor xavier|charles xavier
Jean Grey|phoenix
Daredevil
Venom
Punisher
Shang-Chi|shang chi
Nick Fury|fury
Mantis
Nebula
Rogue
Gambit
Beast
Nightcrawler
Iceman
Silver Surfer
Mr. Fantastic|mister fantastic|reed richards
Invisible Woman|sue storm
Human Torch|johnny storm
The Thing|ben grimm
Moon Knight
She-Hulk|she hulk
Ms. Marvel|kamala khan
Blade
Ghost Rider
Luke Cage
Jessica Jones
Iron Fist
Quicksilver
Okoye
Valkyrie
""", ['Name a Marvel hero (movies and comics both count)'], POP)
simple('swchar', """
Luke Skywalker|luke
Darth Vader|vader|anakin|anakin skywalker
Yoda
Han Solo|han
Princess Leia|leia|leia organa
Chewbacca|chewie
R2-D2|r2d2|r2 d2|artoo
C-3PO|c3po|threepio
Obi-Wan Kenobi|obi wan|obiwan|ben kenobi|kenobi
Baby Yoda|grogu|the child
Kylo Ren|kylo|ben solo
Rey
Emperor Palpatine|palpatine|the emperor|darth sidious|sidious
Boba Fett|boba
The Mandalorian|mando|din djarin
Jabba the Hutt|jabba
Darth Maul|maul
Padme Amidala|padme
Lando Calrissian|lando
Finn
Poe Dameron|poe
BB-8|bb8
Jar Jar Binks|jar jar
Mace Windu|windu
Qui-Gon Jinn|qui gon|quigon
Ahsoka Tano|ahsoka
Count Dooku|dooku
General Grievous|grievous
Jango Fett|jango
Admiral Ackbar|ackbar
Wicket
Grand Moff Tarkin|tarkin
Greedo
Captain Phasma|phasma
Supreme Leader Snoke|snoke
Cassian Andor|andor|cassian
Jyn Erso|jyn
K-2SO|k2so
Maz Kanata|maz
Mon Mothma
Wedge Antilles|wedge
Bail Organa
""", ['Name a Star Wars character'], POP)
simple('sponge', """
SpongeBob|spongebob squarepants
Patrick|patrick star
Squidward|squidward tentacles
Mr. Krabs|krabs|eugene krabs
Sandy|sandy cheeks
Plankton|sheldon plankton
Gary|gary the snail
Mrs. Puff
Pearl|pearl krabs
Karen|karen plankton
Larry the Lobster|larry
Mermaid Man|mermaidman
Barnacle Boy
The Flying Dutchman|flying dutchman
Patchy the Pirate|patchy
Squilliam|squilliam fancyson
Bubble Bass
Man Ray
King Neptune|neptune
Old Man Jenkins
DoodleBob
Dirty Bubble
""", ['Name a character from SpongeBob SquarePants'], POP)
simple('clue', """
Colonel Mustard|mustard
Miss Scarlet|scarlet|scarlett|miss scarlett
Professor Plum|plum
Mrs. Peacock|peacock
Candlestick
Knife|dagger
Rope
Revolver|gun|pistol
Mr. Green|green|reverend green
Mrs. White|white
Lead Pipe|pipe
Wrench
Kitchen
Library
Ballroom
Study
Billiard Room|billiards|billiards room
Dining Room
Lounge
Hall
Conservatory
""", ['Name a suspect, weapon or room from the board game Clue'], POP)
simple('xmasmovie', """
Home Alone
Elf
The Grinch|how the grinch stole christmas|grinch
A Christmas Story|christmas story
It's a Wonderful Life|its a wonderful life|wonderful life
The Polar Express|polar express
National Lampoon's Christmas Vacation|christmas vacation
Die Hard
Rudolph the Red-Nosed Reindeer|rudolph
The Santa Clause|santa clause
Miracle on 34th Street
Love Actually
A Charlie Brown Christmas|charlie brown christmas|charlie brown
Frosty the Snowman|frosty
The Nightmare Before Christmas|nightmare before christmas
Home Alone 2|home alone 2 lost in new york
A Christmas Carol|christmas carol
White Christmas
Jingle All the Way
The Holiday|holiday
Four Christmases
Bad Santa
Scrooged
The Muppet Christmas Carol|muppet christmas carol
Fred Claus
Klaus
The Christmas Chronicles|christmas chronicles
Arthur Christmas
Jack Frost
Christmas with the Kranks|kranks
Deck the Halls
The Family Stone|family stone
Gremlins
Santa Claus Is Comin' to Town|santa claus is coming to town
The Year Without a Santa Claus|year without a santa claus
Last Christmas
Spirited
Violent Night
Red One
Office Christmas Party
The Family Man|family man
Holiday Inn
Trading Places
Prancer
Ernest Saves Christmas
Noelle
Happiest Season
This Christmas
Almost Christmas
The Night Before|night before
The Best Man Holiday|best man holiday
A Bad Moms Christmas|bad moms christmas
Daddy's Home 2|daddys home 2
Surviving Christmas
Unaccompanied Minors
""", ['Name a Christmas movie'], POP)
simple('nick', """
SpongeBob SquarePants|spongebob
Rugrats
Hey Arnold!|hey arnold
Drake & Josh|drake and josh
iCarly
The Fairly OddParents|fairly oddparents|fairly odd parents
Doug
All That
Kenan & Kel|kenan and kel
Jimmy Neutron|the adventures of jimmy neutron|jimmy neutron boy genius
Zoey 101
Dora the Explorer|dora
Blue's Clues|blues clues
Avatar: The Last Airbender|avatar|avatar the last airbender|the last airbender
Rocket Power
The Wild Thornberrys|wild thornberrys|thornberrys
CatDog
Rocko's Modern Life|rockos modern life|rocko
Ren & Stimpy|ren and stimpy
The Amanda Show|amanda show
Legends of the Hidden Temple|hidden temple
Are You Afraid of the Dark?|are you afraid of the dark
Danny Phantom
Invader Zim
Victorious
Ned's Declassified School Survival Guide|neds declassified
The Angry Beavers|angry beavers
Aaahh!!! Real Monsters|real monsters|aaahh real monsters
Double Dare
Clarissa Explains It All|clarissa
As Told by Ginger
The Backyardigans|backyardigans
Go, Diego, Go!|go diego go|diego
Figure It Out
GUTS|nickelodeon guts
Salute Your Shorts
The Secret World of Alex Mack|alex mack|secret world of alex mack
The Adventures of Pete & Pete|pete and pete
All Grown Up!|all grown up|rugrats all grown up
My Life as a Teenage Robot|teenage robot
ChalkZone
KaBlam!|kablam
Big Time Rush
The Naked Brothers Band|naked brothers band
Unfabulous
Cousin Skeeter
Hey Dude
Wonder Pets|the wonder pets
Yo Gabba Gabba!|yo gabba gabba
True Jackson, VP|true jackson
""", ['Name a Nickelodeon show from the 1990s or 2000s'], POP)
simple('sins', "Greed\nLust\nEnvy\nPride\nGluttony\nWrath|anger\nSloth", ['Name one of the seven deadly sins'], MIX)
simple('czodiac', "Dragon\nTiger\nRat|mouse\nRabbit|hare\nMonkey\nDog\nSnake\nHorse\nPig|boar\nOx|cow|bull\nRooster|chicken\nGoat|sheep|ram", ['Name an animal of the Chinese zodiac'], MIX)
simple('poker', "Royal flush\nFull house\nFlush\nStraight\nPair|one pair\nStraight flush\nFour of a kind|quads|4 of a kind\nThree of a kind|trips|3 of a kind\nTwo pair|2 pair\nHigh card", ['Name a poker hand'], MIX)
simple('greekletter', "Alpha\nBeta\nOmega\nDelta\nGamma\nPi\nSigma\nTheta\nEpsilon\nLambda\nKappa\nPhi\nZeta\nPsi\nMu\nOmicron\nTau\nChi\nIota\nRho\nEta\nNu\nXi\nUpsilon", ['Name a letter of the Greek alphabet'], MIX)
simple('cereal', """
Cheerios
Frosted Flakes
Lucky Charms
Froot Loops|fruit loops
Cinnamon Toast Crunch
Cap'n Crunch|captain crunch|capn crunch
Honey Nut Cheerios
Rice Krispies
Corn Flakes
Raisin Bran
Fruity Pebbles
Cocoa Puffs
Special K
Frosted Mini-Wheats|mini wheats|frosted mini wheats
Trix
Apple Jacks
Reese's Puffs|reeses puffs
Honey Bunches of Oats
Cocoa Pebbles
Life
Corn Pops
Cookie Crisp
Golden Grahams
Kix
Chex|rice chex|corn chex
Wheaties
Grape-Nuts|grape nuts
Total
Cocoa Krispies
Honeycomb
Count Chocula
Golden Crisp
Shredded Wheat
Crispix
Franken Berry|frankenberry
Boo Berry
Waffle Crisp
Oreo O's|oreo os
Honey Smacks|smacks
Fiber One
Kashi
Alpha-Bits|alpha bits
French Toast Crunch
Krave
Oatmeal Squares
""", ['Name a breakfast cereal'], FOOD)
simple('candy', """
Snickers
Reese's|reeses|reeses cups|reeses peanut butter cups
M&M's|m and ms|m&ms|mms
Kit Kat|kitkat
Twix
Hershey's|hershey|hersheys|hershey bar
Skittles
Milky Way
Butterfinger
Starburst
Sour Patch Kids|sour patch
Twizzlers
3 Musketeers|three musketeers
Almond Joy
Jolly Rancher|jolly ranchers
Nerds
Crunch|nestle crunch
Swedish Fish
Baby Ruth
Airheads
Tootsie Roll|tootsie rolls
Milk Duds
Whoppers
Junior Mints
Laffy Taffy
Mounds
PayDay
Heath|heath bar
York Peppermint Pattie|york|peppermint patty
Dots
Mike and Ike|mike & ike
Gummy bears|haribo
Smarties
SweeTarts|sweet tarts
Life Savers|lifesavers
Raisinets
100 Grand|hundred grand
Whatchamacallit
Take 5|take five
Mr. Goodbar
Toblerone
Ferrero Rocher
Pop Rocks
Ring Pop
Fun Dip
Warheads
Now and Later
Charleston Chew
Dum Dums|dum dum
Tootsie Pop|tootsie pops
Blow Pop|blow pops
Red Vines
Rolo|rolos
Candy corn
Hot Tamales
Lemonhead|lemonheads
Bit-O-Honey|bit o honey
Krackel
Dove
Peeps
Pez
""", ['Name a candy or candy bar'], FOOD)
simple('fastfood', """
McDonald's|mcdonalds|micky ds|mickey ds
Burger King
Wendy's|wendys
Taco Bell
Chick-fil-A|chick fil a|chickfila
Subway
KFC|kentucky fried chicken
Chipotle
Domino's|dominos
Pizza Hut
Starbucks
Dunkin'|dunkin donuts
Popeyes
Arby's|arbys
Sonic
Five Guys
In-N-Out|in n out|in and out
Panera|panera bread
Dairy Queen|dq
Jack in the Box
Panda Express
Whataburger
Shake Shack
Papa John's|papa johns
Little Caesars
Jimmy John's|jimmy johns
Zaxby's|zaxbys
Raising Cane's|canes|raising canes
Culver's|culvers
Bojangles
Hardee's|hardees
Carl's Jr.|carls jr
Wingstop
Jersey Mike's|jersey mikes
Firehouse Subs|firehouse
Qdoba
Cook Out|cookout
Wawa
Sheetz
White Castle
Checkers|rallys
Del Taco
Church's Chicken|churchs
Long John Silver's|long john silvers
Captain D's|captain ds
Steak 'n Shake|steak n shake|steak and shake
Freddy's|freddys
Smashburger
Moe's|moes
Auntie Anne's|auntie annes
Cinnabon
Krispy Kreme
Tim Hortons
Baskin-Robbins|baskin robbins
Sbarro
A&W|a and w
Cava
Sweetgreen
Potbelly
Roy Rogers
""", ['Name a fast food chain'], FOOD)
simple('icecream', """
Vanilla
Chocolate
Strawberry
Mint chocolate chip|mint chip|mint
Cookies and cream|cookies n cream|cookies & cream|oreo
Cookie dough|chocolate chip cookie dough
Rocky road
Butter pecan
Neapolitan
Chocolate chip
Pistachio
Coffee
Moose Tracks
Birthday cake|cake batter
Salted caramel|caramel
Peanut butter|peanut butter cup
Rainbow sherbet|sherbet
Cherry|cherry garcia
Cotton candy
French vanilla
Rum raisin
Butterscotch
Black raspberry
Bubble gum|bubblegum
Peach
Banana
Coconut
Pralines and cream|praline
Dulce de leche
Fudge ripple|fudge swirl
Mango
Lemon
Spumoni
Green tea|matcha
Black cherry
Maple walnut
Eggnog
Pumpkin|pumpkin spice
Peppermint|peppermint stick|candy cane
Hazelnut
Red velvet
S'mores|smores
Brownie|brownie batter|chocolate fudge brownie
Mocha
Key lime|key lime pie
Cheesecake|strawberry cheesecake
Ube
Superman
Blue moon
""", ['Name an ice cream flavor'], FOOD)
simple('soda', """
Coke|coca cola|coca-cola
Pepsi
Sprite
Dr Pepper|doctor pepper
Mountain Dew|mtn dew
Diet Coke
Fanta
Root beer|barqs|mug
7UP|7 up|seven up
Ginger ale|canada dry
Coke Zero|coca cola zero
Sunkist|orange soda
Mello Yello
Cherry Coke
Sierra Mist|starry
Diet Pepsi
Crush|orange crush
Mr. Pibb|pibb|pibb xtra
RC Cola|rc
Cream soda
Fresca
Squirt
Big Red
Jarritos
Cheerwine
Surge
Jones Soda|jones
Faygo
Tab
Sun Drop|sundrop
Vernors
Shasta
Grape soda
Vanilla Coke
Baja Blast
Olipop
Poppi
""", ['Name a soda'], FOOD)
simple('vacity', """
Richmond
Virginia Beach
Norfolk
Alexandria
Arlington
Charlottesville
Roanoke
Williamsburg
Newport News
Chesapeake
Hampton
Fredericksburg
Lynchburg
Petersburg
Portsmouth
Blacksburg
Harrisonburg
Fairfax
Manassas
Suffolk
Leesburg
Winchester
Danville
Staunton
Reston
Midlothian
Glen Allen
Mechanicsville
Hopewell
Colonial Heights
Chester
Ashland
Yorktown
Jamestown
Salem
Bristol
Waynesboro
Lexington
Radford
Christiansburg
Culpeper
Front Royal
Herndon
Vienna
Falls Church
McLean
Tysons|tysons corner
Woodbridge
Centreville
Chantilly
Sterling
Ashburn
Annandale
Springfield
Stafford
Short Pump
Warrenton
Abingdon
Wytheville
Martinsville
Farmville
Emporia
South Hill
Smithfield
Poquoson
Luray
Middleburg
Bedford
Galax
Covington
Tappahannock
Kilmarnock
Cape Charles
Chincoteague
Gloucester
West Point
Powhatan
Goochland
Sandston
Highland Springs
Doswell
Colonial Beach
Lorton
Vinton
Pulaski
Marion
Strasburg
Woodstock
New Market
Gainesville
Haymarket
Quantico
Dumfries
Occoquan
Purcellville
Berryville
Orange
Louisa
Bowling Green
Blackstone
""", ['Name a city or town in Virginia'], MIX)
simple('olysport', """
Swimming
Gymnastics
Track and field|athletics|track|running
Basketball
Soccer|football
Volleyball
Tennis
Diving
Boxing
Wrestling
Beach volleyball
Cycling|biking
Golf
Rowing
Weightlifting
Fencing
Archery
Judo
Table tennis|ping pong
Badminton
Water polo
Taekwondo
Equestrian|horseback riding|horse riding
Sailing
Shooting
Triathlon
Field hockey|hockey
Rugby|rugby sevens
Skateboarding
Surfing
Baseball
Softball
Karate
Handball
Canoeing|kayaking|canoe|kayak
Sport climbing|climbing|rock climbing
Modern pentathlon|pentathlon
Trampoline
Artistic swimming|synchronized swimming
Breaking|breakdancing
""", ['Name a sport that has been in the Summer Olympics since 2016'], SP)
simple('flower', """
Rose
Tulip
Daisy
Sunflower
Lily
Orchid
Daffodil
Carnation
Lavender
Dandelion
Poppy
Violet
Iris
Hydrangea
Peony
Marigold
Lilac
Hibiscus
Chrysanthemum|mum|mums
Jasmine
Petunia
Pansy
Azalea
Magnolia
Geranium
Lotus
Gardenia
Begonia
Zinnia
Snapdragon
Buttercup
Bluebell
Hyacinth
Morning glory
Honeysuckle
Baby's breath|babys breath
Black-eyed Susan|black eyed susan
Forget-me-not|forget me not
Foxglove
Gladiolus
Dahlia
Camellia
Rhododendron
Wisteria
Poinsettia
Amaryllis
Crocus
Primrose
Aster
Freesia
Ranunculus
Anemone
Delphinium
Sweet pea
Lupine
Bird of paradise
Plumeria
Dogwood
Cherry blossom
Lily of the valley
Coneflower|echinacea
Hollyhock
Nasturtium
Bougainvillea
""", ['Name a flower'], MIX)

# ── New Closest families ──
def _idx(ds): return {e['d']: i for i, e in enumerate(DS[ds])}
PL = _idx('planet')
P_YEAR = {'Mercury': 0.24, 'Venus': 0.62, 'Earth': 1.0, 'Mars': 1.88, 'Jupiter': 11.9, 'Saturn': 29.5, 'Uranus': 84.0, 'Neptune': 165.0}
P_DIAM = {'Mercury': 4879, 'Venus': 12104, 'Earth': 12742, 'Mars': 6779, 'Jupiter': 139820, 'Saturn': 116460, 'Uranus': 50724, 'Neptune': 49244}
P_DIST = {'Mercury': 0.39, 'Venus': 0.72, 'Earth': 1.0, 'Mars': 1.52, 'Jupiter': 5.2, 'Saturn': 9.58, 'Uranus': 19.2, 'Neptune': 30.1}
for t, s in [(2, '2 Earth years'), (20, '20 Earth years'), (100, '100 Earth years')]:
    closest(f'Name the planet whose trip around the Sun takes closest to {s}', SCI, 'k-planet-year', 'planet', t, s, {PL[k]: [v] for k, v in P_YEAR.items()},
            lambda v: (f'{v:.2f}' if v < 2 else f'{v:g}') + ' Earth years', 'ratio', 6)
for t, s in [(6000, '6,000 km'), (50000, '50,000 km')]:
    closest(f'Name the planet with a diameter closest to {s} (Earth is about 12,700 km)', SCI, 'k-planet-size', 'planet', t, s, {PL[k]: [v] for k, v in P_DIAM.items()},
            lambda v: f'{v:,.0f} km', 'ratio', 6)
for t, s in [(0.5, 'half as far'), (10, '10 times as far')]:
    closest(f'Name the planet that sits closest to {s} from the Sun as Earth does', SCI, 'k-planet-dist', 'planet', t, s + ' as Earth', {PL[k]: [v] for k, v in P_DIST.items()},
            lambda v: f'{v:g}x Earth', 'ratio', 6)

SB = {'Packers': [1967, 1968, 1997, 2011], 'Jets': [1969], 'Chiefs': [1970, 2020, 2023, 2024], 'Colts': [1971, 2007],
      'Cowboys': [1972, 1978, 1993, 1994, 1996], 'Dolphins': [1973, 1974], 'Steelers': [1975, 1976, 1979, 1980, 2006, 2009],
      'Raiders': [1977, 1981, 1984], '49ers': [1982, 1985, 1989, 1990, 1995], 'Commanders': [1983, 1988, 1992], 'Bears': [1986],
      'Giants': [1987, 1991, 2008, 2012], 'Broncos': [1998, 1999, 2016], 'Rams': [2000, 2022], 'Ravens': [2001, 2013],
      'Patriots': [2002, 2004, 2005, 2015, 2017, 2019], 'Buccaneers': [2003, 2021], 'Saints': [2010], 'Seahawks': [2014], 'Eagles': [2018, 2025]}
assert sorted(y for v in SB.values() for y in v) == list(range(1967, 2026))
NFLI = {t['nick']: i for i, t in enumerate(NFL)}
for t in [1970, 1986, 2001, 2010, 2018]:
    closest(f'Name an NFL team that won a Super Bowl played closest to {t}', SP, 'k-sbyear', 'nfl', t, str(t), {NFLI[k]: v for k, v in SB.items()}, fmt_yr, 'abs', 12)
for t in [3, 5]:
    closest(f'Name an NFL team with closest to {t} Super Bowl wins (through the February 2025 game)', SP, 'k-sbwins', 'nfl', t, f'{t} wins',
            {i: [len(SB.get(tm['nick'], []))] for i, tm in enumerate(NFL)}, lambda v: f'{int(v)} wins', 'abs', 4)
NBAC = {'Lakers': [1980, 1982, 1985, 1987, 1988, 2000, 2001, 2002, 2009, 2010, 2020], 'Celtics': [1981, 1984, 1986, 2008, 2024], '76ers': [1983],
        'Pistons': [1989, 1990, 2004], 'Bulls': [1991, 1992, 1993, 1996, 1997, 1998], 'Rockets': [1994, 1995], 'Spurs': [1999, 2003, 2005, 2007, 2014],
        'Heat': [2006, 2012, 2013], 'Mavericks': [2011], 'Warriors': [2015, 2017, 2018, 2022], 'Cavaliers': [2016], 'Raptors': [2019],
        'Bucks': [2021], 'Nuggets': [2023], 'Thunder': [2025]}
assert sorted(y for v in NBAC.values() for y in v) == list(range(1980, 2026))
NBAI = {t['nick']: i for i, t in enumerate(NBA)}
for t in [1983, 2011, 2019]:
    closest(f'Name an NBA team that won the championship closest to {t} (1980 or later)', SP, 'k-nbayear', 'nba', t, str(t), {NBAI[k]: v for k, v in NBAC.items()}, fmt_yr, 'abs', 12)

DIS = """Frozen;2013
The Lion King|lion king;1994
Aladdin;1992
Beauty and the Beast;1991
The Little Mermaid|little mermaid;1989
Moana;2016
Cinderella;1950
Snow White and the Seven Dwarfs|snow white;1937
Encanto;2021
Tangled;2010
Mulan;1998
Zootopia;2016
Frozen II|frozen 2;2019
Bambi;1942
Dumbo;1941
Pinocchio;1940
Peter Pan;1953
Sleeping Beauty;1959
The Jungle Book|jungle book;1967
101 Dalmatians|one hundred and one dalmatians|101 dalmations;1961
Lilo & Stitch|lilo and stitch;2002
Hercules;1997
Pocahontas;1995
Tarzan;1999
Alice in Wonderland;1951
Lady and the Tramp;1955
The Princess and the Frog|princess and the frog;2009
Wreck-It Ralph|wreck it ralph;2012
Big Hero 6|big hero six;2014
The Hunchback of Notre Dame|hunchback of notre dame|hunchback;1996
Robin Hood;1973
The Aristocats|aristocats;1970
The Emperor's New Groove|emperors new groove;2000
Fantasia;1940
The Fox and the Hound|fox and the hound;1981
The Sword in the Stone|sword in the stone;1963
The Rescuers|rescuers;1977
Oliver & Company|oliver and company;1988
Moana 2;2024
Zootopia 2;2025
Wish;2023
Raya and the Last Dragon|raya;2021
Bolt;2008
Treasure Planet;2002
Atlantis: The Lost Empire|atlantis;2001
Brother Bear;2003
Meet the Robinsons;2007
Chicken Little;2005
The Great Mouse Detective|great mouse detective;1986
The Black Cauldron|black cauldron;1985
Ralph Breaks the Internet;2018
Strange World;2022"""
dis = [(l.split(';')[0], int(l.split(';')[1])) for l in DIS.split('\n')]
add_ds('disney', [(n.split('|')[0], n.split('|')[1:]) for n, _ in dis])
rare('Name a Walt Disney Animation movie (Pixar does not count)', POP, 'disney', 'disney', range(len(dis)))
for t in [1945, 1965, 1985, 2005]:
    closest(f'Name a Walt Disney Animation movie released closest to {t}', POP, 'k-disney', 'disney', t, str(t), {i: [y] for i, (_, y) in enumerate(dis)}, fmt_yr, 'abs', 20)
SWF = """The Empire Strikes Back|empire strikes back|empire|episode 5|episode v;1980
A New Hope|star wars|episode 4|episode iv;1977
Return of the Jedi|episode 6|episode vi;1983
The Force Awakens|force awakens|episode 7|episode vii;2015
The Phantom Menace|phantom menace|episode 1|episode i;1999
Revenge of the Sith|episode 3|episode iii;2005
Rogue One;2016
The Last Jedi|last jedi|episode 8|episode viii;2017
Attack of the Clones|episode 2|episode ii;2002
The Rise of Skywalker|rise of skywalker|episode 9|episode ix;2019
Solo;2018"""
swf = [(l.split(';')[0], int(l.split(';')[1])) for l in SWF.split('\n')]
add_ds('swfilm', [(n.split('|')[0], n.split('|')[1:]) for n, _ in swf])
for t in [1990, 2010]:
    closest(f'Name a live-action Star Wars movie released closest to {t}', POP, 'k-swfilm', 'swfilm', t, str(t), {i: [y] for i, (_, y) in enumerate(swf)}, fmt_yr, 'abs', 25)
BP = """Titanic;1997
Forrest Gump;1994
The Godfather|godfather;1972
Oppenheimer;2023
Gladiator;2000
The Lord of the Rings: The Return of the King|return of the king|lord of the rings;2003
Parasite;2019
Schindler's List|schindlers list;1993
Rocky;1976
The Silence of the Lambs|silence of the lambs;1991
Braveheart;1995
Everything Everywhere All at Once|everything everywhere;2022
The Departed|departed;2006
Slumdog Millionaire;2008
Casablanca;1943
Gone with the Wind;1939
The Sound of Music|sound of music;1965
No Country for Old Men;2007
American Beauty;1999
Moonlight;2016
Green Book;2018
Argo;2012
The King's Speech|kings speech;2010
12 Years a Slave|twelve years a slave;2013
The Shape of Water|shape of water;2017
Spotlight;2015
Birdman;2014
A Beautiful Mind|beautiful mind;2001
Chicago;2002
Million Dollar Baby;2004
Crash;2005
The Hurt Locker|hurt locker;2009
The Artist|artist;2011
Shakespeare in Love;1998
The English Patient|english patient;1996
Dances with Wolves;1990
Unforgiven;1992
Rain Man;1988
Nomadland;2020
CODA;2021
Anora;2024
The Godfather Part II|godfather part 2|godfather 2|godfather part ii;1974
Driving Miss Daisy;1989
Platoon;1986
Amadeus;1984
One Flew Over the Cuckoo's Nest|one flew over the cuckoos nest|cuckoos nest;1975
Annie Hall;1977
The Sting|sting;1973
Kramer vs. Kramer|kramer vs kramer;1979
Gandhi;1982
The Deer Hunter|deer hunter;1978
Out of Africa;1985
The Last Emperor|last emperor;1987
Terms of Endearment;1983
Ordinary People;1980
Chariots of Fire;1981"""
bp = [(l.split(';')[0], int(l.split(';')[1])) for l in BP.split('\n')]
add_ds('bestpic', [(n.split('|')[0], n.split('|')[1:]) for n, _ in bp])
rare('Name a movie that won Best Picture at the Oscars (1972 or later, plus a few classics)', POP, 'bestpic', 'bestpic', range(len(bp)))
for t in [1980, 1996, 2012]:
    closest(f'Name a Best Picture winner from closest to {t}', POP, 'k-bestpic', 'bestpic', t, str(t), {i: [y] for i, (_, y) in enumerate(bp)}, fmt_yr, 'abs', 15)
CITY_POP = {'New York': 8.80, 'Los Angeles': 3.90, 'Chicago': 2.75, 'Houston': 2.30, 'Phoenix': 1.61, 'Philadelphia': 1.60, 'San Antonio': 1.43,
            'San Diego': 1.39, 'Dallas': 1.30, 'San Jose': 1.01, 'Austin': 0.96, 'Jacksonville': 0.95, 'Fort Worth': 0.92, 'Columbus': 0.91,
            'Indianapolis': 0.89, 'Charlotte': 0.87, 'San Francisco': 0.87, 'Seattle': 0.74, 'Denver': 0.72, 'Washington, D.C.': 0.69,
            'Nashville': 0.69, 'Oklahoma City': 0.68, 'El Paso': 0.68, 'Boston': 0.68, 'Portland': 0.65, 'Las Vegas': 0.64, 'Detroit': 0.64,
            'Memphis': 0.63, 'Louisville': 0.63, 'Baltimore': 0.59}
CT = _idx('city30'); assert sorted(CITY_POP) == sorted(CT)
for t, s in [(0.7, '700,000'), (1.0, '1 million'), (2.5, '2.5 million')]:
    closest(f'Name one of the 30 biggest US cities with a population closest to {s} (city limits, 2020 Census)', MIX, 'k-citypop', 'city30', t, s,
            {CT[k]: [v] for k, v in CITY_POP.items()}, lambda v: f'{v:.2f}M', 'ratio', 3)

# ── Variety-first scheduler ──
def build_rounds_v2(mode, seen, frozen, per_round=8):
    q_index = {p['q']: i for i, p in enumerate(PROMPTS)}
    rounds = [[q_index[q] for q in r] for r in frozen]
    used = {i for r in rounds for i in r}
    rng = random.Random(2026 if mode == 'r' else 2027)
    pool = [i for i, p in enumerate(PROMPTS) if p['m'] == mode and p['q'] not in seen and i not in used]
    grp = lambda i: KGROUP.get(PROMPTS[i]['kind']) or GROUP.get(PROMPTS[i]['ds'], PROMPTS[i]['ds'])
    is_letter = lambda i: PROMPTS[i]['kind'].endswith(('-start', '-has', '-end'))
    last_used, kind_uses = {}, {}
    for rn, r in enumerate(rounds):
        for i in r:
            last_used[grp(i)] = rn; kind_uses[PROMPTS[i]['kind']] = kind_uses.get(PROMPTS[i]['kind'], 0) + 1
    while True:
        rn = len(rounds)
        by_group = {}
        for i in pool:
            by_group.setdefault(grp(i), []).append(i)
        # least recently used groups first; brand-new topics win ties
        order = sorted(by_group, key=lambda g: (last_used.get(g, -99), rng.random()))
        repeats_left = 0 if mode == 'r' else 2      # topics allowed to return from the round just before
        picked, letters, cats = [], 0, {}
        for g in order:
            if len(picked) >= per_round: break
            cands = sorted((i for i in by_group[g] if kind_uses.get(PROMPTS[i]['kind'], 0) < 3), key=lambda i: (kind_uses.get(PROMPTS[i]['kind'], 0), is_letter(i), rng.random()))
            choice = next((i for i in cands if not (is_letter(i) and letters >= (1 if rn < 8 else 2)) and cats.get(PROMPTS[i]['c'], 0) < (3 if (mode == 'r' and rn < 8) else 4)), None)
            if choice is None: continue
            if last_used.get(g, -99) >= rn - 1:
                if repeats_left <= 0: continue
                repeats_left -= 1
            picked.append(choice); letters += is_letter(choice); cats[PROMPTS[choice]['c']] = cats.get(PROMPTS[choice]['c'], 0) + 1
        if len(picked) < per_round: break
        # a round is only worth keeping if most of it comes from topics that did not appear last round
        for i in picked:
            pool.remove(i); last_used[grp(i)] = rn; kind_uses[PROMPTS[i]['kind']] = kind_uses.get(PROMPTS[i]['kind'], 0) + 1
        rng.shuffle(picked); rounds.append(picked)
    return rounds
