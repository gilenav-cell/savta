# Batch 3: more one-off topics and more kinds of Closest question.
GROUP.update({'acc': 'conf', 'sec': 'conf', 'bigten': 'conf'})
KGROUP.update({'k-sbyear': 'champs', 'k-nbayear': 'champs', 'k-wsyear': 'champs',
               'k-pixar': 'movieyear', 'k-disney': 'movieyear', 'k-swfilm': 'movieyear', 'k-bestpic': 'movieyear', 'k-xmas': 'movieyear'})

simple('veg', """
Carrot|carrots
Broccoli
Potato|potatoes
Corn
Lettuce
Spinach
Onion|onions
Cucumber
Celery
Peas|pea
Green beans|green bean|string beans
Cauliflower
Bell pepper|pepper|peppers
Tomato
Asparagus
Zucchini
Kale
Cabbage
Mushroom|mushrooms
Sweet potato|yam|yams
Brussels sprouts|brussel sprouts
Squash|butternut squash
Eggplant
Beet|beets
Radish
Garlic
Pumpkin
Avocado
Artichoke
Okra
Turnip
Leek
Arugula
Bok choy
Collard greens|collards
Parsnip
Jalapeno
Edamame
Scallion|green onion|green onions
Shallot
Fennel
Rutabaga
Swiss chard|chard
Kohlrabi
Watercress
Endive
Radicchio
Jicama
Rhubarb
Daikon
""", ['Name a vegetable'], FOOD)
simple('pizzatop', """
Pepperoni
Sausage
Mushrooms|mushroom
Cheese|extra cheese|mozzarella
Onions|onion
Bacon
Green peppers|peppers|bell peppers
Pineapple
Olives|black olives
Ham
Chicken
Spinach
Tomatoes|tomato
Jalapenos|jalapeno
Basil
Banana peppers
Anchovies|anchovy
Ground beef|beef|hamburger
Garlic
Meatballs|meatball
Canadian bacon
Feta
Artichokes|artichoke
Ricotta
Prosciutto
Salami
Arugula
Broccoli
Eggplant
Sun-dried tomatoes|sundried tomatoes
Hot honey
Goat cheese
Pesto
Barbecue chicken|bbq chicken
Buffalo chicken
Steak
Shrimp
Zucchini
Corn
Egg
Capers
Roasted red peppers
""", ['Name a pizza topping'], FOOD)
simple('dessert', """
Ice cream
Cake|chocolate cake
Cookies|cookie
Brownies|brownie
Pie
Cheesecake
Cupcake|cupcakes
Donut|doughnut|donuts
Pudding
Apple pie
Tiramisu
S'mores|smores
Fudge
Milkshake
Sundae
Creme brulee
Macarons|macaron
Cannoli
Churros|churro
Cobbler|peach cobbler
Banana pudding
Key lime pie
Pumpkin pie
Pecan pie
Gelato
Sorbet
Flan
Baklava
Eclair
Mousse|chocolate mousse
Tres leches
Carrot cake
Red velvet cake|red velvet
Lava cake
Cinnamon roll
Banana split
Funnel cake
Beignets|beignet
Crepes|crepe
Tart|fruit tart
Souffle
Strawberry shortcake|shortcake
Jello
Popsicle
Frozen yogurt|froyo
Rice Krispie treats|rice krispie treat|rice crispy treats
Mochi
Bread pudding
Panna cotta
Cream puff|profiterole
Whoopie pie
Blondie|blondies
Trifle
Baked Alaska
Bananas Foster
Lemon bars|lemon bar
Custard
Pavlova
Boston cream pie
Cake pops|cake pop
""", ['Name a dessert'], FOOD)
simple('breakfast', """
Eggs|egg|scrambled eggs
Bacon
Pancakes|pancake
Waffles|waffle
Cereal
Toast
Sausage
Oatmeal
Bagel
French toast
Hash browns|hashbrowns
Yogurt
Muffin
Omelet|omelette
Biscuits|biscuit
Grits
Granola
Croissant
Breakfast burrito
Avocado toast
English muffin
Smoothie
Breakfast sandwich
Home fries
Quiche
Ham
Pop-Tarts|pop tart|pop tarts
Eggs Benedict
Biscuits and gravy
Scone
Danish
Parfait
Steak and eggs
Corned beef hash|hash
Lox
Chilaquiles
Huevos rancheros
Shakshuka
Cream of Wheat
Toaster Strudel
Banana bread
Coffee cake
Scrapple
Chicken and waffles
Overnight oats
Acai bowl
Frittata
Crepes
""", ['Name a breakfast food'], FOOD)
simple('condiment', """
Ketchup
Mustard
Mayonnaise|mayo
Ranch
Hot sauce|tabasco
Barbecue sauce|bbq sauce|bbq
Soy sauce
Salsa
Relish
Sriracha
Honey mustard
Tartar sauce
Worcestershire sauce|worcestershire
Steak sauce|a1
Horseradish
Guacamole
Hummus
Aioli
Pesto
Tzatziki
Chimichurri
Wasabi
Teriyaki
Buffalo sauce
Vinegar|malt vinegar
Honey
Maple syrup|syrup
Sour cream
Cocktail sauce
Thousand Island
Hoisin
Fish sauce
Chili crisp
Gochujang
Harissa
Chutney
Duck sauce
Sweet and sour sauce|sweet and sour
Chick-fil-A sauce|chick fil a sauce
Yum yum sauce
Remoulade
Fry sauce
""", ['Name a condiment or sauce'], FOOD)
simple('friends', """
Rachel|rachel green
Ross|ross geller
Joey|joey tribbiani
Chandler|chandler bing
Monica|monica geller
Phoebe|phoebe buffay
Gunther
Janice
Mike|mike hannigan
Carol
Emily
Richard|richard burke
Ben
Emma
Ursula
Susan
Jack Geller|jack
Judy Geller|judy
Frank Jr.|frank
Estelle
Mr. Heckles|heckles
Marcel
David
Paolo
Tag
Pete|pete becker
Kathy
Charlie
Mona
Julie
Barry
Mindy
Eddie
Erica
""", ['Name a character from Friends'], POP)
simple('simpsons', """
Homer|homer simpson
Bart|bart simpson
Lisa|lisa simpson
Marge|marge simpson
Maggie|maggie simpson
Mr. Burns|burns|montgomery burns
Ned Flanders|flanders|ned
Krusty|krusty the clown
Milhouse
Moe|moe szyslak
Apu
Chief Wiggum|wiggum
Ralph|ralph wiggum
Smithers
Nelson|nelson muntz
Principal Skinner|skinner
Barney|barney gumble
Sideshow Bob
Grandpa|abe|abe simpson|grampa
Patty
Selma
Lenny
Carl
Comic Book Guy
Groundskeeper Willie|willie
Edna Krabappel|mrs krabappel|krabappel
Otto
Dr. Hibbert|hibbert
Dr. Nick|dr nick riviera
Reverend Lovejoy|lovejoy
Mayor Quimby|quimby
Kent Brockman
Troy McClure
Lionel Hutz
Fat Tony
Martin|martin prince
Santa's Little Helper|santas little helper
Itchy
Scratchy
Cletus
Duffman
Professor Frink|frink
Rod
Todd
Maude|maude flanders
Jimbo
Kang
Kodos
Disco Stu
Hans Moleman|moleman
Superintendent Chalmers|chalmers
""", ['Name a character from The Simpsons'], POP)
simple('toystory', """
Woody
Buzz Lightyear|buzz
Jessie
Rex
Mr. Potato Head|potato head
Slinky Dog|slinky
Hamm
Bo Peep
Andy
Sid
Bullseye
Forky
Lotso|lots o huggin bear
Mrs. Potato Head
The Aliens|aliens|little green men
Zurg|emperor zurg
Stinky Pete|the prospector|prospector
Barbie
Ken
Wheezy
Sarge|army men|green army men
Bonnie
Duke Caboom
Gabby Gabby
Ducky
Bunny
Mr. Pricklepants|pricklepants
Trixie
Buttercup
Dolly
Al|al mcwhiggin
RC
Molly
""", ['Name a character from the Toy Story movies'], POP)
simple('fellowship', "Frodo|frodo baggins\nGandalf\nAragorn|strider\nLegolas\nSam|samwise|samwise gamgee\nGimli\nMerry\nPippin\nBoromir", ['Name a member of the Fellowship of the Ring'], POP)
simple('boyband', """
Justin Timberlake|justin
Nick Carter|nick
Lance Bass|lance
Joey Fatone|joey
AJ McLean|aj
JC Chasez|jc
Brian Littrell|brian
Kevin Richardson|kevin
Howie Dorough|howie|howie d
Chris Kirkpatrick|chris
""", ['Name a member of NSYNC or the Backstreet Boys'], POP)
simple('villain', """
Scar
Ursula
Maleficent
Jafar
Cruella de Vil|cruella|cruella deville
Gaston
Captain Hook|hook
The Evil Queen|evil queen|the queen
Hades
Mother Gothel|gothel
Hans|prince hans
Dr. Facilier|facilier|shadow man
Yzma
Shere Khan
Lady Tremaine|wicked stepmother|stepmother|evil stepmother
Queen of Hearts
Frollo|judge frollo
Shan Yu
Governor Ratcliffe|ratcliffe
Clayton
Syndrome
Lotso
Randall
Tamatoa
Te Ka
King Candy|turbo
Bellwether
Madam Mim
Prince John
Edgar
Stromboli
Chernabog
The Horned King|horned king
Ratigan|professor ratigan
Hopper
Ernesto de la Cruz|ernesto
""", ['Name a Disney or Pixar villain'], POP)
simple('videogame', """
Mario|super mario|super mario bros
Call of Duty|cod
Pokemon
Zelda|legend of zelda|the legend of zelda
Minecraft
Fortnite
Grand Theft Auto|gta
Halo
Madden
FIFA|ea fc
Sonic|sonic the hedgehog
Super Smash Bros|smash bros|smash
Mario Kart
Tetris
Pac-Man|pacman
The Sims|sims
Roblox
Animal Crossing
Final Fantasy
Donkey Kong
Street Fighter
Mortal Kombat
Resident Evil
Assassin's Creed|assassins creed
God of War
The Elder Scrolls|elder scrolls|skyrim
Fallout
World of Warcraft|warcraft|wow
League of Legends|league
Overwatch
Kirby
Metroid
Tomb Raider
Crash Bandicoot|crash
Spyro
Guitar Hero
Rock Band
Wii Sports
NBA 2K|2k
Need for Speed
Gran Turismo
Forza
Destiny
Apex Legends|apex
Valorant
Counter-Strike|counter strike|cs go
Red Dead Redemption|red dead
The Last of Us|last of us
Uncharted
Metal Gear|metal gear solid
Mega Man|megaman
Diablo
Borderlands
BioShock
Mass Effect
Dark Souls
Elden Ring
The Witcher|witcher
Battlefield
Just Dance
Angry Birds
Candy Crush
Among Us
Rocket League
Splatoon
Star Fox
Kingdom Hearts
Tony Hawk's Pro Skater|tony hawk
Tekken
Doom
Portal
Gears of War
Dance Dance Revolution|ddr
GoldenEye|goldeneye 007
The Oregon Trail|oregon trail
SimCity
Civilization|civ
Stardew Valley
Space Invaders
Frogger
Galaga
Duck Hunt
""", ['Name a video game or video game series'], POP)
simple('acc', """
Duke
North Carolina|unc|carolina
Virginia|uva
Virginia Tech|vt|va tech
Clemson
Florida State|fsu
Miami
Notre Dame
NC State|north carolina state
Louisville
Georgia Tech
Wake Forest|wake
Syracuse
Pittsburgh|pitt
Boston College|bc
Stanford
Cal|california|berkeley
SMU
""", ['Name a school in the ACC'], SP)
simple('sec', """
Alabama|bama
Georgia|uga
LSU
Florida
Tennessee
Texas
Auburn
Texas A&M|texas a and m|a&m
Oklahoma
Ole Miss|mississippi
Kentucky
Arkansas
South Carolina
Missouri|mizzou
Mississippi State
Vanderbilt|vandy
""", ['Name a school in the SEC'], SP)
simple('bigten', """
Ohio State|osu
Michigan
Penn State
Michigan State
Wisconsin
USC|southern cal|southern california
Oregon
Iowa
Nebraska
UCLA
Washington
Minnesota
Illinois
Indiana
Purdue
Maryland
Northwestern
Rutgers
""", ['Name a school in the Big Ten'], SP)
simple('ballsport', """
Soccer
Basketball
Football
Baseball
Tennis
Golf
Volleyball
Softball
Bowling
Rugby
Cricket
Ping pong|table tennis
Lacrosse
Pool|billiards
Pickleball
Racquetball
Kickball
Dodgeball
Water polo
Field hockey
Handball
Squash
Polo
Bocce
Croquet
Tetherball
Four square
Wiffle ball
Skee-Ball|skeeball
Foosball
Spikeball
Beach volleyball
Jai alai
Netball
Snooker
Futsal
Hurling
""", ['Name a sport or game played with a ball'], SP)
simple('airline', """
Delta
American|american airlines
United
Southwest
JetBlue|jet blue
Spirit
Alaska|alaska airlines
Frontier
British Airways
Emirates
Lufthansa
Air France
Hawaiian|hawaiian airlines
Allegiant
Qatar Airways|qatar
Air Canada
Virgin Atlantic|virgin
Qantas
Singapore Airlines
KLM
Ryanair
Turkish Airlines
Japan Airlines|jal
Cathay Pacific
Etihad
Aer Lingus
Iberia
Aeromexico
Korean Air
Avianca
LATAM
Copa
easyJet
Icelandair
TAP Air Portugal|tap
Air New Zealand
WestJet
Sun Country
Breeze
El Al
Air India
Pan Am
TWA
Continental
US Airways
""", ['Name an airline'], MIX)
simple('social', """
Instagram|insta|ig
TikTok
Facebook
X|twitter
Snapchat
YouTube
LinkedIn
Reddit
Pinterest
WhatsApp
Threads
Discord
Tumblr
BeReal
Twitch
Telegram
Myspace
Vine
WeChat
Bluesky
Nextdoor
Messenger|facebook messenger
Truth Social
Clubhouse
Friendster
Google+|google plus
Flickr
Quora
Yik Yak
Kik
Strava
Letterboxd
Goodreads
Mastodon
Periscope
""", ['Name a social media app or site'], MIX)
simple('streaming', """
Netflix
Hulu
Disney+|disney plus
Max|hbo max|hbo
Prime Video|amazon prime|prime|amazon prime video|amazon
Apple TV+|apple tv|apple tv plus
Peacock
Paramount+|paramount plus|paramount
YouTube TV|youtube
ESPN+|espn plus|espn
Tubi
Pluto TV|pluto
Discovery+|discovery plus
Sling TV|sling
The Roku Channel|roku
Crunchyroll
Fubo|fubotv
Starz
Showtime
AMC+|amc plus
BritBox
Shudder
Philo
Freevee
Quibi
Vudu|fandango at home
Crackle
BET+|bet plus
MGM+|mgm plus|epix
""", ['Name a streaming service'], MIX)
simple('clothing', """
Nike
Adidas
Gap
Levi's|levis
H&M|h and m
Zara
Under Armour
Lululemon|lulu
Old Navy
Ralph Lauren|polo
Gucci
American Eagle
Patagonia
The North Face|north face
Calvin Klein
Tommy Hilfiger|tommy
Abercrombie & Fitch|abercrombie
Hollister
Louis Vuitton
Champion
Vans
Puma
Supreme
J.Crew|j crew
Banana Republic
Uniqlo
Carhartt
Columbia
Vineyard Vines
Hanes
Forever 21
Express
Aeropostale
Burberry
Prada
Chanel
Versace
Dior
Balenciaga
Armani
Hugo Boss|boss
Lacoste
Wrangler
Dickies
Brooks Brothers
Anthropologie
Urban Outfitters
Free People
Madewell
Athleta
Reebok
New Balance
Converse
Guess
Fruit of the Loom
Shein
L.L.Bean|ll bean
Eddie Bauer
Michael Kors
Coach
Skims
Victoria's Secret|victorias secret
""", ['Name a clothing brand'], MIX)
simple('tool', """
Hammer
Screwdriver
Wrench
Pliers
Tape measure|measuring tape
Drill
Saw|hand saw
Level
Utility knife|box cutter
Allen wrench|hex key|allen key
Socket wrench|ratchet|socket set
Chisel
Crowbar|pry bar
Sandpaper
Clamp
Stud finder
Wire cutters
Vise grips|locking pliers
Mallet
File
Hacksaw
Needle-nose pliers|needle nose
Flashlight
Nails|nail
Screws|screw
Duct tape
Putty knife
Staple gun
Caulk gun
Pipe wrench
Adjustable wrench|crescent wrench
Wire strippers
Tin snips
Bolt cutters
Multimeter
Zip ties
Square|speed square
WD-40|wd40
Chalk line
Torque wrench
Drill bits
""", ["Name something you'd find in a toolbox"], MIX)
simple('appliance', """
Refrigerator|fridge
Oven
Microwave
Dishwasher
Stove|range|stovetop
Toaster
Blender
Coffee maker|coffee pot|coffee machine
Air fryer
Freezer
Mixer|stand mixer|kitchenaid
Slow cooker|crock pot|crockpot
Instant Pot|pressure cooker
Toaster oven
Food processor
Kettle|electric kettle
Waffle maker|waffle iron
Rice cooker
Garbage disposal|disposal
Juicer
Griddle
Hand mixer
Espresso machine
Deep fryer
Bread maker
Panini press
Can opener
Ice maker
Range hood|vent hood|hood
Wine fridge
Keurig
Dehydrator
Popcorn maker
Immersion blender
""", ['Name a kitchen appliance'], MIX)
simple('bird', """
Eagle|bald eagle
Robin
Cardinal
Blue jay|bluejay
Owl
Hawk
Crow
Pigeon
Sparrow
Duck
Goose
Swan
Parrot
Penguin
Flamingo
Hummingbird
Woodpecker
Seagull|gull
Turkey
Chicken
Ostrich
Peacock
Pelican
Falcon
Raven
Dove
Finch
Canary
Parakeet|budgie
Oriole
Bluebird
Mockingbird
Vulture
Heron
Crane
Stork
Emu
Toucan
Macaw
Cockatoo
Quail
Pheasant
Puffin
Albatross
Kiwi
Wren
Chickadee
Starling
Swallow
Magpie
Kingfisher
Osprey
Condor
Egret
Ibis
Loon
Roadrunner
Nightingale
Goldfinch
Cuckoo
Kookaburra
Cassowary
""", ['Name a bird'], MIX)
simple('sea', """
Shark
Dolphin
Whale
Octopus
Sea turtle|turtle
Jellyfish
Crab
Lobster
Starfish|sea star
Seal
Squid
Clownfish
Seahorse
Stingray
Sea lion
Orca|killer whale
Shrimp
Eel
Tuna
Salmon
Swordfish
Manatee
Sea otter|otter
Walrus
Oyster
Clam
Sea urchin|urchin
Coral
Manta ray
Barracuda
Narwhal
Beluga
Pufferfish|blowfish
Anglerfish
Marlin
Sea cucumber
Sea anemone|anemone
Krill
Scallop
Mussel
Cuttlefish
Lionfish
Porpoise
Nautilus
Dugong
""", ['Name an animal that lives in the ocean'], MIX)
simple('language', """
English
Spanish
French
Chinese|mandarin
German
Italian
Japanese
Portuguese
Russian
Arabic
Hindi
Korean
Latin
Greek
Dutch
Hebrew
Swedish
Polish
Turkish
Vietnamese
Thai
Tagalog|filipino
Swahili
Bengali
Urdu
Persian|farsi
Punjabi
Irish|gaelic
Norwegian
Danish
Finnish
Hungarian
Czech
Romanian
Ukrainian
Indonesian
Cantonese
Tamil
Icelandic
Welsh
Croatian
Serbian
Bulgarian
Afrikaans
Zulu
Hawaiian
Navajo
Yiddish
Esperanto
Sign language|american sign language|asl
Basque
Catalan
Amharic
Yoruba
Nepali
Mongolian
Quechua
Maltese
""", ['Name a language'], MIX)
simple('gem', """
Diamond
Ruby
Emerald
Sapphire
Pearl
Opal
Amethyst
Topaz
Jade
Garnet
Turquoise
Aquamarine
Onyx
Quartz|rose quartz
Amber
Peridot
Citrine
Tanzanite
Moonstone
Tourmaline
Lapis lazuli|lapis
Obsidian
Agate
Jasper
Alexandrite
Morganite
Malachite
Tiger's eye|tigers eye
Zircon
Spinel
""", ['Name a gemstone'], MIX)
simple('natpark', """
Yellowstone
Yosemite
Grand Canyon
Zion
Great Smoky Mountains|smoky mountains|smokies|great smokies
Glacier
Rocky Mountain|rocky mountains
Acadia
Arches
Joshua Tree
Shenandoah
Everglades
Olympic
Grand Teton|tetons|grand tetons
Bryce Canyon|bryce
Denali
Sequoia
Death Valley
Badlands
Redwood|redwoods
Mount Rainier|rainier
Crater Lake
Big Bend
Canyonlands
Capitol Reef
Hawaii Volcanoes|volcanoes
Haleakala
Carlsbad Caverns
Mammoth Cave
Hot Springs
Petrified Forest
Saguaro
Great Sand Dunes
Mesa Verde
Kings Canyon
Lassen Volcanic|lassen
Channel Islands
Pinnacles
Glacier Bay
Kenai Fjords
Katmai
Biscayne
Dry Tortugas
Congaree
Cuyahoga Valley
Indiana Dunes
Isle Royale
Voyageurs
Theodore Roosevelt
Wind Cave
Great Basin
Guadalupe Mountains
Black Canyon of the Gunnison|black canyon
North Cascades
Gateway Arch
New River Gorge
White Sands
Virgin Islands
Gates of the Arctic
Lake Clark
Wrangell-St. Elias|wrangell st elias|wrangell
Kobuk Valley
American Samoa
""", ['Name a US national park'], MIX)

# ── More kinds of Closest question ──
XY = {'Home Alone': [1990], 'Elf': [2003], 'The Grinch': [1966, 2000, 2018], 'A Christmas Story': [1983], "It's a Wonderful Life": [1946],
      'The Polar Express': [2004], "National Lampoon's Christmas Vacation": [1989], 'Die Hard': [1988], 'Rudolph the Red-Nosed Reindeer': [1964],
      'The Santa Clause': [1994], 'Miracle on 34th Street': [1947, 1994], 'Love Actually': [2003], 'A Charlie Brown Christmas': [1965],
      'Frosty the Snowman': [1969], 'The Nightmare Before Christmas': [1993], 'Home Alone 2': [1992], 'White Christmas': [1954],
      'Jingle All the Way': [1996], 'The Holiday': [2006], 'Four Christmases': [2008], 'Bad Santa': [2003], 'Scrooged': [1988],
      'The Muppet Christmas Carol': [1992], 'Fred Claus': [2007], 'Klaus': [2019], 'The Christmas Chronicles': [2018], 'Arthur Christmas': [2011],
      'Jack Frost': [1998], 'Christmas with the Kranks': [2004], 'Deck the Halls': [2006], 'The Family Stone': [2005], 'Gremlins': [1984],
      "Santa Claus Is Comin' to Town": [1970], 'The Year Without a Santa Claus': [1974], 'Last Christmas': [2019], 'Spirited': [2022],
      'Violent Night': [2022], 'Red One': [2024], 'Office Christmas Party': [2016], 'The Family Man': [2000], 'Holiday Inn': [1942],
      'Trading Places': [1983], 'Prancer': [1989], 'Ernest Saves Christmas': [1988], 'Noelle': [2019], 'Happiest Season': [2020],
      'This Christmas': [2007], 'Almost Christmas': [2016], 'The Night Before': [2015], 'The Best Man Holiday': [2013],
      'A Bad Moms Christmas': [2017], "Daddy's Home 2": [2017], 'Surviving Christmas': [2004], 'Unaccompanied Minors': [2006]}
XI = _idx('xmasmovie'); assert all(k in XI for k in XY), [k for k in XY if k not in XI]
for t in [1950, 1975, 1998, 2012]:
    closest(f'Name a Christmas movie released closest to {t}', POP, 'k-xmas', 'xmasmovie', t, str(t), {XI[k]: v for k, v in XY.items()}, fmt_yr, 'abs', 20)

WS = {'Phillies': [1980, 2008], 'Dodgers': [1981, 1988, 2020, 2024, 2025], 'Cardinals': [1982, 2006, 2011], 'Orioles': [1983], 'Tigers': [1984],
      'Royals': [1985, 2015], 'Mets': [1986], 'Twins': [1987, 1991], 'Athletics': [1989], 'Reds': [1990], 'Blue Jays': [1992, 1993],
      'Braves': [1995, 2021], 'Yankees': [1996, 1998, 1999, 2000, 2009], 'Marlins': [1997, 2003], 'Diamondbacks': [2001], 'Angels': [2002],
      'Red Sox': [2004, 2007, 2013, 2018], 'White Sox': [2005], 'Giants': [2010, 2012, 2014], 'Cubs': [2016], 'Astros': [2017, 2022],
      'Nationals': [2019], 'Rangers': [2023]}
assert sorted(y for v in WS.values() for y in v) == [y for y in range(1980, 2026) if y != 1994]
MLBI = {t['nick']: i for i, t in enumerate(MLB)}
for t in [1984, 2001, 2016]:
    closest(f'Name an MLB team that won the World Series closest to {t} (1980 or later)', SP, 'k-wsyear', 'mlb', t, str(t), {MLBI[k]: v for k, v in WS.items()}, fmt_yr, 'abs', 12)

def numlist(ds, text, cat):
    rows = [l.split(';') for l in text.strip().split('\n')]
    add_ds(ds, [(r[0].split('|')[0], r[0].split('|')[1:]) for r in rows])
    return {i: [float(x) for x in r[1].split(',')] for i, r in enumerate(rows)}
TV = numlist('tvshow', """
Friends;1994
The Office|office;2005
Game of Thrones|got;2011
Breaking Bad;2008
Stranger Things;2016
The Simpsons|simpsons;1989
Seinfeld;1989
Grey's Anatomy|greys anatomy;2005
The Sopranos|sopranos;1999
Survivor;2000
American Idol;2002
The Bachelor|bachelor;2002
Saturday Night Live|snl;1975
South Park;1997
Family Guy;1999
Lost;2004
How I Met Your Mother|himym;2005
The Big Bang Theory|big bang theory;2007
Modern Family;2009
Parks and Recreation|parks and rec;2009
The Walking Dead|walking dead;2010
Cheers;1982
The Fresh Prince of Bel-Air|fresh prince;1990
Full House;1987
Boy Meets World;1993
SpongeBob SquarePants|spongebob;1999
Gilmore Girls;2000
Gossip Girl;2007
One Tree Hill;2003
The O.C.|the oc|oc;2003
Scrubs;2001
30 Rock;2006
Arrested Development;2003
It's Always Sunny in Philadelphia|always sunny|its always sunny;2005
New Girl;2011
Brooklyn Nine-Nine|brooklyn 99|brooklyn nine nine;2013
Schitt's Creek|schitts creek;2015
Ted Lasso;2020
Succession;2018
The Mandalorian|mandalorian;2019
Squid Game;2021
Yellowstone;2018
Suits;2011
House;2004
ER;1994
The West Wing|west wing;1999
Sex and the City;1998
Dexter;2006
Glee;2009
Jersey Shore;2009
Keeping Up with the Kardashians|kardashians;2007
Mad Men;2007
The Wire|wire;2002
Law & Order|law and order;1990
The X-Files|x files;1993
Buffy the Vampire Slayer|buffy;1997
Dawson's Creek|dawsons creek;1998
That '70s Show|that 70s show;1998
Everybody Loves Raymond;1996
Frasier;1993
Will & Grace|will and grace;1998
24;2001
Prison Break;2005
Desperate Housewives;2004
Entourage;2004
Community;2009
The Crown|crown;2016
This Is Us;2016
Ozark;2017
The Bear|bear;2022
Wednesday;2022
Bridgerton;2020
The White Lotus|white lotus;2021
Euphoria;2019
Rugrats;1991
Saved by the Bell;1989
M*A*S*H|mash;1972
The Golden Girls|golden girls;1985
Home Improvement;1991
The Fresh Beat? ;0
""".replace("The Fresh Beat? ;0\n", ""), POP)
for t in [1988, 1996, 2003, 2010, 2018]:
    closest(f'Name a hit TV show that premiered closest to {t}', POP, 'k-tvyear', 'tvshow', t, str(t), TV, fmt_yr, 'abs', 15)
TECH = numlist('tech', """
Apple;1976
Google;1998
Amazon;1994
Facebook|meta;2004
Microsoft;1975
Netflix;1997
Tesla;2003
Twitter|x;2006
YouTube;2005
Instagram;2010
Uber;2009
Snapchat|snap;2011
TikTok;2016
Spotify;2006
Airbnb;2008
PayPal;1998
eBay;1995
LinkedIn;2002
Reddit;2005
Pinterest;2010
WhatsApp;2009
Zoom;2011
Tinder;2012
Venmo;2009
Wikipedia;2001
IBM;1911
Intel;1968
Nvidia;1993
Yahoo;1994
Dell;1984
Oracle;1977
Adobe;1982
Samsung;1938
Sony;1946
Nintendo;1889
OpenAI;2015
Dropbox;2007
Twitch;2011
Discord;2015
Lyft;2012
DoorDash;2013
Etsy;2005
Shopify;2006
Salesforce;1999
Zillow;2006
Myspace;2003
AOL|america online;1985
HP|hewlett packard|hewlett-packard;1939
Atari;1972
Slack;2013
SpaceX;2002
Robinhood;2013
Square|block;2009
Stripe;2010
Hulu;2007
Roku;2002
GoPro;2002
Fitbit;2007
Groupon;2008
Yelp;2004
""", MIX)
for t in [1980, 1996, 2004, 2012]:
    closest(f'Name a tech company or app founded closest to {t}', MIX, 'k-tech', 'tech', t, str(t), TECH, fmt_yr, 'abs', 15)
TEAMSZ = numlist('teamsize', """
Basketball;5
Baseball;9
Soccer;11
Football|american football;11
Hockey|ice hockey;6
Volleyball;6
Beach volleyball;2
Water polo;7
Rugby|rugby union;15
Lacrosse;10
Cricket;11
Softball;9
Ultimate Frisbee|ultimate|frisbee;7
Polo;4
Curling;4
Doubles tennis|tennis doubles;2
Handball|team handball;7
Field hockey;11
Netball;7
Rugby sevens|sevens;7
Australian rules football|aussie rules|australian football;18
Quidditch|quadball;7
Tug of war;8
""", SP)
for t, s in [(3, '3'), (8, '8'), (13, '13')]:
    closest(f'Name a team sport with closest to {s} players per side in play at once', SP, 'k-teamsize', 'teamsize', t, f'{s} players', TEAMSZ,
            lambda v: f'{int(v)} players', 'abs', 8)
LAND = numlist('landmark', """
Statue of Liberty;305
Eiffel Tower;1083
Empire State Building|empire state;1454
Burj Khalifa;2717
Washington Monument;555
Big Ben;316
Leaning Tower of Pisa|tower of pisa|leaning tower;186
Great Pyramid of Giza|great pyramid|pyramids|pyramid of giza|the pyramids;455
Gateway Arch|st louis arch|the arch;630
Space Needle;605
One World Trade Center|freedom tower|world trade center;1776
Willis Tower|sears tower;1451
CN Tower;1815
Golden Gate Bridge;746
Hoover Dam;726
Taj Mahal;240
Christ the Redeemer;125
US Capitol|capitol|the capitol|capitol building;288
Chrysler Building;1046
Colosseum|coliseum;157
Arc de Triomphe;164
Sydney Opera House;213
London Eye;443
Taipei 101;1667
Petronas Towers;1483
Shanghai Tower;2073
Brooklyn Bridge;276
Lincoln Memorial;99
Mount Rushmore|rushmore;60
The Strat|stratosphere|stratosphere tower;1149
""", MIX)
for t, s in [(150, '150 feet'), (300, '300 feet'), (600, '600 feet'), (1500, '1,500 feet')]:
    closest(f'Name a famous landmark or building about {s} tall (closest wins)', MIX, 'k-landmark', 'landmark', t, s, LAND, lambda v: f'about {v:,.0f} ft', 'ratio', 3)
MONEY = numlist('money', """
George Washington|washington;0.25,1
Abraham Lincoln|lincoln|abe lincoln;0.01,5
Benjamin Franklin|franklin|ben franklin;100
Andrew Jackson|jackson;20
Alexander Hamilton|hamilton;10
Thomas Jefferson|jefferson;0.05,2
Ulysses S. Grant|grant|ulysses grant;50
Franklin D. Roosevelt|fdr|roosevelt|franklin roosevelt;0.10
John F. Kennedy|kennedy|jfk;0.50
Sacagawea;1
Susan B. Anthony|susan b anthony|anthony;1
""", MIX)
def fmt_usd(v): return f'{int(round(v*100))} cents' if v < 1 else f'${int(v)}'
for t, s in [(0.15, '15 cents'), (30, '$30')]:
    closest(f'Name a person pictured on US money whose coin or bill is worth closest to {s}', MIX, 'k-money', 'money', t, s, MONEY, fmt_usd, 'ratio', 4)
import datetime
def doy(m, d): return datetime.date(2026, m, d).timetuple().tm_yday
HOL_TXT = """
Christmas|christmas day;12,25
Halloween;10,31
Independence Day|fourth of july|4th of july|july 4th|july 4|july fourth;7,4
Thanksgiving;11,26
Valentine's Day|valentines|valentines day;2,14
New Year's Day|new years|new years day;1,1
St. Patrick's Day|st patricks|st pattys day|st paddys day|st patricks day;3,17
Easter;4,5
Memorial Day;5,25
Labor Day;9,7
New Year's Eve|new years eve|nye;12,31
Mother's Day|mothers day;5,10
Father's Day|fathers day;6,21
Christmas Eve;12,24
Veterans Day;11,11
Martin Luther King Jr. Day|mlk day|mlk|martin luther king day;1,19
Presidents' Day|presidents day;2,16
Cinco de Mayo;5,5
Juneteenth;6,19
Groundhog Day;2,2
April Fools' Day|april fools|april fools day;4,1
Earth Day;4,22
Columbus Day|indigenous peoples day;10,12
Flag Day;6,14
Black Friday;11,27
Boxing Day;12,26
Pi Day;3,14
Tax Day;4,15
Super Bowl Sunday|super bowl;2,8
Mardi Gras|fat tuesday;2,17
"""
hrows = [l.split(';') for l in HOL_TXT.strip().split('\n')]
add_ds('holiday', [(r[0].split('|')[0], r[0].split('|')[1:]) for r in hrows])
HOL = {i: [doy(*map(int, r[1].split(',')))] for i, r in enumerate(hrows)}
def fmt_doy(v): return (datetime.date(2026, 1, 1) + datetime.timedelta(days=int(v) - 1)).strftime('%b %-d')
for m, d, s in [(3, 1, 'March 1'), (6, 1, 'June 1'), (8, 15, 'August 15'), (10, 15, 'October 15'), (12, 5, 'December 5')]:
    closest(f'Name a holiday or occasion that falls closest to {s} (2026 dates)', MIX, 'k-holiday', 'holiday', doy(m, d), s, HOL, fmt_doy, 'abs', 75)
simple_h = rare('Name a holiday or annual occasion on the US calendar', MIX, 'holiday', 'holiday', range(len(hrows)))
