# Batch 5: strictly one-of-a-kind questions. Every topic below is used exactly once.
TV_, MUS = 'TV & Movies', 'Music'

DEX = """Bulbasaur Ivysaur Venusaur Charmander Charmeleon Charizard Squirtle Wartortle Blastoise Caterpie Metapod Butterfree Weedle Kakuna Beedrill
Pidgey Pidgeotto Pidgeot Rattata Raticate Spearow Fearow Ekans Arbok Pikachu Raichu Sandshrew Sandslash Nidoran-F Nidorina Nidoqueen Nidoran-M Nidorino
Nidoking Clefairy Clefable Vulpix Ninetales Jigglypuff Wigglytuff Zubat Golbat Oddish Gloom Vileplume Paras Parasect Venonat Venomoth Diglett Dugtrio
Meowth Persian Psyduck Golduck Mankey Primeape Growlithe Arcanine Poliwag Poliwhirl Poliwrath Abra Kadabra Alakazam Machop Machoke Machamp Bellsprout
Weepinbell Victreebel Tentacool Tentacruel Geodude Graveler Golem Ponyta Rapidash Slowpoke Slowbro Magnemite Magneton Farfetch'd Doduo Dodrio Seel
Dewgong Grimer Muk Shellder Cloyster Gastly Haunter Gengar Onix Drowzee Hypno Krabby Kingler Voltorb Electrode Exeggcute Exeggutor Cubone Marowak
Hitmonlee Hitmonchan Lickitung Koffing Weezing Rhyhorn Rhydon Chansey Tangela Kangaskhan Horsea Seadra Goldeen Seaking Staryu Starmie Mr.Mime Scyther
Jynx Electabuzz Magmar Pinsir Tauros Magikarp Gyarados Lapras Ditto Eevee Vaporeon Jolteon Flareon Porygon Omanyte Omastar Kabuto Kabutops Aerodactyl
Snorlax Articuno Zapdos Moltres Dratini Dragonair Dragonite Mewtwo Mew""".split()
assert len(DEX) == 151 and DEX[24] == 'Pikachu' and DEX[99] == 'Voltorb' and DEX[149] == 'Mewtwo'
DEXNAME = {'Nidoran-F': ('Nidoran (female)', ['nidoran', 'nidoran f', 'nidoran girl']), 'Nidoran-M': ('Nidoran (male)', ['nidoran m', 'nidoran boy']),
           'Mr.Mime': ('Mr. Mime', ['mr mime', 'mister mime']), "Farfetch'd": ("Farfetch'd", ['farfetchd', 'farfetched'])}
POKE_TOP = """Pikachu Charizard Bulbasaur Squirtle Charmander Mewtwo Eevee Jigglypuff Snorlax Meowth Mew Gengar Psyduck Magikarp Gyarados Dragonite
Blastoise Venusaur Raichu Ditto Onix Lapras Geodude Pidgey Rattata Zubat Butterfree Caterpie Vulpix Arcanine Machamp Alakazam Slowpoke Cubone
Articuno Zapdos Moltres Togepi""".split()
order = [p for p in POKE_TOP if p in DEX] + [p for p in DEX if p not in POKE_TOP]
add_ds('pokemon', [DEXNAME.get(p, (p, []))[0:1] + (DEXNAME.get(p, (p, []))[1],) if p in DEXNAME else (p, []) for p in order])
rare('Name one of the original 151 Pokemon', POP, 'pokemon', 'pokemon', range(151))
closest('Name the original Pokemon whose Pokedex number is closest to 100', POP, 'k-pokedex', 'pokemon', 100, 'No. 100',
        {i: [DEX.index(p) + 1] for i, p in enumerate(order)}, lambda v: f'No. {int(v)}', 'abs', 40)

simple('grocery', """
Walmart
Kroger
Costco
Target
Publix
Whole Foods
Trader Joe's|trader joes
Aldi
Food Lion
Safeway
Wegmans
Harris Teeter
Sam's Club|sams club
Lidl
Giant
Meijer
H-E-B|heb
Albertsons
Winn-Dixie|winn dixie
Piggly Wiggly
Stop & Shop|stop and shop
ShopRite
Sprouts
The Fresh Market|fresh market
Hy-Vee|hyvee
Vons
Ralphs
Jewel-Osco|jewel
Save A Lot
WinCo
Ingles
BJ's|bjs
Giant Eagle
Acme
Fred Meyer
King Soopers
Market Basket
Hannaford
Ukrop's|ukrops
Tom Thumb
Shaw's|shaws
Price Chopper
Weis
Bi-Lo|bilo
Food City
IGA
""", ['Name a grocery store chain'], MIX)
simple('fbpos', """
Quarterback|qb
Running back|rb|halfback|tailback
Wide receiver|receiver|wr|wideout
Linebacker|lb|middle linebacker|outside linebacker
Kicker|placekicker
Tight end|te
Cornerback|corner|cb
Safety|free safety|strong safety
Center
Defensive end|de|edge|edge rusher
Punter
Offensive tackle|tackle|left tackle|right tackle
Guard|offensive guard|left guard|right guard
Defensive tackle|dt|nose tackle|nose guard
Fullback|fb
Long snapper
Kick returner|returner|punt returner
Holder
Nickelback|nickel
Gunner
""", ['Name a position on a football team'], SP)
simple('mythical', """
Dragon
Unicorn
Mermaid
Vampire
Werewolf
Zombie
Ghost
Fairy
Bigfoot|sasquatch
Loch Ness Monster|nessie|loch ness
Giant
Troll
Ogre
Goblin
Elf
Centaur
Minotaur
Phoenix
Pegasus
Cyclops
Medusa|gorgon
Leprechaun
Yeti|abominable snowman
Griffin|gryphon
Kraken
Hydra
Sphinx
Gnome
Genie|djinn
Witch
Chupacabra
Pixie
Banshee
Siren
Cerberus
Chimera
Basilisk
Dwarf
Mummy
Wizard
Orc
Gargoyle
Golem
Harpy
Satyr|faun
Nymph
Imp
Ghoul
Wendigo
Jackalope
Mothman
Jersey Devil
Hippogriff
Thunderbird
Selkie
Kelpie
Manticore
Leviathan
""", ['Name a mythical creature'], MIX)
simple('cookie', """
Chocolate chip
Oreo
Sugar cookie|sugar
Oatmeal raisin|oatmeal
Peanut butter
Snickerdoodle
Thin Mints|thin mint
Gingerbread|gingerbread man
Chips Ahoy
Shortbread
Fortune cookie
Samoas|samoa|caramel delites
Nutter Butter
Macaron
Macaroon
Biscotti
Milano
Fig Newton|fig newtons
Animal crackers
Nilla Wafers|vanilla wafers
Tagalongs|tagalong
White chocolate macadamia|macadamia
Gingersnap|ginger snap
Double chocolate
Black and white
Thumbprint
Molasses
Biscoff
Famous Amos
Do-si-dos|do si dos
Trefoils|trefoil
Lorna Doone
Linzer
Snowball|wedding cookie|mexican wedding cookie
Pizzelle
Madeleine
No-bake|no bake
Lofthouse
Teddy Grahams
M&M cookie|m and m
""", ['Name a kind of cookie'], FOOD)
simple('rapper', """
Eminem
Drake
Jay-Z|jay z|jayz
Kanye West|kanye|ye
Kendrick Lamar|kendrick
Snoop Dogg|snoop
Tupac|2pac|tupac shakur
The Notorious B.I.G.|biggie|notorious big|biggie smalls
Lil Wayne
Nicki Minaj|nicki
Cardi B
50 Cent|fifty cent
Dr. Dre|dre
Travis Scott
J. Cole|j cole
Nas
Ice Cube
Post Malone
Megan Thee Stallion|megan
Future
DMX
Ludacris
Missy Elliott|missy
Nelly
Busta Rhymes
LL Cool J
Wiz Khalifa
Kid Cudi
Tyler, the Creator|tyler the creator
A$AP Rocky|asap rocky
21 Savage
Lil Baby
Pitbull
Will Smith|fresh prince
Queen Latifah
Macklemore
Mac Miller
Chance the Rapper|chance
Big Sean
Rick Ross
2 Chainz|two chainz
Juice WRLD|juice world
Doja Cat
Lil Nas X
Jack Harlow
Method Man
Flo Rida
Ja Rule
Lauryn Hill
Ice-T|ice t
Vanilla Ice
MC Hammer|hammer
T.I.|ti
Andre 3000
Lil Uzi Vert
Gucci Mane
Young Thug
Meek Mill
Lil Jon
Soulja Boy
Pusha T
Logic
Quavo
Offset
Lil Kim
Eve
Common
Mos Def
Childish Gambino|donald glover
Tyga
""", ['Name a rapper'], MUS)
simple('furniture', """
Couch|sofa
Chair
Table
Bed
Desk
Dresser
Bookshelf|bookcase
Nightstand
Recliner
Coffee table
Ottoman
Dining table|kitchen table
Stool|bar stool
Bench
Cabinet
Armchair
Loveseat
Futon
Crib
Wardrobe|armoire
TV stand|entertainment center
End table|side table
Rocking chair
Bean bag|bean bag chair
Sectional
Vanity
Chest|trunk
Hutch|china cabinet
Bunk bed
Daybed
Chaise lounge|chaise
Console table
Filing cabinet
Hammock
Shelf
Bar cart
Buffet|sideboard
Headboard
Footstool
High chair
""", ['Name a piece of furniture'], MIX)
simple('river', """
Mississippi
Nile
Amazon
Colorado
Missouri
Hudson
Thames
Ohio
Rio Grande
Potomac
James
Seine
Danube
Ganges
Yangtze
Columbia
Tennessee
Rhine
Jordan
Congo
Yukon
Snake
Arkansas
Red
Delaware
Mekong
Euphrates
Tigris
Volga
Niger
Zambezi
Yellow|huang he
Indus
St. Lawrence|saint lawrence
Susquehanna
Shenandoah
Rappahannock
Savannah
Chattahoochee
Sacramento
Platte
Cumberland
Brazos
Allegheny
Connecticut
Charles
Tiber
Po
Loire
Elbe
Orinoco
Murray
Mackenzie
Appomattox
York
Chicago
Cuyahoga
Wabash
Kentucky
Pecos
""", ['Name a river'], GEO)
simple('got', """
Jon Snow|jon
Daenerys|daenerys targaryen|khaleesi|dany
Tyrion|tyrion lannister
Cersei|cersei lannister
Arya|arya stark
Sansa|sansa stark
Jaime|jaime lannister|jamie lannister
Ned Stark|ned|eddard stark
Joffrey
The Hound|hound|sandor clegane
Bran|bran stark
Khal Drogo|drogo
Brienne|brienne of tarth
Littlefinger|petyr baelish
Hodor
Robb Stark|robb
Theon|theon greyjoy
Samwell Tarly|sam|samwell
Tywin|tywin lannister
The Night King|night king
Varys
Catelyn Stark|catelyn
Jorah|jorah mormont
Melisandre|the red woman
Ygritte
Margaery|margaery tyrell
Davos|davos seaworth
Stannis|stannis baratheon
Bronn
Ramsay|ramsay bolton
The Mountain|mountain|gregor clegane
Tormund
Missandei
Grey Worm
Oberyn|oberyn martell
Gendry
Robert Baratheon|king robert
Olenna|olenna tyrell
Podrick
Euron|euron greyjoy
Gilly
Viserys
Renly
Lyanna Mormont
Shae
Tommen
Rickon
High Sparrow
""", ['Name a character from Game of Thrones'], TV_)
simple('mexfood', """
Taco|tacos
Burrito
Quesadilla
Enchilada|enchiladas
Nachos
Guacamole
Salsa
Tamale|tamales
Fajitas|fajita
Churro|churros
Chimichanga
Queso
Tostada
Chips and salsa|chips
Elote|street corn
Carnitas
Carne asada
Al pastor
Mole
Pozole
Barbacoa
Chilaquiles
Huevos rancheros
Taquito|taquitos|flauta|flautas
Torta
Sopapilla
Empanada
Ceviche
Horchata
Refried beans|beans
Rice|mexican rice|spanish rice
Pico de gallo
Birria
Menudo
Gordita
Sope
Chile relleno
Tortilla
Tres leches
Flan
""", ['Name a Mexican food'], FOOD)
simple('winteroly', """
Skiing|alpine skiing|downhill skiing
Figure skating
Ice hockey|hockey
Snowboarding
Curling
Bobsled|bobsleigh
Speed skating
Luge
Ski jumping
Skeleton
Biathlon
Cross-country skiing|cross country skiing|cross country
Short track|short track speed skating
Freestyle skiing|moguls|aerials
Nordic combined
Ski mountaineering
""", ['Name a sport in the Winter Olympics'], SP)
simple('font', """
Times New Roman|times
Arial
Comic Sans|comic sans ms
Helvetica
Calibri
Courier|courier new
Georgia
Verdana
Impact
Papyrus
Garamond
Futura
Cambria
Tahoma
Trebuchet|trebuchet ms
Century Gothic
Wingdings
Roboto
Palatino
Rockwell
Baskerville
Bodoni
Gill Sans
Lucida|lucida sans|lucida console
Consolas
Segoe|segoe ui
Open Sans
Lato
Montserrat
Bookman
Franklin Gothic
Brush Script
Copperplate
Didot
Optima
Avenir
Century|century schoolbook
Webdings
Monaco
Geneva
""", ['Name a font'], MIX)
simple('zoo', """
Lion
Elephant
Giraffe
Tiger
Monkey
Zebra
Gorilla
Bear|grizzly bear|black bear|brown bear
Penguin
Hippo|hippopotamus
Rhino|rhinoceros
Kangaroo
Panda|giant panda
Polar bear
Flamingo
Crocodile
Alligator
Snake
Chimpanzee|chimp
Orangutan
Leopard
Cheetah
Koala
Sloth
Meerkat
Otter
Seal
Sea lion
Peacock
Parrot
Tortoise
Camel
Llama
Ostrich
Wolf
Red panda
Lemur
Hyena
Warthog
Gazelle
Bison|buffalo
Jaguar
Anteater
Armadillo
Porcupine
Tapir
Okapi
Capybara
Komodo dragon
Iguana
Baboon
Wallaby
Tasmanian devil
Toucan
Emu
Fox
Antelope
Moose
""", ["Name an animal you'd see at a zoo"], MIX)
simple('hanks', """
Forrest Gump
Cast Away|castaway
Toy Story
Saving Private Ryan
Big
Apollo 13
The Green Mile|green mile
Sleepless in Seattle
You've Got Mail|youve got mail
A League of Their Own|league of their own
The Polar Express|polar express
Catch Me If You Can
Philadelphia
The Terminal|terminal
The Da Vinci Code|da vinci code
Captain Phillips
Sully
Elvis
Splash
Turner & Hooch|turner and hooch
The 'Burbs|the burbs|burbs
That Thing You Do!|that thing you do
Road to Perdition
Bridge of Spies
A Man Called Otto|man called otto
Angels & Demons|angels and demons
Saving Mr. Banks|saving mr banks
The Post
A Beautiful Day in the Neighborhood|beautiful day in the neighborhood
Greyhound
News of the World
Finch
Cloud Atlas
Charlie Wilson's War|charlie wilsons war
The Money Pit|money pit
Joe Versus the Volcano|joe vs the volcano
Bachelor Party
Larry Crowne
Inferno
The Ladykillers|ladykillers
Toy Story 2
Toy Story 3
Toy Story 4
Asteroid City
Here
Dragnet
Pinocchio
""", ['Name a movie starring Tom Hanks (voice roles count)'], TV_)
simple('schoolsupply', """
Pencil|pencils
Pen|pens
Notebook
Backpack|book bag|bookbag
Eraser
Ruler
Scissors
Glue|glue stick
Crayons|crayon
Markers|marker
Binder
Folder|folders
Calculator
Highlighter
Paper|loose leaf|notebook paper
Pencil sharpener|sharpener
Stapler
Tape
Colored pencils
Index cards|flash cards|notecards
Protractor
Compass
Lunchbox|lunch box
Pencil case|pencil box|pencil pouch
Sticky notes|post-its|post it notes
Paper clips
Planner|agenda
Textbook
Laptop|chromebook
Hole punch
Composition book
Dry erase marker|expo marker
Sharpie
Trapper Keeper
Clipboard
White-out|whiteout|correction tape
""", ['Name a school supply'], MIX)
simple('island', """
Hawaii|big island
Maui
Cuba
Jamaica
Puerto Rico
Manhattan
Long Island
Bahamas
Bermuda
Iceland
Ireland
Oahu
Kauai
Sicily
Bali
Madagascar
Great Britain|britain
Greenland
Fiji
Tahiti
Bora Bora
Santorini
Mykonos
Ibiza
Crete
Guam
Aruba
Barbados
Key West
Nantucket
Martha's Vineyard|marthas vineyard
Hilton Head
Alcatraz
Catalina|santa catalina
Staten Island
Galapagos|galapagos islands
Easter Island
Tasmania
Sri Lanka
Java
Sumatra
Borneo
Taiwan
Singapore
Malta
Cyprus
Sardinia
Corsica
Mallorca|majorca
Capri
Zanzibar
Maldives
Seychelles
St. Lucia|saint lucia
Antigua
Trinidad
Hispaniola
Cozumel
Okinawa
Newfoundland
Vancouver Island
Prince Edward Island|pei
Chincoteague
Assateague
Roanoke Island
Mackinac|mackinac island
Kodiak
Ellis Island
Molokai
Lanai
Phuket
Rhodes
Corfu
Tenerife
Isle of Man
Australia
New Zealand
Japan
""", ['Name an island'], GEO)
simple('mario', """
Mario
Luigi
Princess Peach|peach
Bowser|king koopa
Yoshi
Toad
Donkey Kong|dk
Wario
Waluigi
Daisy|princess daisy
Rosalina
Koopa Troopa|koopa
Goomba
Bowser Jr.|bowser junior
Diddy Kong
Toadette
Shy Guy
Birdo
Boo|king boo
Kamek
Lakitu
Piranha Plant
Dry Bones
Pauline
Chain Chomp
Bob-omb|bobomb
Bullet Bill
Hammer Bro|hammer bros
Wiggler
Petey Piranha
Baby Mario
Baby Luigi
Captain Toad
Nabbit
Cappy
""", ['Name a character from the Super Mario games'], POP)
simple('chips', """
Lay's|lays
Doritos
Cheetos
Pringles
Ruffles
Fritos
Tostitos
Sun Chips|sunchips
Takis
Funyuns
Cape Cod
Kettle|kettle brand
Utz
Wise
Herr's|herrs
Zapp's|zapps
Popchips
Stacy's|stacys
Bugles
Munchos
Smartfood
Pirate's Booty|pirates booty
Terra
Miss Vickie's|miss vickies
Santitas
Mission
Route 11
Popcorners
Veggie Straws
Chex Mix
Combos
Baked Lay's|baked lays
Hot Cheetos|flamin hot cheetos
Cool Ranch Doritos|cool ranch
Lay's Stax|stax
Old Dutch
Snyder's|snyders
Rold Gold
""", ['Name a brand of chips or crunchy snacks'], FOOD)
simple('countrysinger', """
Dolly Parton|dolly
Johnny Cash
Garth Brooks
Taylor Swift
Carrie Underwood
Luke Bryan
Morgan Wallen
George Strait
Tim McGraw
Shania Twain|shania
Kenny Chesney
Blake Shelton
Miranda Lambert
Willie Nelson|willie
Reba McEntire|reba
Luke Combs
Chris Stapleton
Keith Urban
Brad Paisley
Alan Jackson
Toby Keith
Faith Hill
Zach Bryan
Kacey Musgraves
Jason Aldean
Eric Church
Thomas Rhett
Kane Brown
Lainey Wilson
Hank Williams
Patsy Cline
Loretta Lynn
Merle Haggard
Waylon Jennings
Kenny Rogers
Randy Travis
Dierks Bentley
Darius Rucker
Sam Hunt
Jelly Roll
Tyler Childers
Cody Johnson
Maren Morris
Kelsea Ballerini
George Jones
Conway Twitty
Trisha Yearwood
Martina McBride
LeAnn Rimes
Billy Ray Cyrus
Dwight Yoakam
Travis Tritt
Vince Gill
Brooks & Dunn|brooks and dunn
Rascal Flatts
Zac Brown Band|zac brown
Florida Georgia Line
Alabama
The Chicks|dixie chicks
Lady A|lady antebellum
Sturgill Simpson
Riley Green
Bailey Zimmerman
Jon Pardi
Old Dominion
Dan + Shay|dan and shay
Tracy Lawrence
Clint Black
Josh Turner
Scotty McCreery
""", ['Name a country music artist'], MUS)
simple('weather', """
Rain
Snow
Sunny|sun|sunshine
Wind|windy
Thunderstorm|storm|thunder
Tornado
Hurricane
Hail
Lightning
Fog|foggy
Cloudy|clouds|overcast
Blizzard
Sleet
Drought
Heat wave
Flood|flooding|flash flood
Freezing rain
Drizzle
Mist
Monsoon
Typhoon
Cyclone
Dust storm|sandstorm
Ice storm
Frost
Humidity|humid
Nor'easter|noreaster
Derecho
Waterspout
Haze
Smog
Rainbow
Dew
Wind chill
Tropical storm
Squall
""", ['Name a type of weather'], SCI)
simple('carmodel', """
Camry|toyota camry
Civic|honda civic
Mustang|ford mustang
F-150|f150|ford f-150
Accord|honda accord
Corolla|toyota corolla
Silverado|chevy silverado
Model 3|tesla model 3
Wrangler|jeep wrangler
Prius
Corvette
RAV4|rav 4
CR-V|crv
Tacoma
Explorer
Model Y
Altima
Camaro
Charger
Challenger
Tahoe
Suburban
Highlander
4Runner|4 runner
Tundra
Sienna
Odyssey
Pilot
Jetta
Beetle|vw beetle|bug
Outback
Forester
Rogue
Sonata
Elantra
Telluride
Carnival
Bronco
Ranger
Focus
Fusion
Taurus
Escalade
Grand Cherokee
Cherokee
Durango
Caravan|grand caravan
Miata
Cybertruck
Model S
Model X
Malibu
Impala
Equinox
Escape
Expedition
Sentra
Maxima
Pathfinder
Supra
Land Cruiser
Sequoia
Soul
Sorento
Optima|k5
Santa Fe
Tucson
Golf|gti
Passat
Impreza|wrx
Pacifica
Viper
PT Cruiser
Yukon
Sierra
911|porsche 911
Leaf|nissan leaf
Bolt|chevy bolt
Ridgeline
Fit|honda fit
""", ['Name a car model (the model, not the brand)'], MIX)
simple('reality', """
Survivor
The Bachelor|bachelor
American Idol
Big Brother
The Amazing Race|amazing race
Keeping Up with the Kardashians|kardashians|the kardashians
Jersey Shore
The Voice|voice
Dancing with the Stars
Love Island
Love Is Blind
The Real Housewives|real housewives|housewives
The Bachelorette|bachelorette
Top Chef
Shark Tank
The Masked Singer|masked singer
America's Got Talent|americas got talent|agt
The Real World|real world
The Challenge|challenge
Below Deck
Vanderpump Rules
Selling Sunset
Too Hot to Handle
The Circle|circle
Hell's Kitchen|hells kitchen
MasterChef
Queer Eye
RuPaul's Drag Race|drag race|rupauls drag race
Teen Mom
90 Day Fiance
Married at First Sight
Bachelor in Paradise
Fear Factor
The Apprentice|apprentice
America's Next Top Model|top model|americas next top model
The Biggest Loser|biggest loser
Project Runway
Storage Wars
Pawn Stars
Deadliest Catch
Duck Dynasty
Dance Moms
Say Yes to the Dress
The Simple Life|simple life
Laguna Beach
The Hills|hills
The Traitors|traitors
Naked and Afraid
The Great British Baking Show|great british bake off|bake off
Chopped
American Ninja Warrior
The Osbournes|osbournes
Fixer Upper
House Hunters
Temptation Island
The Ultimatum|ultimatum
Summer House
Southern Charm
Cops
Wipeout
""", ['Name a reality TV show'], TV_)
simple('unit', """
Inch|inches
Foot|feet
Mile|miles
Pound|pounds
Meter|meters
Yard|yards
Gallon|gallons
Ounce|ounces
Centimeter|centimeters
Kilometer|kilometers
Liter|liters
Cup|cups
Gram|grams
Kilogram|kilograms|kilo
Second|seconds
Minute|minutes
Hour|hours
Teaspoon
Tablespoon
Pint
Quart
Ton
Millimeter
Milliliter
Degree|degrees
Acre
Fahrenheit
Celsius
Watt
Volt
Calorie
Horsepower
Knot
Light-year|light year
Decibel
Kelvin
Amp|ampere
Ohm
Joule
Hertz
Newton
Fathom
Furlong
League
Carat
Byte
Gigabyte
Megabyte
Nautical mile
Stone
Bushel
Hectare
Parsec
Mole
Lumen
Pascal
PSI|pounds per square inch
BTU
Dozen
Day|days
""", ['Name a unit of measurement'], SCI)
simple('lake', """
Lake Michigan|michigan
Lake Superior|superior
Lake Erie|erie
Lake Tahoe|tahoe
Lake Huron|huron
Lake Ontario|ontario
Great Salt Lake|salt lake
Loch Ness
Lake Victoria|victoria
Lake Champlain|champlain
Lake Okeechobee|okeechobee
Lake Powell|powell
Lake Mead|mead
Crater Lake
Lake Geneva|geneva
Lake Como|como
Lake Titicaca|titicaca
Lake Baikal|baikal
Caspian Sea|caspian
Dead Sea
Lake Placid|placid
Lake George
Lake Lanier|lanier
Smith Mountain Lake|smith mountain
Lake Anna|anna
Lake Havasu|havasu
Lake Pontchartrain|pontchartrain
Lake Tanganyika|tanganyika
Lake Winnipesaukee|winnipesaukee
Lake of the Ozarks|ozarks
Lake Norman|norman
Lake Travis|travis
Flathead Lake|flathead
Yellowstone Lake
Lake Louise|louise
Lake Gaston|gaston
Lake Winnipeg|winnipeg
Great Bear Lake
Great Slave Lake
Seneca Lake|seneca
Cayuga Lake|cayuga
Lake Chelan|chelan
Lake Malawi|malawi
Lake Nicaragua|nicaragua
Lake Garda|garda
Lake Lucerne|lucerne
Walden Pond|walden
Lake Texoma|texoma
Lake Okoboji|okoboji
Buggs Island Lake|kerr lake|buggs island
""", ['Name a famous lake'], GEO)
simple('stranger', """
Eleven|el|jane
Mike|mike wheeler
Dustin|dustin henderson
Steve|steve harrington
Hopper|jim hopper
Will|will byers
Lucas|lucas sinclair
Max|max mayfield
Nancy|nancy wheeler
Joyce|joyce byers
Jonathan|jonathan byers
Eddie|eddie munson
Robin|robin buckley
Billy|billy hargrove
Vecna|henry creel|one
Barb|barbara
Erica|erica sinclair
Murray|murray bauman
Demogorgon|the demogorgon
Dr. Brenner|brenner|papa
Bob|bob newby
Argyle
Suzie
Karen Wheeler|karen|mrs wheeler
The Mind Flayer|mind flayer
Kali|eight
Mr. Clarke
Dart|dartagnan
""", ['Name a character from Stranger Things'], TV_)
simple('thanksgiving', """
Turkey
Stuffing|dressing
Mashed potatoes
Gravy
Cranberry sauce|cranberries
Pumpkin pie
Green bean casserole|green beans
Sweet potatoes|yams|sweet potato casserole
Rolls|dinner rolls|bread
Mac and cheese|macaroni and cheese
Corn
Pecan pie
Ham
Apple pie
Cornbread
Collard greens|greens
Deviled eggs
Brussels sprouts
Carrots
Corn pudding
Sweet potato pie
Salad
Creamed corn
Creamed spinach
Squash casserole
Turducken
Cranberry relish
Butternut squash soup
Jello salad|ambrosia
Biscuits
""", ['Name a Thanksgiving food'], FOOD)
simple('rockband', """
The Beatles|beatles
The Rolling Stones|rolling stones|stones
Led Zeppelin
Queen
Pink Floyd
AC/DC|acdc|ac dc
Nirvana
U2
Metallica
Guns N' Roses|guns n roses|guns and roses
Eagles|the eagles
Fleetwood Mac
Aerosmith
The Who|who
Van Halen
Journey
Bon Jovi
Red Hot Chili Peppers|chili peppers
Foo Fighters
Pearl Jam
Green Day
Linkin Park
Coldplay
Radiohead
The Doors|doors
Kiss
Lynyrd Skynyrd
Def Leppard
Rush
Black Sabbath
Blink-182|blink 182
Weezer
The Killers|killers
Maroon 5
Imagine Dragons
Fall Out Boy
Paramore
My Chemical Romance
Panic! at the Disco|panic at the disco
Nickelback
Creed
Oasis
The Police|police
Boston
Chicago
Styx
Heart
ZZ Top
The Beach Boys|beach boys
Creedence Clearwater Revival|ccr|creedence
Grateful Dead
Dave Matthews Band|dave matthews
Kings of Leon
Arctic Monkeys
The Strokes|strokes
Twenty One Pilots|21 pilots
Mumford & Sons|mumford and sons
Tool
Soundgarden
Alice in Chains
Stone Temple Pilots
The Smashing Pumpkins|smashing pumpkins
R.E.M.|rem
The Cure|cure
Depeche Mode
Duran Duran
Toto
Foreigner
REO Speedwagon
Poison
Motley Crue
Slipknot
System of a Down
Rage Against the Machine
Incubus
Third Eye Blind
Matchbox Twenty|matchbox 20
Goo Goo Dolls
Hootie & the Blowfish|hootie and the blowfish
Counting Crows
No Doubt
The Offspring|offspring
Sum 41
Good Charlotte
Simple Plan
The All-American Rejects|all american rejects
Jimmy Eat World
3 Doors Down
Lifehouse
Evanescence
Korn
Limp Bizkit
""", ['Name a rock band'], MUS)
simple('shape', """
Circle
Square
Triangle
Rectangle
Star
Heart
Oval
Diamond|rhombus
Hexagon
Octagon
Pentagon
Cube
Sphere
Cone
Cylinder
Pyramid
Trapezoid
Parallelogram
Crescent
Semicircle
Cross
Arrow
Ellipse
Heptagon
Decagon
Nonagon
Prism
Kite
Dodecagon
Tetrahedron
Torus
Spiral
""", ['Name a shape'], SCI)
simple('catbreed', """
Siamese
Persian
Maine Coon
Tabby
Bengal
Sphynx|hairless
Ragdoll
Calico
British Shorthair
Scottish Fold
Russian Blue
American Shorthair
Abyssinian
Burmese
Himalayan
Norwegian Forest Cat|norwegian forest
Savannah
Manx
Birman
Devon Rex
Cornish Rex
Exotic Shorthair
Siberian
Turkish Angora
Bombay
Munchkin
Tonkinese
Balinese
Tuxedo
Tortoiseshell|tortie
Ragamuffin
Chartreux
""", ['Name a breed or type of cat'], MIX)
simple('toy90', """
Tamagotchi
Furby
Beanie Babies|beanie baby
Game Boy|gameboy
Super Soaker
Tickle Me Elmo
Pogs
Polly Pocket
Nerf|nerf gun
Skip-It|skip it
Bop It
Easy-Bake Oven|easy bake oven
Lite-Brite|lite brite
Etch A Sketch
Hot Wheels
Barbie
Lego|legos
Power Rangers
Pokemon cards
Yo-yo|yoyo
Slinky
Mr. Potato Head
Rubik's Cube|rubiks cube
Stretch Armstrong
Giga Pet|giga pets
Talkboy
Moon Shoes
Sock'em Boppers|sock em boppers
Koosh ball|koosh
Gak
Silly Putty
Play-Doh|play doh|playdough
K'Nex|knex
Micro Machines
Troll dolls|trolls
Cabbage Patch Kids|cabbage patch
American Girl|american girl doll
My Little Pony
Care Bears
Littlest Pet Shop
Razor scooter|scooter
Nintendo 64|n64
PlayStation
Sega Genesis|sega
HitClips|hit clips
Sky Dancers
Creepy Crawlers
Magna Doodle
Spirograph
View-Master|viewmaster
G.I. Joe|gi joe
Transformers
Tonka|tonka truck
Lisa Frank
Slap bracelet|slap bracelets
Rollerblades
Teddy Ruxpin
Bratz
Mighty Max
Doodle Bear
Teenage Mutant Ninja Turtles|ninja turtles|tmnt
Super Nintendo|snes
Street Sharks
Hungry Hungry Hippos
""", ['Name a toy or gadget that was big in the 1990s'], POP)
simple('proglang', """
Python
JavaScript|js
Java
C, C++ or C#|c|c plus plus|cpp|c sharp|csharp|c++|c#
Ruby
PHP
Swift
HTML
SQL
Go|golang
Rust
Kotlin
TypeScript
CSS
R
MATLAB
Perl
Scala
Objective-C|objective c
Visual Basic|vb|basic
Fortran
COBOL
Pascal
Lisp
Haskell
Dart
Lua
Assembly
Bash
PowerShell
Julia
Elixir
Erlang
Clojure
Scratch
Ada
Prolog
Zig
""", ['Name a programming language'], SCI)
simple('dc', """
Batman
Superman
Wonder Woman
The Flash|flash
Aquaman
Robin
Green Lantern
Harley Quinn
Catwoman
Supergirl
Batgirl
Cyborg
Shazam
Green Arrow|arrow
Nightwing
Black Adam
Martian Manhunter
Hawkman
Hawkgirl
Zatanna
Blue Beetle
Black Canary
Raven
Starfire
Beast Boy
Constantine|john constantine
Swamp Thing
Batwoman
Booster Gold
Plastic Man
The Atom|atom
Firestorm
Static|static shock
Superboy
Black Lightning
Huntress
Red Hood
Peacemaker
""", ['Name a DC Comics hero'], POP)
simple('seinfeld', """
Jerry|jerry seinfeld
George|george costanza
Elaine|elaine benes
Kramer|cosmo kramer
Newman
Frank Costanza|frank
Estelle Costanza|estelle
The Soup Nazi|soup nazi
Uncle Leo
Puddy|david puddy
J. Peterman|peterman
Jackie Chiles
Babu|babu bhatt
Kenny Bania|bania
Susan|susan ross
Morty Seinfeld|morty
Helen Seinfeld|helen
George Steinbrenner|steinbrenner
Mr. Pitt
Tim Whatley
Mickey
Lloyd Braun
Crazy Joe Davola|joe davola
Bubble Boy
Sue Ellen Mischke
Poppie
Jack Klompus
Mr. Lippman|lippman
""", ['Name a character from Seinfeld'], TV_)
simple('coffee', """
Latte
Cappuccino
Espresso
Americano
Mocha
Macchiato|caramel macchiato
Iced coffee
Cold brew
Frappuccino|frappe
Flat white
Black coffee|drip coffee|drip
Cortado
Cafe au lait
Affogato
Irish coffee
Red eye
Breve
Ristretto
Turkish coffee
Vietnamese coffee
Nitro cold brew|nitro
Pour over
French press
Pumpkin spice latte|psl
Decaf
Instant coffee|instant
Doppio
Lungo
Cuban coffee|cafe cubano|cortadito
Chai latte|dirty chai
""", ['Name a coffee drink'], FOOD)
simple('composer', """
Mozart
Beethoven
Bach
Tchaikovsky
Chopin
Vivaldi
Handel
Brahms
Schubert
Haydn
John Williams
Debussy
Wagner
Hans Zimmer|zimmer
Liszt
Stravinsky
Mahler
Verdi
Puccini
Rachmaninoff
Strauss
Mendelssohn
Dvorak
Schumann
Gershwin
Copland
Bernstein|leonard bernstein
Ravel
Rossini
Bizet
Pachelbel
Sousa
Holst
Grieg
Shostakovich
Prokofiev
Satie
Berlioz
Elgar
Sibelius
""", ['Name a famous composer'], MUS)
simple('utensil', """
Spoon
Fork
Knife
Spatula
Whisk
Ladle
Tongs
Peeler|vegetable peeler|potato peeler
Can opener
Cutting board
Measuring cup|measuring cups
Colander|strainer
Grater|cheese grater
Rolling pin
Pizza cutter
Corkscrew|wine opener
Bottle opener
Garlic press
Potato masher|masher
Wooden spoon
Chopsticks
Ice cream scoop
Turkey baster|baster
Meat thermometer|thermometer
Kitchen scissors|shears|kitchen shears
Zester
Mortar and pestle
Funnel
Sifter
Pastry brush|basting brush
Measuring spoons
Slotted spoon
Mandoline
Salad spinner
Meat tenderizer|mallet
Cleaver
Nutcracker
Melon baller
Apple corer
Skimmer
""", ['Name a kitchen utensil or hand tool (nothing you plug in)'], FOOD)
simple('mall', """
Macy's|macys
Gap
Victoria's Secret|victorias secret
Bath & Body Works|bath and body works
Foot Locker
Hot Topic
Apple Store|apple
American Eagle
Hollister
Abercrombie & Fitch|abercrombie
JCPenney|jc penney|penneys
Nordstrom
Sears
Old Navy
Spencer's|spencers
Claire's|claires
GameStop
Build-A-Bear|build a bear
Sephora
H&M|h and m
Forever 21
Express
Aeropostale
PacSun
Zumiez
Journeys
Finish Line
Lids
Kay Jewelers|kay
Zales
Pandora
Yankee Candle
Brookstone
Sunglass Hut
Dillard's|dillards
Banana Republic
Zara
Lego Store|lego
Disney Store
Buckle
Vans
Lush
Barnes & Noble|barnes and noble
Things Remembered
Wet Seal
Limited Too
Justice
KB Toys|kay bee toys
Sam Goody
FYE
RadioShack|radio shack
Suncoast
The Sharper Image|sharper image
Champs
Torrid
Tilly's|tillys
Auntie Anne's|auntie annes
Cinnabon
Sbarro
Orange Julius
""", ['Name a store or stand you would find in a shopping mall'], MIX)
simple('gameshow', """
Jeopardy!|jeopardy
Wheel of Fortune
The Price Is Right|price is right
Family Feud
Who Wants to Be a Millionaire|millionaire
Deal or No Deal
Let's Make a Deal|lets make a deal
Press Your Luck
Match Game
Password
Pyramid|the 100000 pyramid|25000 pyramid
Hollywood Squares
The Weakest Link|weakest link
Cash Cab
Are You Smarter Than a 5th Grader?|are you smarter than a fifth grader|5th grader
Supermarket Sweep
Name That Tune
The Newlywed Game|newlywed game
The Dating Game|dating game
1 vs. 100|1 vs 100|one vs one hundred
Minute to Win It
The Wall|wall
The Chase|chase
Card Sharks
Tic-Tac-Dough|tic tac dough
To Tell the Truth
Win Ben Stein's Money|win ben steins money
Double Dare
Legends of the Hidden Temple
Lingo
Beat Shazam
Hole in the Wall
Don't Forget the Lyrics|dont forget the lyrics
Whose Line Is It Anyway?|whose line is it anyway
Concentration
Singled Out
""", ['Name a TV game show'], TV_)
simple('horror', """
Freddy Krueger|freddy
Jason Voorhees|jason
Michael Myers
Chucky
Pennywise|it
Ghostface
Leatherface
Hannibal Lecter|hannibal
Jigsaw
Dracula
Frankenstein|frankensteins monster
Norman Bates
Pinhead
Candyman
Carrie
Annabelle
Samara|the ring girl
Jack Torrance|jack nicholson the shining
The Babadook|babadook
The Mummy|mummy
The Wolf Man|wolfman|wolf man
The Xenomorph|xenomorph|alien
Predator
Jaws|the shark
Art the Clown|art
M3GAN|megan
Krampus
The Nun|valak
Regan|the exorcist girl
Damien
Patrick Bateman
Annie Wilkes
Billy the Puppet
Beetlejuice
Slender Man|slenderman
The Invisible Man|invisible man
Creature from the Black Lagoon|creature
The Blob|blob
""", ['Name a famous horror movie villain or monster'], TV_)
simple('painter', """
Leonardo da Vinci|da vinci|leonardo
Pablo Picasso|picasso
Vincent van Gogh|van gogh
Michelangelo
Claude Monet|monet
Rembrandt
Salvador Dali|dali
Andy Warhol|warhol
Frida Kahlo|frida|kahlo
Bob Ross
Henri Matisse|matisse
Renoir
Jackson Pollock|pollock
Georgia O'Keeffe|okeeffe|georgia okeeffe
Raphael
Banksy
Cezanne
Degas
Edvard Munch|munch
Gustav Klimt|klimt
Vermeer
Basquiat
Norman Rockwell|rockwell
Manet
Gauguin
Botticelli
Caravaggio
Goya
Kandinsky
Edward Hopper|hopper
Roy Lichtenstein|lichtenstein
Rothko
Magritte
Chagall
Seurat
Titian
El Greco
Velazquez
Hieronymus Bosch|bosch
Turner
Whistler
Andrew Wyeth|wyeth
Keith Haring|haring
Hokusai
Diego Rivera|rivera
Miro
Mondrian
Donatello
Thomas Kinkade|kinkade
Grandma Moses
""", ['Name a famous painter'], MIX)
simple('parks', """
Leslie Knope|leslie
Ron Swanson|ron
April Ludgate|april
Andy Dwyer|andy
Tom Haverford|tom
Ann Perkins|ann
Ben Wyatt|ben
Chris Traeger|chris
Donna Meagle|donna
Jerry Gergich|jerry|garry|larry|terry
Jean-Ralphio|jean ralphio
Lil' Sebastian|lil sebastian|little sebastian
Tammy|tammy 2|tammy two
Mona-Lisa|mona lisa
Mark Brendanawicz|mark
Craig
Perd Hapley|perd
Joan Callamezzo|joan
Councilman Jamm|jamm
Bobby Newport
Burt Macklin
Duke Silver
Diane
Orin
Ethel Beavers
Dr. Saperstein|saperstein
Champion
""", ['Name a character from Parks and Recreation'], TV_)
simple('sandler', """
Happy Gilmore
Billy Madison
The Waterboy|waterboy
Big Daddy
The Wedding Singer|wedding singer
50 First Dates|fifty first dates
Grown Ups
Click
Mr. Deeds
Anger Management
The Longest Yard|longest yard
Uncut Gems
Hustle
Murder Mystery
Little Nicky
Punch-Drunk Love|punch drunk love
Just Go with It
Blended
Jack and Jill
That's My Boy|thats my boy
Pixels
Hotel Transylvania
You Don't Mess with the Zohan|zohan|dont mess with the zohan
Bedtime Stories
Funny People
I Now Pronounce You Chuck & Larry|chuck and larry
Spanglish
Eight Crazy Nights
Hubie Halloween
The Do-Over|do over
Grown Ups 2
Happy Gilmore 2
Leo
Spaceman
Airheads
The Ridiculous 6|ridiculous six
Sandy Wexler
Reign Over Me
You Are So Not Invited to My Bat Mitzvah|bat mitzvah
The Week Of
""", ['Name a movie starring Adam Sandler'], TV_)
simple('chinese', """
Fried rice
Lo mein
General Tso's chicken|general tso|general tsos
Orange chicken
Egg roll|egg rolls
Sweet and sour chicken|sweet and sour pork|sweet and sour
Dumplings|potstickers|pot stickers
Wonton soup|wontons
Kung pao chicken|kung pao
Beef and broccoli|broccoli beef
Crab rangoon
Sesame chicken
Chow mein
Egg drop soup
Hot and sour soup
Mongolian beef
Spring roll|spring rolls
Peking duck
Fortune cookie
Mapo tofu
Moo shu pork|moo shu
Egg foo young
Cashew chicken
Pepper steak
Lemon chicken
Dim sum
Chow fun
Szechuan chicken|szechuan beef
Bourbon chicken
Honey walnut shrimp
Moo goo gai pan
Lettuce wraps
Scallion pancake
Bao|pork bun|bao bun
Char siu|bbq pork
""", ['Name a dish from a Chinese takeout menu'], FOOD)
simple('clothingitem', """
Shirt|t-shirt|tee
Pants
Socks
Shoes|sneakers
Hat|cap
Jacket
Dress
Shorts
Jeans
Sweater
Underwear|boxers|briefs
Coat
Skirt
Scarf
Gloves
Belt
Tie|necktie
Hoodie|sweatshirt
Boots
Sandals|flip-flops|flip flops
Suit
Blazer
Vest
Bra
Leggings
Pajamas|pjs
Robe|bathrobe
Swimsuit|bathing suit|trunks|bikini
Tank top
Cardigan
Overalls
Romper
Jumpsuit
Mittens
Beanie
Tuxedo
Blouse
Polo
Sweatpants|joggers
Heels|high heels
Slippers
Raincoat
Poncho
Bow tie
Suspenders
Kilt
""", ['Name an item of clothing'], MIX)
simple('appleprod', """
iPhone
iPad
MacBook|macbook pro|macbook air
Apple Watch
AirPods|airpods pro
iPod
iMac
Apple TV
Mac mini
HomePod
AirTag|airtags
Vision Pro|apple vision pro
Apple Pencil
Mac Pro
Magic Mouse
Magic Keyboard
iPod Touch
iPod Nano
iPod Shuffle
Mac Studio
AirPods Max
Apple II|apple 2
Macintosh|mac
Newton
iBook
PowerBook
Lisa
Studio Display
EarPods
MagSafe charger|magsafe
""", ['Name a product made by Apple'], MIX)
simple('looney', """
Bugs Bunny|bugs
Daffy Duck|daffy
Porky Pig|porky
Tweety|tweety bird
Sylvester
Elmer Fudd|elmer
Wile E. Coyote|wile e coyote|coyote
Road Runner|roadrunner
Taz|tasmanian devil
Yosemite Sam
Foghorn Leghorn
Marvin the Martian|marvin
Speedy Gonzales|speedy
Pepe Le Pew|pepe
Lola Bunny|lola
Granny
Michigan J. Frog|michigan j frog
Gossamer
Henery Hawk
Penelope Pussycat|penelope
Sam Sheepdog|sam the sheepdog
Witch Hazel
""", ['Name a Looney Tunes character'], TV_)
simple('nut', "Peanut|peanuts\nAlmond|almonds\nCashew|cashews\nWalnut|walnuts\nPecan|pecans\nPistachio|pistachios\nHazelnut|hazelnuts|filbert\nMacadamia|macadamia nut\nBrazil nut\nChestnut\nPine nut|pine nuts\nAcorn\nCoconut\nHickory nut\nBeechnut\nKola nut\nTiger nut", ['Name a kind of nut'], FOOD)
simple('bondbat', """
Daniel Craig|craig
Christian Bale|bale
Sean Connery|connery
Ben Affleck|affleck
Michael Keaton|keaton
Robert Pattinson|pattinson
Pierce Brosnan|brosnan
George Clooney|clooney
Roger Moore
Val Kilmer|kilmer
Adam West
Timothy Dalton|dalton
George Lazenby|lazenby
""", ['Name an actor who has played James Bond or Batman in a movie'], TV_)

# ── Sixteen new kinds of Closest question, each used once ──
GC = numlist('gamecount', """
Deck of cards|playing cards|cards|poker;52
Chess|chess pieces;32
Monopoly|monopoly board;40
Scrabble|scrabble tiles;100
Uno|uno cards;108
Dominoes|domino;28
Checkers;24
Jenga;54
Connect Four|connect 4;42
Risk;42
Bingo|bingo balls;75
Mahjong;144
Tarot|tarot cards;78
Backgammon;30
Clue|clue cards;21
Catan|settlers of catan;19
Roulette|roulette wheel;38
Bowling|bowling pins;10
Pool|billiards;16
Golf|golf course;18
Tic-tac-toe|tic tac toe;9
Sudoku;81
Yahtzee;5
Darts|dartboard;20
Twister;24
Battleship;5
Rubik's Cube|rubiks cube;54
""", POP)
closest('Name a game with a number of pieces, cards, tiles or spaces closest to 50', POP, 'k-gamecount', 'gamecount', 50, '50', GC, lambda v: f'{int(v)}', 'ratio', 6)
BS = numlist('bandsize', """
The Beatles|beatles;4
BTS;7
One Direction|1d;5
NSYNC|n sync;5
Backstreet Boys;5
Spice Girls;5
Destiny's Child|destinys child;3
Queen;4
Nirvana;3
U2;4
Led Zeppelin;4
Jonas Brothers;3
TLC;3
The Jackson 5|jackson 5|jackson five;5
ABBA;4
Bee Gees;3
Simon & Garfunkel|simon and garfunkel;2
Daft Punk;2
OutKast;2
Twenty One Pilots|21 pilots;2
The White Stripes|white stripes;2
Hall & Oates|hall and oates;2
Blackpink;4
Hanson;3
Wu-Tang Clan|wu tang clan|wu tang;9
Slipknot;9
Kiss;4
Coldplay;4
Metallica;4
Green Day;3
Blink-182|blink 182;3
Migos;3
Beastie Boys;3
Salt-N-Pepa|salt n pepa;3
Run-DMC|run dmc;3
Pentatonix;5
Boyz II Men|boyz 2 men;4
New Kids on the Block|nkotb;5
Fifth Harmony;5
The Supremes|supremes;3
ZZ Top;3
Rush;3
The Police|police;3
The Doors|doors;4
Ramones|the ramones;4
Red Hot Chili Peppers|chili peppers;4
The Chicks|dixie chicks;3
Rascal Flatts;3
Florida Georgia Line;2
Brooks & Dunn|brooks and dunn;2
The Black Keys|black keys;2
S Club 7;7
Earth, Wind & Fire|earth wind and fire;9
Lynyrd Skynyrd;7
""", MUS)
closest('Name a famous band or group with closest to 7 members (classic lineup)', MUS, 'k-bandsize', 'bandsize', 7, '7 members', BS, lambda v: f'{int(v)} members', 'abs', 6)
SL = numlist('seasonlen', """
NFL|football;17
NBA|basketball;82
MLB|baseball;162
NHL|hockey;84
MLS|major league soccer;34
WNBA;44
Premier League|epl|english premier league;38
College football|ncaa football;12
NASCAR|nascar cup series;36
Formula 1|f1|formula one;24
CFL;18
La Liga;38
Bundesliga;34
Serie A;38
NWSL;26
IndyCar;17
UFL;10
""", SP)
closest('Name a pro league or series whose regular season has closest to 45 games or races per team', SP, 'k-seasonlen', 'seasonlen', 45, '45', SL, lambda v: f'{int(v)} a season', 'ratio', 5)
import geonamescache as _g
_cities = [v for v in _g.GeonamesCache().get_cities().values() if v['countrycode'] == 'US']
def _geo(name):
    nm = {'New York': 'New York City', 'Washington, D.C.': 'Washington'}.get(name, name)
    c = max((v for v in _cities if v['name'] == nm), key=lambda v: v['population'])
    return c['latitude'], c['longitude']
RV = DS['rvacity']; _ll = {i: _geo(e['d']) for i, e in enumerate(RV)}
closest('Name a major US city that sits closest to 40 degrees north latitude', GEO, 'k-citylat', 'rvacity', 40, '40° N', {i: [v[0]] for i, v in _ll.items()},
        lambda v: f'{v:.1f}° N', 'abs', 12)
closest('Name a major US city that sits closest to 100 degrees west longitude', GEO, 'k-citylon', 'rvacity', 100, '100° W', {i: [-v[1]] for i, v in _ll.items()},
        lambda v: f'{v:.1f}° W', 'abs', 25)
AC = numlist('areacode', """
New York|nyc|new york city|manhattan;212
Los Angeles|la;213
Chicago;312
Miami;305
Atlanta;404
Washington, D.C.|washington|dc|washington dc;202
San Francisco|sf;415
Boston;617
Houston;713
Dallas;214
Las Vegas|vegas;702
Philadelphia|philly;215
Seattle;206
Denver;303
Phoenix;602
New Orleans;504
Nashville;615
Richmond;804
Detroit;313
Cleveland;216
Pittsburgh;412
Baltimore;410
Charlotte;704
Austin;512
San Antonio;210
San Diego;619
Portland;503
Memphis;901
Honolulu|hawaii;808
Anchorage|alaska;907
St. Louis|saint louis;314
Kansas City;816
Minneapolis;612
Milwaukee;414
Indianapolis|indy;317
Columbus;614
Cincinnati;513
Louisville;502
Oklahoma City|okc;405
Albuquerque;505
Jacksonville;904
Orlando;407
Tampa;813
Raleigh;919
Virginia Beach|norfolk;757
Salt Lake City;801
Sacramento;916
Tucson;520
Buffalo;716
Omaha;402
Tulsa;918
El Paso;915
Fort Worth;817
San Jose;408
Oakland;510
""", GEO)
closest("Name a big US city whose original area code is closest to 500", GEO, 'k-areacode', 'areacode', 500, '500', AC, lambda v: f'({int(v)})', 'abs', 300)
closest('Name the planet with closest to 20 known moons', SCI, 'k-planet-moons', 'planet', 20, '20 moons',
        {PL[k]: [v] for k, v in {'Mercury': 0, 'Venus': 0, 'Earth': 1, 'Mars': 2, 'Jupiter': 95, 'Saturn': 274, 'Uranus': 28, 'Neptune': 16}.items()},
        lambda v: f'{int(v)} moon' + ('' if v == 1 else 's'), 'abs', 30)
SD = numlist('sides', """
Triangle;3
Square;4
Rectangle;4
Pentagon;5
Hexagon;6
Octagon;8
Heptagon|septagon;7
Nonagon;9
Decagon;10
Rhombus|diamond;4
Trapezoid;4
Parallelogram;4
Kite;4
Dodecagon;12
Hendecagon|undecagon;11
Star|five-pointed star;10
Circle;0
Oval|ellipse;0
Semicircle;2
Crescent;2
""", SCI)
closest('Name a flat shape with closest to 7 sides', SCI, 'k-sides', 'sides', 7, '7 sides', SD, lambda v: f'{int(v)} sides', 'abs', 8)
GL = numlist('gamelen', """
Football|nfl|college football;60
Basketball|nba;48
Soccer;90
Hockey|ice hockey|nhl;60
College basketball|ncaa basketball|wnba;40
Rugby;80
Lacrosse;60
Water polo;32
Handball|team handball;60
Field hockey;60
Australian rules football|aussie rules;80
Netball;60
Boxing|boxing title fight;36
MMA|ufc|ufc title fight;25
Futsal;40
High school football;48
High school basketball;32
""", SP)
closest('Name a sport whose regulation game clock is closest to 45 minutes', SP, 'k-gamelen', 'gamelen', 45, '45 minutes', GL, lambda v: f'{int(v)} min', 'abs', 50)
UL = numlist('unitlen', """
Mile|miles;5280
Foot|feet;1
Yard|yards;3
Inch|inches;0.08333
Meter|meters|metre;3.281
Kilometer|kilometers|km;3281
Centimeter|centimeters|cm;0.03281
Millimeter|mm;0.003281
Nautical mile;6076
Furlong;660
Fathom;6
League;15840
Chain;66
Rod;16.5
Cubit;1.5
Hand;0.3333
Light-year|light year;31000000000000000
""", SCI)
def fmt_ft(v): return f'{v:,.0f} ft' if v >= 10 else f'{v:g} ft'
closest('Name a unit of length closest to 1,000 feet', SCI, 'k-unitlen', 'unitlen', 1000, '1,000 feet', UL, fmt_ft, 'ratio', 50)
STR = numlist('strings', """
Guitar|acoustic guitar|electric guitar;6
Violin|fiddle;4
Bass|bass guitar;4
Cello;4
Ukulele|uke;4
Banjo;5
Harp;47
Mandolin;8
Viola;4
Double bass|upright bass;4
Twelve-string guitar|12 string guitar|12-string;12
Piano;230
Balalaika;3
Erhu;2
Koto;13
Pedal steel guitar|pedal steel|steel guitar;10
""", MUS)
closest('Name a string instrument with closest to 5 strings', MUS, 'k-strings', 'strings', 5, '5 strings', STR, lambda v: ('about ' if v > 100 else '') + f'{int(v)} strings', 'abs', 10)
MX = numlist('maxscore', """
Bowling;300
SAT;1600
ACT;36
Credit score|fico;850
Blackjack|21;21
Gymnastics|perfect 10;10
Darts;180
NFL passer rating|passer rating|quarterback rating|qb rating;158.3
LSAT;180
MCAT;528
GRE;340
AP exam|ap test|ap;5
GPA;4
Snooker;147
Cribbage|cribbage hand;29
Diving;10
TOEFL;120
QBR;100
Skee-Ball|skeeball;100
Yahtzee;50
""", MIX)
closest('Name a test or game where the highest possible score is closest to 200', MIX, 'k-maxscore', 'maxscore', 200, '200', MX, lambda v: f'max {v:g}', 'ratio', 6)
AN = numlist('anniv', """
Gold|golden;50
Silver;25
Diamond;60
Paper;1
Ruby;40
Pearl;30
China;20
Crystal;15
Wood|wooden;5
Tin|aluminum;10
Cotton;2
Leather;3
Sapphire;45
Emerald;55
Coral|jade;35
Bronze;8
Copper|wool;7
Iron;6
Pottery;9
Steel;11
Silk|linen;12
Lace;13
Ivory;14
""", MIX)
closest('Name the traditional wedding anniversary gift for the year closest to the 28th', MIX, 'k-anniv', 'anniv', 28, '28th', AN, lambda v: f'year {int(v)}', 'abs', 30)
ZI = _idx('zodiac')
ZD = {'Aries': (3, 21), 'Taurus': (4, 20), 'Gemini': (5, 21), 'Cancer': (6, 21), 'Leo': (7, 23), 'Virgo': (8, 23), 'Libra': (9, 23), 'Scorpio': (10, 23),
      'Sagittarius': (11, 22), 'Capricorn': (12, 22), 'Aquarius': (1, 20), 'Pisces': (2, 19)}
closest('Name the zodiac sign whose season starts closest to the Fourth of July', MIX, 'k-zodiacdate', 'zodiac', doy(7, 4), 'July 4',
        {ZI[k]: [doy(*v)] for k, v in ZD.items()}, lambda v: 'starts ' + fmt_doy(v), 'abs', 100)
_alpha = sorted(s_['name'] for s_ in states)
closest('Name the US state that comes closest to 25th in alphabetical order', ST, 'k-alpha-state', 'state', 25, '25th',
        {i: [_alpha.index(s_['name']) + 1] for i, s_ in enumerate(states)}, lambda v: f'No. {int(v)}', 'abs', 15)

# Hand-built rounds: every topic and every kind of question appears once.
NEW_ROUNDS = {'r': [
    ['Name one of the original 151 Pokemon', 'Name a grocery store chain', 'Name a position on a football team', 'Name a mythical creature',
     'Name a kind of cookie', 'Name a rapper', 'Name a piece of furniture', 'Name a river'],
    ['Name a character from Game of Thrones', 'Name a Mexican food', 'Name a sport in the Winter Olympics', 'Name a font',
     "Name an animal you'd see at a zoo", 'Name a movie starring Tom Hanks (voice roles count)', 'Name a school supply', 'Name an island'],
    ['Name a character from the Super Mario games', 'Name a brand of chips or crunchy snacks', 'Name a country music artist', 'Name a type of weather',
     'Name a car model (the model, not the brand)', 'Name a reality TV show', 'Name a unit of measurement', 'Name a famous lake'],
    ['Name a character from Stranger Things', 'Name a Thanksgiving food', 'Name a rock band', 'Name a shape',
     'Name a breed or type of cat', 'Name a toy or gadget that was big in the 1990s', 'Name a programming language', 'Name a DC Comics hero'],
    ['Name a character from Seinfeld', 'Name a coffee drink', 'Name a famous composer', 'Name a kitchen utensil or hand tool (nothing you plug in)',
     'Name a store or stand you would find in a shopping mall', 'Name a TV game show', 'Name a famous horror movie villain or monster', 'Name a famous painter'],
    ['Name a character from Parks and Recreation', 'Name a movie starring Adam Sandler', 'Name a dish from a Chinese takeout menu', 'Name an item of clothing',
     'Name a product made by Apple', 'Name a Looney Tunes character', 'Name a kind of nut', 'Name an actor who has played James Bond or Batman in a movie'],
], 'c': [
    ['Name a game with a number of pieces, cards, tiles or spaces closest to 50', 'Name a famous band or group with closest to 7 members (classic lineup)',
     'Name a pro league or series whose regular season has closest to 45 games or races per team', 'Name a major US city that sits closest to 40 degrees north latitude',
     'Name the original Pokemon whose Pokedex number is closest to 100', "Name a big US city whose original area code is closest to 500",
     'Name the planet with closest to 20 known moons', 'Name a flat shape with closest to 7 sides'],
    ['Name a sport whose regulation game clock is closest to 45 minutes', 'Name a unit of length closest to 1,000 feet', 'Name a string instrument with closest to 5 strings',
     'Name a test or game where the highest possible score is closest to 200', 'Name the traditional wedding anniversary gift for the year closest to the 28th',
     'Name the zodiac sign whose season starts closest to the Fourth of July', 'Name the US state that comes closest to 25th in alphabetical order',
     'Name a major US city that sits closest to 100 degrees west longitude'],
]}
