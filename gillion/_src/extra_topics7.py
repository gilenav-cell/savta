# Batch 7a: new Rare topics for the daily bank (cast, food, places, people).
simple('shrek', """
Shrek
Donkey
Fiona|princess fiona
Puss in Boots|puss
Lord Farquaad|farquaad
Gingerbread Man|gingy
Dragon
Prince Charming|charming
Fairy Godmother
Pinocchio
Three Little Pigs|the three little pigs
Big Bad Wolf|wolf
Three Blind Mice
King Harold|the king
Queen Lillian|the queen
Rumpelstiltskin
Magic Mirror|mirror
Arthur|artie
Merlin
Doris|ugly stepsister
Captain Hook|hook
Muffin Man
Monsieur Hood|robin hood
Thelonious
Sleeping Beauty
Snow White
Cinderella
Rapunzel
Humpty Dumpty
Kitty Softpaws
Mongo
Dronkeys
Farkle|fergus|felicia
""", ['Name a character from the Shrek movies'], TV_)
simple('bread', """
White bread|white
Wheat bread|wheat|whole wheat
Sourdough
Bagel
Rye
Baguette|french bread
Tortilla
Croissant
Pita
Naan
Cornbread
Banana bread
Biscuit
English muffin
Brioche
Ciabatta
Focaccia
Garlic bread
Pumpernickel
Challah
Roll|dinner roll|bun
Multigrain
Pretzel|soft pretzel
Texas toast
Flatbread
Italian bread|italian
Breadstick|breadsticks
Hawaiian roll|kings hawaiian
Potato bread
Matzo|matzah
Raisin bread|cinnamon raisin
Zucchini bread
Pumpkin bread
Soda bread|irish soda bread
Scone
Crumpet
Monkey bread
Babka
Lavash
Roti
Injera
Arepa
Fry bread
Panettone
Ezekiel bread|ezekiel
Bao|steamed bun
Paratha
Stollen
""", ['Name a kind of bread'], FOOD)
simple('beefcut', """
Ribeye|rib eye
Filet mignon|filet|tenderloin
Sirloin|top sirloin
T-bone|t bone
New York strip|ny strip|strip steak|strip
Brisket
Porterhouse
Prime rib
Ground beef|hamburger
Flank steak|flank
Skirt steak|skirt
Chuck|chuck roast|pot roast
Short ribs|short rib
Tomahawk
Tri-tip|tri tip
Rump|rump roast
Round|top round|bottom round|eye of round
London broil
Hanger steak|hanger
Flat iron
Shank
Oxtail
Cube steak
Delmonico
Picanha|coulotte
Chateaubriand
Bavette
Denver steak|denver
Beef cheeks|cheek
Tongue
Back ribs|beef ribs
Burnt ends
""", ['Name a cut of beef or steak'], FOOD)
simple('seas', """
Atlantic Ocean|atlantic
Pacific Ocean|pacific
Mediterranean Sea|mediterranean
Caribbean Sea|caribbean
Indian Ocean|indian
Arctic Ocean|arctic
Red Sea
Dead Sea
Black Sea
Gulf of Mexico|gulf
North Sea
Baltic Sea|baltic
Southern Ocean|antarctic ocean|southern
Caspian Sea|caspian
South China Sea
Bering Sea|bering
Arabian Sea
Sea of Japan
Aegean Sea|aegean
Adriatic Sea|adriatic
Sea of Galilee|galilee
Coral Sea
Tasman Sea
Irish Sea
Yellow Sea
East China Sea
Philippine Sea
Sargasso Sea|sargasso
Ionian Sea|ionian
Tyrrhenian Sea|tyrrhenian
Barents Sea|barents
Norwegian Sea
Labrador Sea
Beaufort Sea
Andaman Sea
Aral Sea
Salton Sea
Weddell Sea
Ross Sea
Timor Sea
Java Sea
Celtic Sea
Sea of Okhotsk|okhotsk
Persian Gulf
Bay of Bengal
Hudson Bay
""", ['Name an ocean or a sea'], GEO)
simple('desert', """
Sahara
Mojave
Gobi
Death Valley
Kalahari
Arabian|arabian desert
Sonoran
Atacama
Antarctica|antarctic
Namib
Negev
Painted Desert
Great Basin
Chihuahuan
Sinai
Outback|great victoria|australian outback
Patagonian|patagonia
Thar
Black Rock|black rock desert
Syrian
Taklamakan
Nubian
Libyan
Karakum
Colorado Desert
Simpson
Gibson
Judean
Great Sandy
White Sands
Danakil
Kyzylkum
Arctic
""", ['Name a desert'], GEO)
simple('province', "Ontario\nQuebec\nBritish Columbia|bc\nAlberta\nNova Scotia\nManitoba\nSaskatchewan\nNewfoundland and Labrador|newfoundland|labrador\nNew Brunswick\nPrince Edward Island|pei\nYukon\nNorthwest Territories|nwt\nNunavut",
       ['Name a Canadian province or territory'], GEO)
simple('nyc', """
Manhattan
Brooklyn
Queens
The Bronx|bronx
Harlem
Staten Island
SoHo
Times Square
Chinatown
Greenwich Village|the village|west village
Upper East Side
Upper West Side
Williamsburg
Tribeca
Little Italy
Chelsea
Midtown
Hell's Kitchen|hells kitchen
Wall Street|financial district|fidi
Coney Island
East Village
Lower East Side
Bushwick
Astoria
Flushing
Brooklyn Heights
Park Slope
DUMBO
Bedford-Stuyvesant|bed stuy|bedford stuyvesant
Crown Heights
Murray Hill
Gramercy
Flatiron
NoHo
Nolita
Meatpacking District|meatpacking
Washington Heights
Inwood
Long Island City
Jamaica
Forest Hills
Red Hook
Greenpoint
Battery Park City|battery park
Kips Bay
Morningside Heights
Riverdale
Rockaway|the rockaways|far rockaway
Sunnyside
Jackson Heights
Bay Ridge
Flatbush
Brighton Beach
Sheepshead Bay
Fort Greene
Prospect Heights
Carroll Gardens
Cobble Hill
Roosevelt Island
Spanish Harlem|east harlem
""", ['Name a borough or neighborhood in New York City'], GEO)
simple('street', """
Broadway
Wall Street
Main Street
Sesame Street
Fifth Avenue|5th avenue
Bourbon Street
Route 66
Abbey Road
Sunset Boulevard|sunset strip|sunset blvd
Hollywood Boulevard|hollywood blvd
Pennsylvania Avenue
The Las Vegas Strip|the strip|vegas strip|las vegas strip
Rodeo Drive
Madison Avenue
Park Avenue
Lombard Street
Beale Street
Champs-Elysees|champs elysees
Michigan Avenue|magnificent mile
Elm Street
Downing Street|10 downing street
Baker Street
Bleecker Street
42nd Street
Mulholland Drive
Pacific Coast Highway|pch|highway 1
Lake Shore Drive
Ocean Drive
Peachtree Street|peachtree
Monument Avenue
Broad Street
Canal Street
Houston Street
Haight Street|haight ashbury
Santa Monica Boulevard
Wilshire Boulevard
Melrose Avenue|melrose
Ventura Boulevard
Music Row
Duval Street
Penny Lane
Easy Street
Savile Row
Carnaby Street
Oxford Street
Las Ramblas|la rambla
Via Dolorosa
Blue Ridge Parkway
Skyline Drive
Bowery|the bowery
Lexington Avenue
Mass Ave|massachusetts avenue
Newbury Street
South Street
Market Street
Castro Street
Embarcadero
Cary Street
Yonge Street
Electric Avenue
Yellow Brick Road
Privet Drive
Evergreen Terrace
Wisteria Lane
Mockingbird Lane
Jump Street|21 jump street
""", ['Name a famous street or road (real or fictional)'], GEO)
simple('airport', """
JFK|kennedy|john f kennedy
LAX|los angeles
O'Hare|ohare|chicago ohare|ord
Atlanta|hartsfield|hartsfield jackson|atl
LaGuardia|lga
Heathrow|london heathrow
Dallas/Fort Worth|dfw|dallas fort worth|dallas
Denver|dia|den
Newark|ewr
Dulles|iad|washington dulles
Reagan National|reagan|dca|national
Miami|mia
Orlando|mco
San Francisco|sfo
Logan|boston|boston logan
Las Vegas|harry reid|mccarran|las
Seattle-Tacoma|seatac|sea tac|seattle
Charlotte|charlotte douglas|clt
BWI|baltimore|baltimore washington
Phoenix Sky Harbor|sky harbor|phoenix
Richmond|ric|richmond international
Midway|chicago midway
Houston|george bush|bush intercontinental|iah
Philadelphia|phl
Detroit|dtw|detroit metro
Minneapolis-St. Paul|msp|minneapolis
Charles de Gaulle|cdg|paris
Gatwick
Honolulu|hnl
Raleigh-Durham|rdu|raleigh
Nashville|bna
Love Field|dallas love field
Hobby|houston hobby
Salt Lake City|slc
San Diego
Tampa
Fort Lauderdale
Norfolk|orf
New Orleans|louis armstrong|msy
Austin
John Wayne|orange county|santa ana
Burbank|hollywood burbank
Oakland
Portland|pdx
Toronto Pearson|pearson|toronto
Frankfurt
Schiphol|amsterdam
Dubai
Changi|singapore
Narita|tokyo narita
Haneda
Cancun
Ben Gurion|tel aviv
Anchorage
Kansas City
St. Louis|lambert
Pittsburgh
Cleveland
Indianapolis
Cincinnati|cvg
Memphis
Dayton
Newport News|patrick henry
Charlottesville
Roanoke
""", ['Name a major airport (the name, city or code)'], GEO)
simple('landform', """
Mountain
Island
Valley
Canyon
Volcano
Hill
Peninsula
Beach
Glacier
Cave|cavern
Cliff
Plateau
Plain|plains|prairie
Waterfall
Delta
Bay
Swamp|marsh|wetland|bog
Dune|sand dune
Mesa
Fjord
Reef|coral reef
Geyser
Gorge
Lagoon
Cape
Isthmus
Archipelago
Strait
Butte
Ridge
Basin
Atoll
Tundra
Savanna
Oasis
Crater
Bluff
Hot spring
Sinkhole
Foothills
Estuary
Sandbar
Mountain pass|pass
Badlands
Rainforest|jungle
Arch
Hoodoo
Moraine
Tombolo
""", ['Name a landform (a natural feature like a valley)'], GEO)
simple('skiresort', """
Vail
Aspen
Breckenridge|breck
Park City
Whistler|whistler blackcomb
Jackson Hole
Killington
Stowe
Telluride
Snowshoe
Wintergreen
Massanutten
Steamboat|steamboat springs
Big Sky
Mammoth|mammoth mountain
Heavenly
Palisades Tahoe|squaw valley|palisades
Sun Valley
Deer Valley
Snowbird
Alta
Keystone
Copper Mountain|copper
Beaver Creek
Crested Butte
Taos
Sugarloaf
Sunday River
Okemo
Stratton
Mount Snow
Jay Peak
Sugarbush
Bretton Woods
Loon|loon mountain
Whiteface|lake placid
Hunter|hunter mountain
Seven Springs
Snowmass
Winter Park
Arapahoe Basin|a basin
Banff|lake louise|sunshine village
Mont Tremblant|tremblant
Zermatt
Chamonix
St. Moritz|saint moritz
Bryce|bryce resort
The Homestead|homestead
Canaan Valley
Timberline
Northstar
Mount Bachelor|bachelor
Brighton
Solitude
Powder Mountain
Wisp
Liberty|liberty mountain
Whitetail
Camelback
Blue Mountain
Sugar Mountain
Beech Mountain
Windham
Gore Mountain|gore
Purgatory
Wolf Creek
Schweitzer
Mount Hood|timberline lodge
""", ['Name a ski resort'], GEO)
simple('themepark', """
Disney World|walt disney world|magic kingdom
Disneyland
Universal Studios|universal|universal orlando
Six Flags
Busch Gardens
Kings Dominion
Epcot
SeaWorld|sea world
Cedar Point
Hersheypark|hershey park
Dollywood
Animal Kingdom
Hollywood Studios|mgm studios
Islands of Adventure
Legoland
Knott's Berry Farm|knotts berry farm|knotts
Carowinds
Kings Island
Coney Island|luna park
Six Flags Great Adventure|great adventure
Six Flags Magic Mountain|magic mountain
Water Country USA|water country
California Adventure|disney california adventure
Silver Dollar City
Kennywood
Dorney Park
Sesame Place
Epic Universe
Volcano Bay
Typhoon Lagoon
Blizzard Beach
Great Wolf Lodge
Knoebels
Holiday World
Worlds of Fun
Valleyfair
Canobie Lake Park|canobie lake
Lake Compounce
Elitch Gardens
Lagoon
Michigan's Adventure|michigans adventure
Disneyland Paris|euro disney
Tokyo Disneyland
Europa-Park|europa park
Alton Towers
Tivoli Gardens|tivoli
Morey's Piers|moreys piers
Schlitterbahn
Wet 'n Wild|wet n wild
Discovery Cove
Aquatica
Santa Cruz Beach Boardwalk
Playland
Adventureland
Fun Spot
Six Flags Over Georgia
Six Flags America
Six Flags Fiesta Texas|fiesta texas
Kentucky Kingdom
""", ['Name a theme park or amusement park'], GEO)

# ── People ──
simple('talkhost', """
Oprah Winfrey|oprah
Jimmy Fallon|fallon
Ellen DeGeneres|ellen
Jimmy Kimmel|kimmel
David Letterman|letterman
Jay Leno|leno
Conan O'Brien|conan
Stephen Colbert|colbert
Johnny Carson|carson
Jon Stewart
Dr. Phil|dr phil|phil mcgraw
Kelly Clarkson
Steve Harvey
Jerry Springer|springer
Seth Meyers
James Corden|corden
Maury Povich|maury
Trevor Noah
John Oliver
Kelly Ripa
Regis Philbin|regis
Wendy Williams
Drew Barrymore
Bill Maher
Craig Ferguson
Rosie O'Donnell|rosie
Arsenio Hall|arsenio
Montel Williams|montel
Ricki Lake
Tyra Banks|tyra
Dr. Oz|dr oz
Whoopi Goldberg|whoopi
Barbara Walters
Joy Behar
Larry King
Howard Stern
Ryan Seacrest
Michael Strahan
Hoda Kotb|hoda
Kathie Lee Gifford|kathie lee
Andy Cohen
Chelsea Handler
Graham Norton
Jennifer Hudson
Rachael Ray
Queen Latifah
Phil Donahue|donahue
Sally Jessy Raphael|sally jessy
Geraldo Rivera|geraldo
Dick Cavett
Jack Paar
Merv Griffin
Mike Douglas
Carson Daly
Greg Gutfeld|gutfeld
Samantha Bee
Lilly Singh
Tamron Hall
Sherri Shepherd|sherri
Meredith Vieira
Katie Couric
Harry Connick Jr.|harry connick
Dinah Shore
""", ['Name a TV talk show host (daytime or late night)'], TV_)
simple('comedian', """
Kevin Hart
Dave Chappelle|chappelle
Jerry Seinfeld|seinfeld
Chris Rock
Eddie Murphy
Robin Williams
Adam Sandler
Jim Carrey
Richard Pryor
George Carlin
Bill Burr
Joe Rogan
Amy Schumer
Ellen DeGeneres|ellen
Jim Gaffigan
Sebastian Maniscalco
Nate Bargatze
John Mulaney
Bo Burnham
Ali Wong
Tina Fey
Will Ferrell
Steve Martin
Bill Murray
Whoopi Goldberg
Joan Rivers
Rodney Dangerfield
Louis C.K.|louis ck
Tom Segura
Bert Kreischer
Theo Von
Shane Gillis
Matt Rife
Trevor Noah
Hasan Minhaj
Pete Davidson
Katt Williams
Bernie Mac
Steve Harvey
Cedric the Entertainer|cedric
Martin Lawrence
Jamie Foxx
Wanda Sykes
Tiffany Haddish
Sarah Silverman
Chelsea Handler
Kathy Griffin
Larry the Cable Guy
Jeff Foxworthy
Bill Engvall
Ron White
Gabriel Iglesias|fluffy
George Lopez
Carlos Mencia
Dane Cook
Daniel Tosh|tosh
Demetri Martin
Mitch Hedberg
Zach Galifianakis
Aziz Ansari
Kumail Nanjiani
Ricky Gervais
Jimmy Carr
Russell Peters
Norm Macdonald
Chris Farley
Andrew Dice Clay
Sam Kinison
Eddie Izzard
Lewis Black
Patton Oswalt
Mike Birbiglia
Iliza Shlesinger|iliza
Taylor Tomlinson
Nikki Glaser
Jo Koy
Andrew Schulz
Mark Normand
Ray Romano
Tim Allen
Drew Carey
Bob Hope
Don Rickles
Jerry Lewis
Lucille Ball
Redd Foxx
Bill Cosby
Jeff Dunham
Gilbert Gottfried
Bob Saget
Garry Shandling
Billy Crystal
Chevy Chase
Leslie Jones
Marc Maron
Conan O'Brien|conan
Stephen Colbert
John Candy
""", ['Name a famous comedian'], TV_)
simple('snl', """
Will Ferrell
Eddie Murphy
Adam Sandler
Tina Fey
Kristen Wiig
Chris Farley
Bill Murray
Kate McKinnon
Amy Poehler
Andy Samberg
Pete Davidson
Kenan Thompson|kenan
Mike Myers
Dana Carvey
Chevy Chase
Jimmy Fallon
John Belushi
Dan Aykroyd
Chris Rock
David Spade
Maya Rudolph
Bill Hader
Jason Sudeikis
Seth Meyers
Fred Armisen
Tracy Morgan
Molly Shannon
Phil Hartman
Colin Jost
Michael Che
Cecily Strong
Aidy Bryant
Leslie Jones
Bowen Yang
Gilda Radner
Jane Curtin
Norm Macdonald
Rob Schneider
Cheri Oteri
Ana Gasteyer
Chris Kattan
Darrell Hammond
Will Forte
Rachel Dratch
Horatio Sanz
Tim Meadows
Kevin Nealon
Jon Lovitz
Dennis Miller
Julia Louis-Dreyfus
Robert Downey Jr.
Ben Stiller
Billy Crystal
Martin Short
Joe Piscopo
Garrett Morris
Laraine Newman
Vanessa Bayer
Bobby Moynihan
Taran Killam
Jay Pharoah
Kyle Mooney
Beck Bennett
Heidi Gardner
Chloe Fineman
Ego Nwodim
Mikey Day
Marcello Hernandez
Sarah Sherman
James Austin Johnson
Sasheer Zamata
Abby Elliott
Nasim Pedrad
Jenny Slate
Casey Wilson
Michaela Watkins
Chris Parnell
Jim Breuer
Colin Quinn
Victoria Jackson
Jan Hooks
Nora Dunn
Al Franken
Chris Redd
Melissa Villasenor
Alex Moffat
Punkie Johnson
Andrew Dismukes
Sarah Silverman
Damon Wayans
Janeane Garofalo
""", ['Name a Saturday Night Live cast member (past or present)'], TV_)
simple('tvchef', """
Gordon Ramsay|ramsay
Guy Fieri
Bobby Flay
Julia Child
Emeril Lagasse|emeril
Rachael Ray
Martha Stewart
Anthony Bourdain|bourdain
Wolfgang Puck
Ina Garten|barefoot contessa
Giada De Laurentiis|giada
Paula Deen
Alton Brown
Jamie Oliver
Chef Boyardee|boyardee
Ree Drummond|pioneer woman
Mario Batali
Buddy Valastro|cake boss
Jose Andres
David Chang
Masaharu Morimoto|morimoto
Carla Hall
Tom Colicchio
Padma Lakshmi|padma
Duff Goldman
Andrew Zimmern
Nigella Lawson
Thomas Keller
Rick Bayless
Marcus Samuelsson
Michael Symon
Anne Burrell
Geoffrey Zakarian
Alex Guarnaschelli
Sunny Anderson
Tyler Florence
Sandra Lee
Robert Irvine
Cat Cora
Curtis Stone
Jacques Pepin
Nobu Matsuhisa|nobu
Alice Waters
Samin Nosrat
Roy Choi
Matty Matheson
Salt Bae|nusret
Molly Yeh
Christina Tosi
Ming Tsai
Lidia Bastianich|lidia
Trisha Yearwood
Valerie Bertinelli
Kardea Brown
Jet Tila
Aaron Sanchez
Scott Conant
Amanda Freitag
Maneet Chauhan
Marc Murphy
Chris Santos
Ted Allen
Paul Hollywood
Mary Berry
Prue Leith
Joel Robuchon
Alain Ducasse
Daniel Boulud
Eric Ripert
Grant Achatz
Rene Redzepi
Massimo Bottura
Stephanie Izard
Kwame Onwuachi
Carla Lalli Music
Claire Saffitz
Joshua Weissman
Babish|binging with babish|andrew rea
Graham Elliot
Joe Bastianich
""", ['Name a celebrity chef or TV cook'], FOOD)
simple('scientist', """
Albert Einstein|einstein
Isaac Newton|newton
Thomas Edison|edison
Nikola Tesla|tesla
Marie Curie|curie
Charles Darwin|darwin
Galileo
Stephen Hawking|hawking
Benjamin Franklin|ben franklin|franklin
Leonardo da Vinci|da vinci
Alexander Graham Bell|bell
The Wright brothers|wright brothers|orville wright|wilbur wright
Neil deGrasse Tyson
Bill Nye
Carl Sagan|sagan
George Washington Carver|carver
Louis Pasteur|pasteur
Aristotle
Archimedes
Copernicus
Henry Ford|ford
Steve Jobs
Alan Turing|turing
J. Robert Oppenheimer|oppenheimer
Jane Goodall|goodall
Gregor Mendel|mendel
Johannes Kepler|kepler
Michael Faraday|faraday
Niels Bohr|bohr
Max Planck|planck
Alexander Fleming|fleming
Jonas Salk|salk
Rosalind Franklin
Watson and Crick|james watson|francis crick|watson|crick
Dmitri Mendeleev|mendeleev
Pythagoras
Euclid
Eli Whitney|whitney
Samuel Morse|morse
Guglielmo Marconi|marconi
Johannes Gutenberg|gutenberg
Robert Fulton|fulton
Alfred Nobel|nobel
Edwin Hubble|hubble
Richard Feynman|feynman
Enrico Fermi|fermi
Erwin Schrodinger|schrodinger
Werner Heisenberg|heisenberg
Sigmund Freud|freud
Ivan Pavlov|pavlov
Rachel Carson
Katherine Johnson
Ada Lovelace|lovelace
Grace Hopper
Tim Berners-Lee|berners lee
Bill Gates
Elon Musk
Hippocrates
Edward Jenner|jenner
Robert Hooke|hooke
Blaise Pascal|pascal
Rene Descartes|descartes
James Watt|watt
Alessandro Volta|volta
Andre-Marie Ampere|ampere
Georg Ohm|ohm
Heinrich Hertz|hertz
Lord Kelvin|kelvin
James Clerk Maxwell|maxwell
Ernest Rutherford|rutherford
Carl Linnaeus|linnaeus
Antoine Lavoisier|lavoisier
Robert Boyle|boyle
John Dalton|dalton
Louis Braille|braille
Charles Babbage|babbage
Philo Farnsworth|farnsworth
Garrett Morgan
Hedy Lamarr
Lise Meitner
Chien-Shiung Wu
Sally Ride
Mae Jemison
Percy Spencer
Elisha Otis|otis
Cyrus McCormick|mccormick
Charles Goodyear|goodyear
George Eastman|eastman
Willis Carrier|carrier
Dr. Fauci|fauci|anthony fauci
Oliver Sacks
E. O. Wilson
Michio Kaku
Brian Cox
Ptolemy
Tycho Brahe|brahe
Francis Bacon
""", ['Name a famous scientist or inventor'], SCI)
simple('author', """
Stephen King
J.K. Rowling|jk rowling|rowling
William Shakespeare|shakespeare
Dr. Seuss|dr seuss|seuss
Mark Twain|twain
Ernest Hemingway|hemingway
Charles Dickens|dickens
Jane Austen|austen
J.R.R. Tolkien|tolkien|jrr tolkien
George Orwell|orwell
F. Scott Fitzgerald|fitzgerald
Edgar Allan Poe|poe
Agatha Christie
Harper Lee
John Grisham|grisham
Dan Brown
James Patterson
Roald Dahl|dahl
George R.R. Martin|george rr martin
C.S. Lewis|cs lewis
Maya Angelou
John Steinbeck|steinbeck
Nicholas Sparks
Suzanne Collins
Stephenie Meyer
Colleen Hoover
Danielle Steel
Tom Clancy
Michael Crichton|crichton
J.D. Salinger|salinger|jd salinger
Leo Tolstoy|tolstoy
Fyodor Dostoevsky|dostoevsky
Homer
Oscar Wilde
Emily Dickinson
Robert Frost
Walt Whitman
Toni Morrison
Kurt Vonnegut|vonnegut
Ray Bradbury|bradbury
Isaac Asimov|asimov
H.G. Wells|hg wells
Jules Verne
Mary Shelley
Bram Stoker
Arthur Conan Doyle|conan doyle
Louisa May Alcott|alcott
Charlotte Bronte|bronte|emily bronte
Virginia Woolf|woolf
James Joyce
William Faulkner|faulkner
Herman Melville|melville
Nathaniel Hawthorne|hawthorne
Jack London
Truman Capote|capote
Cormac McCarthy
Margaret Atwood|atwood
Neil Gaiman
Rick Riordan
R.L. Stine|rl stine
Judy Blume
Beverly Cleary
Shel Silverstein
E.B. White|eb white
Lewis Carroll
Hans Christian Andersen
The Brothers Grimm|brothers grimm|grimm
Aesop
Victor Hugo
Alexandre Dumas|dumas
Franz Kafka|kafka
Gabriel Garcia Marquez|marquez
Paulo Coelho
Khaled Hosseini
Gillian Flynn
Malcolm Gladwell
Michael Lewis
Brene Brown
James Clear
Sarah J. Maas|sarah j maas
Rebecca Yarros
Emily Henry
Brandon Sanderson
Frank Herbert
Douglas Adams
Terry Pratchett
Anne Rice
Dean Koontz
Lee Child
David Baldacci
Nora Roberts
Jodi Picoult
Kristin Hannah
Delia Owens
John Green
Veronica Roth
Lois Lowry
Sylvia Plath
Langston Hughes
Ayn Rand
Dante
Chaucer|geoffrey chaucer
Henry David Thoreau|thoreau
Ralph Waldo Emerson|emerson
""", ['Name a famous author or poet'], MIX)
simple('tennis', """
Serena Williams|serena
Roger Federer|federer
Rafael Nadal|nadal|rafa
Novak Djokovic|djokovic
Venus Williams|venus
Andre Agassi|agassi
Pete Sampras|sampras
John McEnroe|mcenroe
Maria Sharapova|sharapova
Andy Murray
Coco Gauff|gauff
Naomi Osaka|osaka
Carlos Alcaraz|alcaraz
Andy Roddick|roddick
Billie Jean King
Steffi Graf|graf
Martina Navratilova|navratilova
Chris Evert|evert
Bjorn Borg|borg
Jimmy Connors|connors
Arthur Ashe|ashe
Anna Kournikova|kournikova
Jannik Sinner|sinner
Iga Swiatek|swiatek
Monica Seles|seles
Martina Hingis|hingis
Boris Becker|becker
Ivan Lendl|lendl
Stefan Edberg|edberg
Rod Laver|laver
Lleyton Hewitt|hewitt
Stan Wawrinka|wawrinka
Juan Martin del Potro|del potro
Nick Kyrgios|kyrgios
Daniil Medvedev|medvedev
Alexander Zverev|zverev
Stefanos Tsitsipas|tsitsipas
Taylor Fritz|fritz
Frances Tiafoe|tiafoe
Ben Shelton|shelton
Aryna Sabalenka|sabalenka
Ashleigh Barty|ash barty|barty
Simona Halep|halep
Caroline Wozniacki|wozniacki
Victoria Azarenka|azarenka
Kim Clijsters|clijsters
Justine Henin|henin
Lindsay Davenport|davenport
Jennifer Capriati|capriati
Sloane Stephens
Madison Keys
Jessica Pegula|pegula
Emma Raducanu|raducanu
Althea Gibson
Jim Courier|courier
Michael Chang
Pat Rafter|rafter
Goran Ivanisevic|ivanisevic
Marat Safin|safin
James Blake
John Isner|isner
Mardy Fish
The Bryan brothers|bryan brothers|bob bryan|mike bryan
Gael Monfils|monfils
Jo-Wilfried Tsonga|tsonga
David Ferrer|ferrer
Tomas Berdych|berdych
Marin Cilic|cilic
Kei Nishikori|nishikori
Dominic Thiem|thiem
Casper Ruud|ruud
Holger Rune|rune
Elena Rybakina|rybakina
Ons Jabeur|jabeur
Petra Kvitova|kvitova
Angelique Kerber|kerber
Garbine Muguruza|muguruza
Bianca Andreescu|andreescu
Li Na
Ana Ivanovic|ivanovic
Jelena Jankovic|jankovic
Tracy Austin
Margaret Court
Evonne Goolagong|goolagong
Don Budge
Bill Tilden|tilden
Ken Rosewall|rosewall
John Newcombe|newcombe
Ilie Nastase|nastase
Guillermo Vilas|vilas
Mats Wilander|wilander
Yannick Noah
Gabriela Sabatini|sabatini
Arantxa Sanchez Vicario|sanchez vicario
Mary Pierce
Amelie Mauresmo|mauresmo
""", ['Name a famous tennis player'], SP)
simple('fighter', """
Muhammad Ali|ali|cassius clay
Mike Tyson|tyson
Conor McGregor|mcgregor
Floyd Mayweather|mayweather
Rocky Marciano|marciano
Manny Pacquiao|pacquiao
Jon Jones
Ronda Rousey|rousey
Khabib Nurmagomedov|khabib
George Foreman|foreman
Joe Frazier|frazier
Evander Holyfield|holyfield
Sugar Ray Leonard
Oscar De La Hoya|de la hoya
Canelo Alvarez|canelo
Tyson Fury|fury
Anderson Silva
Georges St-Pierre|gsp|georges st pierre
Chuck Liddell|liddell
Jake Paul
Lennox Lewis
Joe Louis
Jack Dempsey|dempsey
Sugar Ray Robinson
Roy Jones Jr.|roy jones
Marvin Hagler|hagler
Thomas Hearns|hearns
Roberto Duran|duran
Julio Cesar Chavez|chavez
Larry Holmes
Sonny Liston|liston
Jack Johnson
Deontay Wilder|wilder
Anthony Joshua
Gennady Golovkin|ggg|golovkin
Terence Crawford|crawford
Wladimir Klitschko|klitschko|vitali klitschko
Bernard Hopkins
Riddick Bowe|bowe
Buster Douglas
Micky Ward
Arturo Gatti|gatti
Ryan Garcia
Gervonta Davis|tank davis
Royce Gracie|gracie
Randy Couture|couture
Tito Ortiz
Brock Lesnar|lesnar
Daniel Cormier|cormier
Stipe Miocic|miocic
Israel Adesanya|adesanya
Nate Diaz|nick diaz|diaz
Dustin Poirier|poirier
Jorge Masvidal|masvidal
Amanda Nunes|nunes
Holly Holm
Jose Aldo|aldo
Max Holloway|holloway
Alexander Volkanovski|volkanovski
Islam Makhachev|makhachev
Francis Ngannou|ngannou
Kamaru Usman|usman
Fedor Emelianenko|fedor
BJ Penn
Matt Hughes
Ken Shamrock|shamrock
Forrest Griffin
Rampage Jackson|quinton jackson|rampage
Michael Bisping|bisping
Demetrious Johnson|mighty mouse
Charles Oliveira|oliveira
Justin Gaethje|gaethje
Sean O'Malley|omalley
Alex Pereira|pereira
Cain Velasquez|velasquez
Urijah Faber|faber
Dominick Cruz
Frankie Edgar
Chael Sonnen|sonnen
Colby Covington|covington
Tony Ferguson
Paddy Pimblett|paddy the baddy
Laila Ali
Claressa Shields
Katie Taylor
Vasyl Lomachenko|lomachenko
Oleksandr Usyk|usyk
Naoya Inoue|inoue
Max Schmeling|schmeling
Jake LaMotta|lamotta
Rubin Carter|hurricane carter
James Braddock|braddock
Gene Tunney|tunney
Ezzard Charles
Archie Moore
Henry Armstrong
Pernell Whitaker|whitaker
Hector Camacho|camacho
Prince Naseem Hamed|naseem hamed
Ricky Hatton|hatton
Butterbean
""", ['Name a famous boxer or MMA fighter'], SP)
simple('royal', """
Queen Elizabeth II|queen elizabeth|elizabeth
King Charles III|charles|prince charles|king charles
Princess Diana|diana
Prince William|william
Prince Harry|harry
Kate Middleton|kate|catherine|princess kate|princess of wales
Meghan Markle|meghan
Prince Philip|philip
Prince George|george
Princess Charlotte|charlotte
Prince Louis|louis
Camilla|queen camilla
Prince Andrew|andrew
Princess Anne|anne
Queen Victoria|victoria
King Henry VIII|henry viii|henry the eighth|henry 8
Prince Edward|edward
The Queen Mother|queen mother
Princess Margaret|margaret
Archie|prince archie
Lilibet|princess lilibet
King George VI|george vi
Edward VIII|king edward viii
Queen Elizabeth I|elizabeth i
Princess Beatrice|beatrice
Princess Eugenie|eugenie
Sarah Ferguson|fergie|duchess of york
Sophie|duchess of edinburgh|sophie wessex
Zara Tindall|zara phillips|zara
Mike Tindall
Peter Phillips
King George III|george iii
Mary, Queen of Scots|mary queen of scots
Anne Boleyn
King Richard III|richard iii
William the Conqueror
King John
King James I|king james
King Charles I|charles i
King Charles II|charles ii
King George V|george v
King Edward VII|edward vii
Prince Albert|albert
Richard the Lionheart|richard i
King Arthur
Lady Louise
Queen Anne
Bloody Mary|mary i|queen mary i
Catherine of Aragon
Jane Seymour
King Alfred|alfred the great
King Henry V|henry v
""", ['Name a member of the British royal family (past or present)'], HIST if 'HIST' in globals() else MIX)
simple('director', """
Steven Spielberg|spielberg
Martin Scorsese|scorsese
Quentin Tarantino|tarantino
Christopher Nolan|nolan
James Cameron|cameron
Alfred Hitchcock|hitchcock
Stanley Kubrick|kubrick
George Lucas|lucas
Tim Burton|burton
Francis Ford Coppola|coppola
Clint Eastwood|eastwood
Ridley Scott
Peter Jackson
Wes Anderson
Greta Gerwig|gerwig
Jordan Peele|peele
Spike Lee
Ron Howard
David Fincher|fincher
Michael Bay
J.J. Abrams|jj abrams
Robert Zemeckis|zemeckis
Guillermo del Toro|del toro
Denis Villeneuve|villeneuve
The Coen brothers|coen brothers|joel coen|ethan coen
Woody Allen
Mel Brooks
John Hughes
Rob Reiner
Judd Apatow|apatow
M. Night Shyamalan|shyamalan
Zack Snyder|snyder
Guy Ritchie
Baz Luhrmann|luhrmann
Ang Lee
Bong Joon-ho|bong joon ho
Sofia Coppola
Kathryn Bigelow|bigelow
Paul Thomas Anderson|pta
Oliver Stone
Brian De Palma|de palma
Sam Raimi|raimi
John Carpenter
Wes Craven
Tyler Perry
Taika Waititi|waititi
Ryan Coogler|coogler
Damien Chazelle|chazelle
Adam McKay
Todd Phillips
James Gunn
The Russo brothers|russo brothers
Jon Favreau|favreau
Kevin Smith
Richard Linklater|linklater
Darren Aronofsky|aronofsky
David Lynch
Terrence Malick|malick
Orson Welles|welles
Billy Wilder
Frank Capra|capra
John Ford
Cecil B. DeMille|demille
Charlie Chaplin|chaplin
Akira Kurosawa|kurosawa
Spike Jonze
Mel Gibson
Ben Affleck
Kevin Costner
Sylvester Stallone
Barry Jenkins
Ava DuVernay|duvernay
Chloe Zhao
Patty Jenkins
Nancy Meyers
Nora Ephron
Penny Marshall
Garry Marshall
Chris Columbus
Gore Verbinski
Peter Farrelly|farrelly brothers
Edgar Wright
Danny Boyle
Sam Mendes
Alfonso Cuaron|cuaron
Alejandro Inarritu|inarritu
Pedro Almodovar|almodovar
Roman Polanski
Milos Forman
Sidney Lumet|lumet
Mike Nichols
Robert Altman|altman
William Friedkin|friedkin
George Miller
Ivan Reitman
Harold Ramis
John Landis
Joe Dante
Tony Scott
Michael Mann
Steven Soderbergh|soderbergh
Gus Van Sant
Jim Jarmusch
Rian Johnson
Matt Reeves
Yorgos Lanthimos|lanthimos
Ari Aster
Robert Eggers
The Wachowskis|wachowskis|wachowski
John Woo
George Romero|romero
Walt Disney
""", ['Name a famous movie director'], TV_)
