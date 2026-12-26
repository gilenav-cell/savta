# Batch 6: more one-of-a-kind topics (6 Rare, 12 Closest). Each is used once in the whole game.
simple('cocktail', """
Margarita
Martini|dirty martini|vodka martini
Mojito
Old Fashioned
Cosmopolitan|cosmo
Pina Colada
Bloody Mary
Mimosa
Moscow Mule|mule
Long Island Iced Tea|long island
Manhattan
Daiquiri|strawberry daiquiri
Espresso Martini
Gin and Tonic|g and t|gin tonic
Whiskey Sour
Aperol Spritz|spritz
Rum and Coke|cuba libre
Screwdriver
Tequila Sunrise
Sex on the Beach
Negroni
White Russian
Mai Tai
Paloma
Mint Julep
Sangria
Bellini
Tom Collins
Hurricane
Dark and Stormy|dark n stormy
Lemon Drop
Irish Car Bomb|car bomb
Jagerbomb|jager bomb
Vodka Soda|vodka tonic
Vodka Cranberry|cape codder|vodka cran
French 75
Gimlet
Amaretto Sour
Sazerac
Sidecar
Hot Toddy
Eggnog
Mudslide
Kamikaze
Blue Hawaiian|blue hawaii
Painkiller
Caipirinha
Pisco Sour
Michelada
Ranch Water
Black Russian
Sea Breeze
Bay Breeze
Fuzzy Navel
Appletini|apple martini
Boulevardier
Paper Plane
Singapore Sling
Zombie
Bahama Mama
Rum Punch|planters punch
Transfusion
John Daly
Greyhound
Salty Dog
Vesper
Grasshopper
Rusty Nail
Tequila Soda
Hugo Spritz
Last Word
Penicillin
""", ['Name a cocktail'], FOOD)
simple('currency', """
Dollar|us dollar|usd|american dollar|canadian dollar|australian dollar
Euro
Pound|british pound|pound sterling|sterling|quid
Yen
Peso|mexican peso
Rupee
Yuan|renminbi|rmb
Franc|swiss franc
Bitcoin
Ruble|rouble
Won
Real|reais
Shekel|sheqel
Lira
Rand
Dinar
Krona|krone|kroner|crown
Baht
Dirham
Riyal|rial
Dong
Rupiah
Ringgit
Zloty
Forint
Shilling
Koruna
Naira
Taka
Quetzal
Sol
Bolivar
Colon
Hryvnia
Leu
Lev
Cedi
Birr
Kwacha
Lempira
Guarani
Boliviano
Tenge
Lari
Dram
Kip
Kyat
Riel
Manat
Som
Tugrik
Gourde
Balboa
Cordoba
Afghani
Dalasi
Leone
Ariary
Metical
Kwanza
Pula
Kina
Vatu
Tala
Ethereum|ether
Dogecoin|doge
""", ['Name a currency (the money used in some country)'], GEO)
simple('agency', """
FBI|federal bureau of investigation
CIA|central intelligence agency
IRS|internal revenue service
NASA
TSA
FDA|food and drug administration
CDC|centers for disease control
NSA|national security agency
EPA|environmental protection agency
DEA
Post Office|usps|postal service|us postal service
Secret Service
Department of Defense|dod|pentagon|defense department
ATF
FEMA
Homeland Security|dhs|department of homeland security
Social Security Administration|ssa|social security
State Department|department of state
Treasury|treasury department|department of the treasury
Department of Justice|doj|justice department
ICE
SEC|securities and exchange commission
FCC
FAA
National Park Service|nps|park service
Department of Education|education department
VA|veterans affairs|department of veterans affairs
Border Patrol|cbp|customs and border protection|customs
OSHA
USDA|department of agriculture|agriculture
FTC
NIH|national institutes of health
Federal Reserve|the fed|fed
Coast Guard
US Marshals|marshals
HUD|housing and urban development
Department of Energy|doe|energy department
Department of Transportation|dot|transportation
NOAA
National Weather Service|nws|weather service
Census Bureau|census
Peace Corps
Department of Labor|labor department
Department of the Interior|interior
Department of Commerce|commerce department
Health and Human Services|hhs
NTSB
FDIC
Medicare|cms
Small Business Administration|sba
Amtrak
Smithsonian
Library of Congress
Army
Navy
Air Force
Marines|marine corps
Space Force
National Guard
USGS|geological survey
Fish and Wildlife Service|fish and wildlife
Forest Service
Bureau of Land Management|blm
National Archives
Patent Office|uspto|patent and trademark office
US Mint|mint
DARPA
CFPB|consumer financial protection bureau
EEOC
NLRB
GAO
Selective Service
""", ['Name a US federal agency, department or military branch'], HIST if 'HIST' in globals() else MIX)
simple('magazine', """
Time
People
Sports Illustrated|si
National Geographic|nat geo
Vogue
Cosmopolitan|cosmo
Rolling Stone
Playboy
The New Yorker|new yorker
Forbes
Reader's Digest|readers digest
GQ
Us Weekly
Vanity Fair
Good Housekeeping
Newsweek
Entertainment Weekly|ew
Better Homes & Gardens|better homes and gardens
Men's Health|mens health
Seventeen
Highlights
Southern Living
Esquire
Fortune
TV Guide
Consumer Reports
Wired
The Economist|economist
Elle
Glamour
Life
Mad|mad magazine
National Enquirer|enquirer
Popular Science
Popular Mechanics
Car and Driver
Motor Trend
Golf Digest
ESPN The Magazine|espn magazine|espn
The Atlantic|atlantic
Harper's Bazaar|harpers bazaar
InStyle
O, The Oprah Magazine|o|oprah|oprah magazine
Martha Stewart Living|martha stewart
Bon Appetit
Food & Wine|food and wine
Real Simple
Parents
Maxim
Field & Stream|field and stream
Runner's World|runners world
Women's Health|womens health
Teen Vogue
Scientific American
Smithsonian
Architectural Digest
Tiger Beat
J-14|j14
Ranger Rick
Boys' Life|boys life
Zoobooks
Travel + Leisure|travel and leisure
Marie Claire
Allure
Shape
Woman's Day|womans day
Ebony
Essence
Variety
Billboard
Nickelodeon Magazine|nick magazine
Garden & Gun|garden and gun
Bloomberg Businessweek|businessweek
Outside
Game Informer
Nintendo Power
Sports Illustrated Kids|si kids|sports illustrated for kids
Town & Country|town and country
Family Circle
Redbook
Ladies' Home Journal|ladies home journal
The Hollywood Reporter|hollywood reporter
""", ['Name a magazine'], POP)
simple('tvchannel', """
ESPN
HBO
CNN
Fox
NBC
ABC
CBS
MTV
Nickelodeon|nick
Disney Channel|disney
Cartoon Network
Fox News
TNT
TBS
HGTV
Food Network
Discovery|discovery channel
History|history channel
Comedy Central
Bravo
USA|usa network
PBS
MSNBC
Hallmark|hallmark channel
TLC
Animal Planet
National Geographic|nat geo
Lifetime
A&E|a and e
FX
AMC
The CW|cw
BET
VH1
E!|e
Syfy|sci fi
Showtime
Starz
Cinemax
The Weather Channel|weather channel
C-SPAN|cspan
CNBC
QVC
Freeform|abc family
Travel Channel
TruTV
Paramount Network|spike|spike tv|paramount
ESPN2
FS1|fox sports 1|fox sports
NFL Network
MLB Network
NBA TV
Golf Channel
ACC Network
SEC Network
Big Ten Network|btn
Univision
Telemundo
Boomerang
Nick Jr.|nick jr|nick junior
Disney Junior
Disney XD
TV Land
Oxygen
OWN|oprah winfrey network
TCM|turner classic movies
Investigation Discovery|id
HSN|home shopping network
CMT
Game Show Network|gsn
Magnolia Network|magnolia
IFC
Newsmax
ION
MeTV
Adult Swim
Nick at Nite
Tennis Channel
Bloomberg
""", ['Name a TV channel or network'], TV_)
simple('wrestler', """
Hulk Hogan|hogan
The Rock|rock|dwayne johnson
John Cena|cena
Stone Cold Steve Austin|stone cold|steve austin
The Undertaker|undertaker
Ric Flair|flair
Macho Man Randy Savage|macho man|randy savage
Andre the Giant|andre
Triple H|hhh
Roman Reigns
Shawn Michaels|hbk
Rey Mysterio
Randy Orton|orton
Batista|dave bautista
Brock Lesnar|lesnar
Bret Hart|bret the hitman hart|hitman
Mick Foley|mankind|cactus jack
Kane
Big Show|the big show
Goldberg|bill goldberg
Sting
Edge
Chris Jericho|jericho
CM Punk|punk
Kurt Angle|angle
Ultimate Warrior|the ultimate warrior
Cody Rhodes
Jeff Hardy
Seth Rollins
Becky Lynch
Charlotte Flair
Ronda Rousey
Eddie Guerrero
Booker T
Rowdy Roddy Piper|roddy piper
Jake the Snake Roberts|jake the snake|jake roberts
AJ Styles
The Miz|miz
Daniel Bryan|bryan danielson
Kevin Nash|diesel
Scott Hall|razor ramon
Dusty Rhodes
Sgt. Slaughter|sgt slaughter|sergeant slaughter
The Iron Sheik|iron sheik
Yokozuna
Ricky Steamboat|ricky the dragon steamboat
Trish Stratus
Lita
Chyna
Matt Hardy
Rikishi
Mark Henry
Sheamus
Bobby Lashley
Drew McIntyre
Bray Wyatt|the fiend
Jon Moxley|dean ambrose
Bianca Belair
Rhea Ripley
Sasha Banks|mercedes mone
Bayley
Kofi Kingston
Big E
Jesse Ventura|jesse the body ventura
Hacksaw Jim Duggan|jim duggan
Mr. Perfect|mr perfect|curt hennig
Ted DiBiase|million dollar man
Lex Luger
Vader|big van vader
Owen Hart
British Bulldog|davey boy smith
Honky Tonk Man
Junkyard Dog
Rob Van Dam|rvd
Goldust
Diamond Dallas Page|ddp
Jimmy Superfly Snuka|superfly snuka|jimmy snuka
George The Animal Steele|george steele
Dolph Ziggler
The Usos|jey uso|jimmy uso|usos
Sami Zayn
Kevin Owens
LA Knight
Gunther
Logan Paul
Bad News Barrett|wade barrett
Shelton Benjamin
Vince McMahon|mr mcmahon
X-Pac|xpac
Road Dogg|road dog
Billy Gunn
Scotty 2 Hotty|scotty too hotty
The Great Khali|great khali
Umaga
JBL|john bradshaw layfield
Christian
Alberto Del Rio
Jinder Mahal
Braun Strowman
Finn Balor
Shinsuke Nakamura|nakamura
Asuka
Alexa Bliss
Nikki Bella|brie bella|bella twins
Stacy Keibler
Torrie Wilson
Kenny Omega
MJF
""", ['Name a pro wrestler (WWE, WCW or AEW)'], SP)

# ── Closest ──
LA = numlist('legalage', """
Run for President|president|be president|become president|presidency;35
Be Vice President|vice president|vp;35
Serve in the US Senate|senator|senate|be a senator|us senator;30
Serve in the US House|representative|congress|house of representatives|congressman|house|be in congress;25
Rent a car without a young-driver fee|rent a car|car rental|renting a car|rental car;25
Drink alcohol|drinking|alcohol|drink|buy alcohol|buy beer|beer|go to a bar|bar|drinking age;21
Buy cigarettes|tobacco|smoke|smoking|cigarettes|vape|vaping|buy tobacco;21
Gamble in a casino|gamble|gambling|casino;21
Vote|voting|voting age;18
Join the military|military|enlist|army|join the army|draft;18
Buy a lottery ticket|lottery|lotto|scratch off|scratch offs|lottery ticket;18
Get a tattoo|tattoo;18
Serve on a jury|jury duty|jury;18
Get married without a parent's OK|get married|marriage|marry|married;18
Skydive|skydiving;18
Get a driver's license|drive|driving|drivers license|license|driving age;16
Get a learner's permit|learners permit|permit;15
See an R-rated movie alone|r rated movie|rated r movie|r movie|rated r;17
Donate blood|give blood|blood;17
Get a pilot's license|pilot license|pilots license|pilot|fly a plane;17
Get a job|work|job|working;14
Open a social media account|social media|facebook|instagram|tiktok;13
Join AARP|aarp;50
Take money from a 401(k) with no penalty|401k|retirement account|ira|retirement withdrawal;59.5
Collect Social Security|social security|retire|retirement;62
Get Medicare|medicare;65
""", MIX)
closest('Name something with a well-known minimum age in the US (like voting or driving), closest to age 28', MIX, 'k-legalage', 'legalage', 28, 'age 28', LA,
        lambda v: f'age {v:g}', 'abs', 30)
SN = numlist('songnum', """
50 Ways to Leave Your Lover|fifty ways to leave your lover|50 ways;50
50 Ways to Say Goodbye|fifty ways to say goodbye;50
45;45
Old '55|old 55|ol 55;55
The 59th Street Bridge Song (Feelin' Groovy)|59th street bridge song|feelin groovy|feeling groovy;59
Sixty Minute Man|60 minute man;60
Highway 61 Revisited|highway 61;61
When I'm Sixty-Four|when im 64|when im sixty four;64
'65 Love Affair|65 love affair;65
Route 66|get your kicks on route 66;66
Summer of '69|summer of 69;69
40 Oz. to Freedom|40 oz to freedom|40 ounces to freedom;40
'39|39;39
34+35|34 35|34 plus 35;34,35
30 for 30 Freestyle|30 for 30;30
Twenty-Five Miles|25 miles;25
25 or 6 to 4|twenty five or six to four;25,6,4
24K Magic|24 karat magic|24k;24
Strawberry Letter 23;23
22|twenty two;22
21 Guns|twenty one guns;21
21 Questions|twenty one questions;21
Hey Nineteen|hey 19;19
19 You + Me|nineteen you and me|19 you and me;19
I'm Eighteen|im eighteen|eighteen|im 18;18
18 and Life|eighteen and life;18
Edge of Seventeen|edge of 17;17
Sixteen Candles|16 candles;16
Sixteen Tons|16 tons;16
Sixteen Going on Seventeen|16 going on 17;16,17
Fifteen|15;15
The Twelve Days of Christmas|12 days of christmas|twelve days of christmas;12
Love Potion No. 9|love potion number 9|love potion number nine;9
9 to 5|nine to five;9,5
Cloud Nine|cloud 9;9
Eight Days a Week|8 days a week;8
8 Second Ride|eight second ride;8
Seven Nation Army|7 nation army;7
7 Rings|seven rings;7
7 Years|seven years;7
7 Summers|seven summers;7
Seven Bridges Road;7
6 Foot 7 Foot|six foot seven foot;6,7
Mambo No. 5|mambo number 5|mambo number five;5
It's Five O'Clock Somewhere|five o clock somewhere|5 o clock somewhere|its 5 o clock somewhere;5
Take Five|take 5;5
FourFiveSeconds|four five seconds|4 5 seconds;4,5
4 Minutes|four minutes;4
Positively 4th Street|positively fourth street;4
Three Little Birds|3 little birds;3
Three Times a Lady|3 times a lady;3
Knock Three Times|knock 3 times;3
3 AM|3am;3
Two Princes|2 princes;2
Two Tickets to Paradise|2 tickets to paradise;2
Just the Two of Us|just the 2 of us;2
It Takes Two|it takes 2;2
Two Out of Three Ain't Bad|two out of three aint bad|2 out of 3 aint bad;2,3
One|one u2;1
One Week|1 week;1
One Dance|1 dance;1
One Thing|1 thing;1
One More Time|1 more time;1
One Way or Another;1
Another One Bites the Dust;1
One Love;1
1, 2 Step|one two step|1 2 step;1,2
99 Problems|ninety nine problems;99
99 Luftballons|99 red balloons|ninety nine red balloons;99
99 Bottles of Beer|ninety nine bottles of beer;99
96 Tears|ninety six tears;96
Rocket 88;88
100 Years|one hundred years|a hundred years;100
0 to 100|zero to one hundred|zero to 100;0,100
I'm Gonna Be (500 Miles)|500 miles|im gonna be|i would walk 500 miles;500
A Thousand Miles|thousand miles|1000 miles;1000
A Thousand Years|thousand years|1000 years;1000
1979;1979
1985;1985
1999|party like its 1999;1999
December, 1963 (Oh, What a Night)|december 1963|oh what a night;1963
Disco 2000;2000
Year 3000;3000
In the Year 2525|2525;2525
10,000 Hours|ten thousand hours|10000 hours;10000
A Million Dreams|million dreams;1000000
Million Reasons|a million reasons;1000000
If I Had $1000000|if i had a million dollars|if i had 1000000;1000000
867-5309/Jenny|8675309|jenny|867 5309;8675309
""", MUS)
closest('Name a well-known song with a number in its title, closest to 50', MUS, 'k-songnum', 'songnum', 50, '50', SN, lambda v: f'{int(v):,}' if v >= 10000 else f'{int(v)}', 'abs', 60)
RD = numlist('racedist', """
5K|5 k|5000 meters|5000m|five k;3.107
10K|10 k|10000 meters|10000m|ten k;6.214
Marathon|full marathon;26.219
Half marathon|half;13.109
Mile|the mile|one mile|1 mile;1
100 meters|100m|100 meter dash|100 dash|100;0.0621
400 meters|400m|400 meter dash|400|quarter mile;0.2485
200 meters|200m|200 meter dash|200;0.1243
800 meters|800m|800|half mile;0.4971
1500 meters|1500m|1500|metric mile;0.932
8K|8 k;4.971
Ten-miler|10 miler|10 mile|ten mile|ten miler;10
3000 meter steeplechase|steeplechase|3000 meters|3000m|3k;1.864
15K|15 k;9.321
50K|50 k|ultramarathon|ultra;31.07
4x100 relay|4x100|4 by 100|400 relay;0.2485
4x400 relay|4x400|4 by 400|mile relay;0.994
110 meter hurdles|110 hurdles|hurdles|100 meter hurdles;0.0684
60 meters|60m|60 meter dash;0.0373
100-miler|100 miler|100 mile|100 miles;100
""", SP)
closest('Name a standard running race distance closest to 4 miles (track or road)', SP, 'k-racedist', 'racedist', 4, '4 miles', RD,
        lambda v: f'{v:.1f} miles' if v >= 1 else f'{v:.2f} mile', 'ratio', 8)
RT = numlist('runtime', """
Titanic;194
Avengers: Endgame|endgame|avengers endgame;181
Oppenheimer;180
The Wolf of Wall Street|wolf of wall street;180
The Lord of the Rings: The Return of the King|return of the king;201
The Godfather|godfather;175
Forrest Gump;142
Avatar;162
The Dark Knight|dark knight;152
Interstellar;169
Toy Story;81
The Lion King|lion king;88
Frozen;102
Barbie;114
Jaws;124
Star Wars|a new hope;121
Home Alone;103
Elf;97
Gone with the Wind;238
Schindler's List|schindlers list;195
Braveheart;178
Saving Private Ryan;169
The Green Mile|green mile;189
Pulp Fiction;154
The Shawshank Redemption|shawshank redemption|shawshank;142
Goodfellas;145
Inception;148
Top Gun: Maverick|top gun maverick|maverick;130
Avatar: The Way of Water|way of water|avatar 2;192
The Godfather Part II|godfather part 2|godfather 2|godfather part ii;202
The Lord of the Rings: The Fellowship of the Ring|fellowship of the ring;178
The Lord of the Rings: The Two Towers|two towers;179
Killers of the Flower Moon;206
The Irishman|irishman;209
The Batman|batman;176
Dances with Wolves;181
Lawrence of Arabia;222
Ben-Hur|ben hur;212
The Ten Commandments|ten commandments;220
The Sound of Music|sound of music;174
Casino;178
Heat;170
Scarface;170
Gladiator;155
Pearl Harbor;183
King Kong;187
Django Unchained|django;165
The Dark Knight Rises|dark knight rises;164
Avengers: Infinity War|infinity war;149
Wicked;160
Dune: Part Two|dune part two|dune 2|dune part 2;166
JFK;189
Malcolm X;202
The Deer Hunter|deer hunter;183
Gettysburg;254
Cleopatra;243
Magnolia;188
Babylon;189
The Aviator|aviator;170
Gangs of New York;167
The Departed|departed;151
Once Upon a Time in Hollywood;161
Harry Potter and the Chamber of Secrets|chamber of secrets;161
It Chapter Two|it chapter 2|it 2;169
Les Miserables|les mis;158
Apocalypse Now;147
Lincoln;150
Zack Snyder's Justice League|snyder cut|justice league snyder cut;242
Doctor Zhivago|dr zhivago;197
""", TV_)
def fmt_rt(v): return f'{int(v) // 60}h {int(v) % 60:02d}m'
closest('Name a famous movie with a running time closest to 3 hours', TV_, 'k-runtime', 'runtime', 180, '3 hours', RT, fmt_rt, 'abs', 90)
AB = numlist('abv', """
Beer|budweiser|corona|heineken|lager|bud;5
Wine|red wine|white wine|rose|merlot|chardonnay|cabernet|pinot noir|pinot grigio;12.5
Vodka|titos|grey goose|smirnoff;40
Whiskey|whisky|bourbon|scotch|jack daniels|jameson|crown royal|rye;40
Tequila|patron|jose cuervo|casamigos;40
Rum|bacardi;40
Gin|tanqueray|bombay;40
Champagne|prosecco|sparkling wine;12
Light beer|bud light|coors light|miller lite|michelob ultra;4.2
Hard seltzer|white claw|truly|seltzer;5
Sake;15
Baileys|irish cream|baileys irish cream;17
Jagermeister|jager;35
Fireball|cinnamon whiskey|fireball whisky;33
Brandy|cognac|hennessy;40
Hard cider|cider|angry orchard;5
Port|port wine;20
Kahlua|coffee liqueur;16
Malibu|coconut rum;21
Captain Morgan|spiced rum;35
Everclear|grain alcohol;95
Moscato;6
Sherry;17
Vermouth;17
Aperol;11
Campari;24
Amaretto|disaronno;28
Limoncello;28
Soju;17
Mezcal;40
Absinthe;60
Southern Comfort|soco;35
Grand Marnier;40
Cointreau;40
St-Germain|st germain|elderflower liqueur;20
Midori|melon liqueur;20
Frangelico|hazelnut liqueur;20
Chambord|raspberry liqueur;16.5
RumChata|rum chata;13.75
Pimm's|pimms;25
Sambuca;38
Ouzo;40
Madeira;19
Marsala;17
Mike's Hard Lemonade|mikes hard|mikes hard lemonade;5
Twisted Tea;5
Smirnoff Ice;4.5
Four Loko;12
IPA;6.5
Guinness|stout;4.2
Malt liquor|colt 45|olde english;6
Peanut butter whiskey|skrewball;35
Non-alcoholic beer|na beer|odouls;0.4
Wine cooler;4
""", FOOD)
closest('Name a kind of alcohol or liquor that is typically closest to 20% alcohol', FOOD, 'k-abv', 'abv', 20, '20%', AB, lambda v: f'about {v:g}%', 'abs', 40)
RO = numlist('roman', "I;1\nV;5\nX;10\nL;50\nC;100\nD;500\nM;1000", MIX)
closest('Name the Roman numeral letter worth closest to 200', MIX, 'k-roman', 'roman', 200, '200', RO, lambda v: f'{int(v):,}', 'ratio', 50)
GE = numlist('gestation', """
Human|person|people|woman|humans;280
Elephant;640
Dog;63
Cat;65
Horse;340
Cow;283
Giraffe;450
Rabbit|bunny;31
Mouse;20
Pig;114
Lion;110
Bear|black bear|grizzly bear|grizzly;220
Whale|blue whale;335
Dolphin;365
Tiger;105
Sheep;150
Goat;150
Gorilla;257
Chimpanzee|chimp;230
Monkey|rhesus monkey|macaque;165
Kangaroo;33
Deer|white-tailed deer;200
Rhino|rhinoceros;480
Hippo|hippopotamus;240
Zebra;375
Camel;400
Hamster;16
Guinea pig;65
Squirrel;44
Wolf;63
Fox;52
Panda|giant panda;135
Polar bear;240
Orca|killer whale;520
Moose;230
Elk;250
Bison|buffalo;285
Reindeer|caribou;225
Donkey;365
Llama;350
Alpaca;345
Baboon;180
Orangutan;260
Cheetah;93
Leopard;96
Hyena;110
Raccoon;63
Beaver;107
Porcupine;210
Koala;35
Opossum|possum;13
Rat;22
Ferret;42
Chinchilla;111
Hedgehog;35
Meerkat;77
Lemur;135
Manatee;380
Walrus;460
""", SCI)
closest('Name an animal whose pregnancy lasts closest to 6 months (humans go about 9)', SCI, 'k-gestation', 'gestation', 183, '6 months', GE,
        lambda v: f'about {int(v)} days', 'ratio', 8)
UF = numlist('ufc', "Lightweight;155\nWelterweight;170\nHeavyweight;265\nMiddleweight;185\nFeatherweight;145\nBantamweight;135\nFlyweight;125\nLight heavyweight;205\nStrawweight;115", SP)
closest('Name the UFC weight class with an upper limit closest to 160 pounds', SP, 'k-ufc', 'ufc', 160, '160 lb', UF, lambda v: f'{int(v)} lb', 'abs', 120)
NW = numlist('numword', """
Dozen;12
Pair|couple|duo|twosome|duet;2
Trio|triplet|hat trick|trilogy|triad|threesome;3
Century;100
Decade;10
Score;20
Baker's dozen|bakers dozen;13
Quartet|foursome|quad;4
Half dozen|six pack|sextet|half a dozen;6
Fortnight;14
Grand;1000
Millennium;1000
Million;1000000
Billion;1000000000
Single|solo;1
Quintet;5
Gross;144
Octet;8
Septet;7
Zero|zilch|nil|nada|nothing;0
Ream;500
Myriad;10000
Trillion;1000000000000
Googol;1e100
""", MIX)
def fmt_nw(v): return 'a 1 with 100 zeros' if v > 1e20 else f'{int(v):,}'
closest("Name a word that stands for an exact number (like 'trio' for 3), closest to 15", MIX, 'k-numword', 'numword', 15, '15', NW, fmt_nw, 'abs', 30)
UC = numlist('uscash', """
Quarter|25 cents|twenty five cents;0.25
Dime|10 cents|ten cents;0.10
Nickel|5 cents|five cents;0.05
Penny|cent|one cent|1 cent;0.01
Dollar (coin or bill)|dollar|dollar bill|one dollar bill|dollar coin|silver dollar|single|buck|1 dollar|one dollar;1
Twenty-dollar bill|twenty|20 dollar bill|twenty dollar bill|20;20
Five-dollar bill|five|fiver|5 dollar bill|five dollar bill|5;5
Ten-dollar bill|ten|10 dollar bill|ten dollar bill|10;10
Hundred-dollar bill|hundred|100 dollar bill|hundred dollar bill|benjamin|c note|100;100
Fifty-dollar bill|fifty|50 dollar bill|fifty dollar bill|50;50
Half dollar|50 cent piece|fifty cent piece|kennedy half dollar|50 cents|fifty cents|half-dollar;0.50
Two-dollar bill|two|2 dollar bill|two dollar bill|2;2
""", MIX)
def fmt_uc(v): return f'{int(round(v * 100))} cent' + ('' if v < 0.011 else 's') if v < 1 else f'{int(v)} dollar' + ('' if v == 1 else 's')
closest('Name a US coin or bill worth closest to 40 cents', MIX, 'k-uscash', 'uscash', 0.40, '40 cents', UC, fmt_uc, 'ratio', 30)
BC = numlist('bodycount', """
Teeth|adult teeth|permanent teeth;32
Fingers;10
Toes;10
Ribs;24
Bones (whole body)|bones|total bones;206
Eyes;2
Ears;2
Lungs;2
Kidneys;2
One-of-a-kind organs (heart, brain, liver...)|heart|brain|liver|stomach|nose|mouth|tongue|spleen|pancreas|bladder;1
Chromosomes;46
Vertebrae (counting the fused ones)|vertebrae|spine bones|bones in the spine|spine;33
Heart chambers|chambers of the heart|chambers;4
Senses;5
Wisdom teeth;4
Fingers and toes together|digits|fingers and toes|nails|fingernails and toenails;20
Limbs|arms and legs;4
Arms;2
Legs;2
Hands;2
Feet;2
Thumbs;2
Knees|kneecaps;2
Nostrils;2
Bones in one hand|hand bones|bones in the hand|hand;27
Bones in one foot|foot bones|bones in the foot|foot;26
Chromosome pairs|pairs of chromosomes;23
Skull bones|bones in the skull|skull;22
Neck vertebrae|cervical vertebrae|neck bones|cervical;7
Thoracic vertebrae|thoracic;12
Lumbar vertebrae|lumbar;5
Molars;12
Incisors;8
Canine teeth|canines;4
Premolars;8
Spinal nerves (pairs)|spinal nerves;31
Cranial nerves (pairs)|cranial nerves;12
Heart valves|valves;4
Wrist bones (one wrist)|wrist bones|carpals|carpal bones;8
Ankle bones (one ankle)|ankle bones|tarsals|tarsal bones;7
Finger and toe bones|phalanges;56
Lung lobes|lobes of the lungs|lobes;5
Rotator cuff muscles|rotator cuff;4
Quad muscles|quads|quadriceps;4
Hamstring muscles|hamstrings;3
Facial bones|bones in the face;14
""", SCI)
closest('Name something the adult human body has an exact number of (like 10 fingers), closest to 30', SCI, 'k-bodycount', 'bodycount', 30, '30', BC,
        lambda v: f'{int(v)}', 'abs', 40)
_tw = [p for p in PROMPTS if p['q'].startswith('Name a gift from')][0]['ds']
_day = {'partridge': 1, 'turtle': 2, 'french': 3, 'calling': 4, 'ring': 5, 'geese': 6, 'swan': 7, 'maid': 8, 'ladies': 9, 'lords': 10, 'piper': 11, 'drummer': 12}
TW = {}
for _i, _e in enumerate(DS[_tw]):
    _k = [k for k in _day if k in _e['d'].lower()]
    assert len(_k) == 1, _e['d']
    TW[_i] = [_day[_k[0]]]
assert sorted(v[0] for v in TW.values()) == list(range(1, 13))
closest('Name the gift from "The Twelve Days of Christmas" that arrives on the day closest to the 7th', MIX, 'k-twelve', _tw, 7, 'day 7', TW,
        lambda v: f'day {int(v)}', 'abs', 10)
