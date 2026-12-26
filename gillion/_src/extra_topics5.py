# Final assembly: the daily bank.
# Each mode has 8 lanes. A round takes one question from each lane, so every round has the same spread of subjects.
# Every slot is one subject (one list of answers), used once per cycle. A slot may hold several questions about its
# subject; a later cycle asks the next one. No list of answers appears in more than one slot anywhere in the game.
QI = {}
for _i, _p in enumerate(PROMPTS):
    QI.setdefault((_p['m'], _p['q']), _i)
def slot(mode, item):
    qs_ = [item] if isinstance(item, str) else list(item)
    out = []
    for q in qs_:
        assert (mode, q) in QI, 'missing prompt: ' + q
        out.append(QI[(mode, q)])
    assert len(out) == len(set(out))
    return out
def fam(prefix, order=None):
    """All Closest questions whose text starts with prefix (in build order), optionally starting with the given ones."""
    qs_ = [p['q'] for p in PROMPTS if p['m'] == 'c' and p['q'].startswith(prefix)]
    assert qs_, prefix
    head = [q for q in (order or []) if q in qs_]
    assert len(head) == len(order or []), (prefix, order)
    return head + [q for q in qs_ if q not in head]

RARE_LANES = [
 # screen characters and legends
 ['Name a character from Game of Thrones', 'Name a character from Stranger Things', 'Name a character from Seinfeld', 'Name a character from Parks and Recreation',
  'Name a DC Comics hero', 'Name a famous horror movie villain or monster', 'Name a mythical creature', 'Name a Looney Tunes character', 'Name a character from the Shrek movies',
  'Name a character from The Office (US)', 'Name a character from Friends', 'Name a character from Harry Potter', 'Name a character from The Simpsons', 'Name a Star Wars character',
  'Name a character from SpongeBob SquarePants', 'Name a member of the Fellowship of the Ring', 'Name a Disney princess (Elsa and Anna count)', 'Name a Greek god or goddess (Titans count)'],
 # food and drink
 ['Name a kind of cookie', 'Name a Mexican food', 'Name a Thanksgiving food', 'Name a coffee drink', 'Name a dish from a Chinese takeout menu', 'Name a kind of nut', 'Name a cocktail',
  'Name a kind of bread', 'Name a cut of beef or steak',
  'Name a fruit', 'Name a type of cheese', 'Name a type of pasta', 'Name a vegetable', 'Name a pizza topping', 'Name a kind of sandwich', 'Name an ice cream flavor', 'Name an herb or spice', 'Name a kind of soup'],
 # places and travel
 ['Name a river', 'Name an island', 'Name a famous lake', 'Name a currency (the money used in some country)', 'Name an ocean or a sea', 'Name a desert',
  'Name a borough or neighborhood in New York City', 'Name a famous street or road (real or fictional)', 'Name a theme park or amusement park',
  'Name a Canadian province or territory', 'Name a major airport (the name, city or code)', 'Name a landform (a natural feature like a valley)', 'Name a ski resort',
  'Name a national capital city in Europe', 'Name a city or town in Virginia', 'Name a US national park', 'Name a language', 'Name an airline'],
 # famous people
 ['Name a rapper', 'Name a country music artist', 'Name a rock band', 'Name a famous composer', 'Name a famous painter', 'Name a pro wrestler (WWE, WCW or AEW)',
  'Name a TV talk show host (daytime or late night)', 'Name a Saturday Night Live cast member (past or present)', 'Name a famous scientist or inventor',
  'Name an actor who has played James Bond or Batman in a movie', 'Name a famous comedian', 'Name a celebrity chef or TV cook', 'Name a famous author or poet', 'Name a famous tennis player',
  'Name a famous boxer or MMA fighter', 'Name a member of the British royal family (past or present)', 'Name a famous movie director', 'Name a member of NSYNC or the Backstreet Boys'],
 # sports, games and play
 ['Name a position on a football team', 'Name a sport in the Winter Olympics', 'Name a toy or gadget that was big in the 1990s', 'Name a character from the Super Mario games',
  'Name one of the original 151 Pokemon', 'Name an exercise you would do at the gym (strength or bodyweight)', 'Name a martial art or combat sport',
  "Name a playground game or kids' party game", 'Name a party game or drinking game for adults',
  'Name a ride or game at a carnival or county fair', 'Name a golf term (a shot, a score, a club or part of the course)', 'Name a college football bowl game', 'Name a type of pitch in baseball',
  'Name an NBA team', 'Name a school in the ACC', 'Name a poker hand', 'Name a suspect, weapon or room from the board game Clue', 'Name a dance or dance style'],
 # titles: movies, shows, books, songs
 ['Name a movie starring Tom Hanks (voice roles count)', 'Name a reality TV show', 'Name a TV game show', 'Name a Broadway musical', 'Name a picture book for young kids',
  'Name a novel or play that gets assigned in school (no Shakespeare)', 'Name a song by the Beatles', 'Name a podcast', 'Name a sports movie',
  'Name a nursery rhyme or song for little kids', 'Name a newspaper comic strip', 'Name a TV show for toddlers and preschoolers', 'Name a ride or attraction at a Disney park', 'Name a romantic comedy',
  'Name a Pixar movie', 'Name a play by Shakespeare', 'Name a Christmas movie', 'Name a Nickelodeon show from the 1990s or 2000s'],
 # brands and things you buy
 ['Name a grocery store chain', 'Name a store or stand you would find in a shopping mall', 'Name a brand of chips or crunchy snacks', 'Name a magazine', 'Name a TV channel or network',
  'Name a product made by Apple', 'Name a car model (the model, not the brand)', 'Name a brand of beer', 'Name a sportswear or athletic shoe brand',
  'Name a hotel chain or hotel brand', 'Name a makeup, skincare or grooming brand', 'Name a brand of cleaning or laundry product', 'Name a luxury or designer brand', 'Name an insurance company',
  'Name a candy or candy bar', 'Name a fast food chain', 'Name a soda', 'Name a breakfast cereal'],
 # nature and everyday things
 ['Name a piece of furniture', 'Name a font', 'Name a school supply', 'Name a type of weather', 'Name a breed or type of cat', 'Name a programming language',
  'Name a US federal agency, department or military branch', 'Name a kitchen utensil or hand tool (nothing you plug in)', 'Name an item of clothing',
  'Name a bird', 'Name an insect', 'Name an animal that lives in the ocean', 'Name a dinosaur (famous prehistoric reptiles count)', 'Name a gemstone', 'Name a color', 'Name a flower',
  'Name a kind of tree', "Name something you'd find in a toolbox"],
]
_RM = 'Name a major US city about %s miles from Richmond, Virginia, in a straight line (closest wins)'
_C30 = 'Name one of the 30 biggest US cities with a population closest to %s (city limits, 2020 Census)'
CLOSE_LANES = [
 # geography
 [["Name a big US city whose original area code is closest to 500", _RM % '500', 'Name a major US city that sits closest to 40 degrees north latitude', _RM % '1,000',
   'Name a major US city that sits closest to 100 degrees west longitude', _C30 % '1 million', _RM % '250', _C30 % '2.5 million', _RM % '2,000', _C30 % '700,000'],
  ['Name the US state that comes closest to 25th in alphabetical order', 'Name a US state with electoral votes closest to 10', 'Name a US state with a population closest to 6 million',
   'Name a US state with an area closest to 55,000 square miles', "Name a US state whose name has closest to 13 letters (spaces don't count)", 'Name a US state with electoral votes closest to 20',
   'Name a US state with a population closest to 3 million', 'Name a US state with an area closest to 100,000 square miles', 'Name a US state with electoral votes closest to 5',
   'Name a US state with a population closest to 13 million', 'Name a US state with an area closest to 25,000 square miles', 'Name a US state with electoral votes closest to 15'],
  ['Name a country that shares a land border with closest to 7 other countries', 'Name a country with a population closest to 50 million',
   "Name a country whose name has closest to 15 letters (spaces don't count)", 'Name a country with an area closest to 500,000 km² (about California plus Maine)',
   'Name a country with a population closest to 10 million', 'Name a country with an area closest to 100,000 km² (about Virginia)', 'Name a country with a population closest to 100 million',
   'Name a country with a population closest to 5 million', 'Name a country with an area closest to 1 million km²', 'Name a country with a population closest to 20 million',
   'Name a country with an area closest to 250,000 km² (about Oregon)', 'Name a country with a population closest to 30 million'],
  ['Name the continent with a land area closest to 20 million km²', 'Name the continent with a population closest to 1 billion people',
   'Name the continent with a land area closest to 40 million km²', 'Name the continent with a population closest to 50 million people'],
  fam('Name a famous mountain about', ['Name a famous mountain about 14,000 feet high (closest wins)', 'Name a famous mountain about 20,000 feet high (closest wins)']),
  fam('Name a famous landmark or building about', ['Name a famous landmark or building about 600 feet tall (closest wins)', 'Name a famous landmark or building about 300 feet tall (closest wins)',
                                                  'Name a famous landmark or building about 1,500 feet tall (closest wins)'])],
 # sports
 [fam('Name a pro league or series whose regular season'), fam('Name the UFC weight class'), fam('Name a standard running race distance'),
  fam('Name a famous athlete whose jersey number', ['Name a famous athlete whose jersey number is closest to 50', 'Name a famous athlete whose jersey number is closest to 20',
                                                   'Name a famous athlete whose jersey number is closest to 75']),
  ['Name an NFL team with closest to 3 Super Bowl wins (through the February 2025 game)', 'Name an NFL team with closest to 5 Super Bowl wins (through the February 2025 game)'],
  ['Name a team sport with closest to 8 players per side in play at once', 'Name a sport whose regulation game clock is closest to 45 minutes',
   'Name a team sport with closest to 3 players per side in play at once', 'Name a team sport with closest to 13 players per side in play at once']],
 # one "what year" question per round, each on a different subject
 [fam('Name a famous event in history'), fam('Name a video game console'),
  fam('Name a city that hosted a Summer Olympics', ['Name a city that hosted a Summer Olympics closest to 1970', 'Name a city that hosted a Summer Olympics closest to 1930',
                                                   'Name a city that hosted a Summer Olympics closest to 1990']),
  fam('Name a tech company or app founded', ['Name a tech company or app founded closest to 2004', 'Name a tech company or app founded closest to 1996']),
  fam('Name a war the United States was part of', ['Name a war the United States was part of that ended closest to 1900', 'Name a war the United States was part of that ended closest to 1930']),
  fam('Name a Taylor Swift studio album', ['Name a Taylor Swift studio album first released closest to 2015', 'Name a Taylor Swift studio album first released closest to 2011'])],
 # science and nature
 [fam('Name an animal whose pregnancy'), fam('Name something the adult human body'), fam('Name a unit of length'),
  fam('Name the chemical element with an atomic number', ['Name the chemical element with an atomic number closest to 79', 'Name the chemical element with an atomic number closest to 26',
                                                         'Name the chemical element with an atomic number closest to 47']) + ['Name a chemical element whose name has closest to 13 letters'],
  ['Name the planet with closest to 20 known moons', 'Name the planet whose trip around the Sun takes closest to 20 Earth years',
   'Name the planet with a diameter closest to 6,000 km (Earth is about 12,700 km)', 'Name the planet whose trip around the Sun takes closest to 2 Earth years',
   'Name the planet that sits closest to 10 times as far from the Sun as Earth does', 'Name the planet with a diameter closest to 50,000 km (Earth is about 12,700 km)',
   'Name the planet whose trip around the Sun takes closest to 100 Earth years', 'Name the planet that sits closest to half as far from the Sun as Earth does'],
  ['Name a flat shape with closest to 7 sides']],
 # pop culture and games
 [fam('Name a game with a number of pieces'), fam('Name a famous movie with a running time'), fam('Name a well-known song with a number in its title'),
  fam('Name a classic Monopoly property', ['Name a classic Monopoly property with a price closest to $230', 'Name a classic Monopoly property with a price closest to $130',
                                          'Name a classic Monopoly property with a price closest to $340']),
  fam('Name a letter whose Scrabble tile', ['Name a letter whose Scrabble tile is worth closest to 5 points']),
  fam('Name a finished hit TV show that ran', ['Name a finished hit TV show that ran for closest to 7 seasons'])],
 # dates and milestones
 [fam('Name something with a well-known minimum age'), fam('Name the gift from "The Twelve Days of Christmas"'), fam('Name the traditional wedding anniversary gift'),
  fam('Name a holiday or occasion that falls', ['Name a holiday or occasion that falls closest to June 1 (2026 dates)']),
  fam('Name the zodiac sign whose season starts'),
  fam('Name the US president closest to number', ['Name the US president closest to number 20 in order (Washington is 1)', 'Name the US president closest to number 5 in order (Washington is 1)',
                                                 'Name the US president closest to number 35 in order (Washington is 1)']) + ['Name a US president whose last name has closest to 10 letters']],
 # money, words and everyday numbers
 [fam('Name a kind of alcohol or liquor'), fam('Name a US coin or bill'), fam('Name a word that stands for an exact number'), fam('Name the Roman numeral letter'),
  fam('Name a test or game where the highest possible score'), fam('Name a string instrument')],
 # mixed bag
 [fam('Name a pepper or hot sauce'), fam('Name a drink container or cup size'), fam('Name a scoring play in any sport'), fam('Name something in American government'),
  fam('Name the Greek letter that comes closest'), fam('Name something with a well-known temperature')],
]
LANES = {'r': [[slot('r', q) for q in lane] for lane in RARE_LANES], 'c': [[slot('c', q) for q in lane] for lane in CLOSE_LANES]}
PER_DAY = {'r': 9, 'c': 3}
for _m in 'rc':
    _n = len(LANES[_m][0])
    assert len(LANES[_m]) == 8 and all(len(l) == _n for l in LANES[_m]), [len(l) for l in LANES[_m]]
    assert _n % PER_DAY[_m] == 0 and _n >= 2 * PER_DAY[_m]
# The rule itself, checked by the build: no question in two slots, and no list of answers in two slots, across both modes.
_seenq, _owner = set(), {}
for _m in 'rc':
    for _li, _lane in enumerate(LANES[_m]):
        for _si, _sl in enumerate(_lane):
            for _pi in _sl:
                assert _pi not in _seenq, 'question in two slots: ' + PROMPTS[_pi]['q']
                _seenq.add(_pi)
                _o = _owner.setdefault(PROMPTS[_pi]['ds'], (_m, _li, _si))
                assert _o == (_m, _li, _si), 'answer list used by two slots: ' + PROMPTS[_pi]['ds'] + ' / ' + PROMPTS[_pi]['q']
print('bank: rare', len(LANES['r'][0]), 'rounds per cycle, closest', len(LANES['c'][0]), '| questions', len(_seenq), '| per day', PER_DAY, file=sys.stderr)
