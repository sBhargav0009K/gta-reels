"""Reel specs for the v2 full-bleed engine (fb.py).
Each line = one voiced sentence = one scene (cut on every line).
  say: spoken text   key: word highlighted yellow in captions
  img: official screenshot name   fx/fy: crop position (0..1)   move: in|out|l|r
  big: show as huge on-screen text instead of captions (hook + CTA)   tag: fact chip on the scene
status chip rules: "CONFIRMED BY ROCKSTAR" only with a Rockstar source; "REPORTED IN PREVIEWS" for
press preview reports; "UNTESTED · TEST IT" when we have no source and the reel is an experiment.
Fact check 25 Nov 2026: see REEL_LOG.md."""

REELS = {
    "4A": dict(
        slug="steal_their_shades", status="REPORTED IN PREVIEWS", bpm=104,
        lines=[
            dict(say="If their sunglasses fall off, they're yours.", big="Their shades fall off? They're yours.", img="Vice_City_24", fx=0.42),
            dict(say="That's what GTA 6 previews showed.", key="previews", img="Vice_City_03", fx=0.5, tag="REPORTED IN PREVIEWS"),
            dict(say="A scuffle knocks the glasses off.", key="scuffle", img="Vice_City_09", fx=0.6),
            dict(say="You pick them up,", key="pick", img="Vice_City_22", fx=0.3, move="r"),
            dict(say="and they go straight on your face.", key="face", img="Vice_City_24", fx=0.5, move="in"),
            dict(say="Hats? Bags? Nobody's tested it all yet.", key="tested", img="Vice_City_08", fx=0.5),
            dict(say="Send this to the friend who loots everything.", big="Send this to\nthe friend who\nloots everything", img="Vice_City_01", fx=0.5, big_cols=[(255, 255, 255), (255, 214, 60)]),
        ]),
    "5A": dict(
        slug="scuba_diving", status="CONFIRMED BY ROCKSTAR", bpm=92, mood="chill",
        lines=[
            dict(say="GTA 6's ocean is not empty.", big="GTA 6's ocean\nis NOT empty", img="Leonida_Keys_04", fx=0.5),
            dict(say="Scuba diving is a real activity.", key="Scuba", img="Leonida_Keys_01", fx=0.45, tag="CONFIRMED BY ROCKSTAR"),
            dict(say="Head to the coast and gear up,", key="gear", img="Leonida_Keys_05", fx=0.55),
            dict(say="then drop below the surface.", key="below", img="Leonida_Keys_07", fx=0.35),
            dict(say="The trailer showed manta rays and dolphins.", key="manta", img="Leonida_Keys_04", fx=0.2, move="r"),
            dict(say="Save this for your next chill session.", big="Save this for\nyour next\nchill session", img="Leonida_Keys_06", fx=0.25),
        ]),
    "5C": dict(
        slug="date_night", status="REPORTED IN PREVIEWS", bpm=96, mood="chill",
        lines=[
            dict(say="A date in GTA 6 can change your story.", big="A date can\nchange your\nstory", img="Jason_and_Lucia_16", fx=0.45),
            dict(say="Invite Jason or Lucia to tag along.", key="tag", img="Vice_City_02", fx=0.62),
            dict(say="Go shopping, hit the gym, or just explore.", key="explore", img="Vice_City_26", fx=0.5),
            dict(say="You can even hold hands.", key="hands", img="Vice_City_11", fx=0.35),
            dict(say="Previews say time together changes how the story plays out.", key="story", img="Vice_City_27", fx=0.5, tag="REPORTED IN PREVIEWS"),
            dict(say="Tag who you'd take to Vice City.", big="Tag who you'd\ntake to\nVice City", img="Vice_City_01", fx=0.5),
        ]),
    "6B": dict(
        slug="does_it_remember_rain", status="UNTESTED · TEST IT", bpm=100,
        lines=[
            dict(say="Does GTA 6 remember the rain?", big="Does GTA 6\nremember\nthe rain?", img="Vice_City_17", fx=0.5),
            dict(say="Next storm, don't hide inside.", key="storm", img="Ambrosia_02", fx=0.5),
            dict(say="The moment it stops, go straight out.", key="stops,", img="Vice_City_22", fx=0.55),
            dict(say="Check the roads. Do the puddles stay, or vanish?", key="puddles", img="Vice_City_09", fx=0.45, tag="UNTESTED · TEST IT"),
            dict(say="At night, look for city lights in the water.", key="lights", img="Vice_City_27", fx=0.5),
            dict(say="Test it, and tell me what you find.", big="Test it.\nTell me what\nyou find.", img="Vice_City_11", fx=0.4),
        ]),
    "7A": dict(
        slug="fishing", status="CONFIRMED BY ROCKSTAR", bpm=92, mood="chill",
        lines=[
            dict(say="No cops. No chaos. Just fishing.", big="No cops.\nNo chaos.\nJust fishing.", img="Jason_Duval_03", fx=0.3),
            dict(say="Rockstar's trailer showed fishing off a boat.", key="boat.", img="Vice_City_15", fx=0.5, tag="CONFIRMED BY ROCKSTAR"),
            dict(say="Try a pier, the swamp, or open water.", key="swamp,", img="Grassrivers_04", fx=0.45),
            dict(say="Cast. Wait for the bite. Reel it in.", key="bite.", img="Mount_Kalaga_National_Park_06", fx=0.45),
            dict(say="Then see what bites in each spot.", key="each", img="Leonida_Keys_01", fx=0.5),
            dict(say="Send this to the friend who needs a break.", big="Send this to\nthe friend who\nneeds a break", img="Port_Gellhorn_06", fx=0.5),
        ]),
    "7C": dict(
        slug="base_jump", status="CONFIRMED BY ROCKSTAR", bpm=108,
        lines=[
            dict(say="Step off a Vice City skyscraper.", big="Step off a\nVice City\nskyscraper", img="Vice_City_10", fx=0.3),
            dict(say="Base jumping is back in GTA 6.", key="back", img="Vice_City_17", fx=0.5, tag="CONFIRMED BY ROCKSTAR"),
            dict(say="Climb a tower at golden hour.", key="golden", img="Vice_City_11", fx=0.25),
            dict(say="Step off. Free fall. Pull the chute.", key="chute.", img="Mount_Kalaga_National_Park_02", fx=0.45),
            dict(say="Steer for the beach and land it.", key="beach", img="Vice_City_26", fx=0.5),
            dict(say="Send this to the friend who'd jump first.", big="Send this to\nthe friend who'd\njump first", img="Vice_City_27", fx=0.5),
        ]),
}

# ---- Batch 2 (Days 3-5), fact-checked 25 Nov 2026; see REEL_LOG.md "Fact check batch 2" ----
REELS.update({
    "2A": dict(
        slug="paint_the_bedroom", status="FOUND BY PLAYERS", bpm=96, mood="chill",
        lines=[
            dict(say="Do this before you pick up Lucia in GTA 6.", big="Do this before\nyou pick up\nLucia", img="Leonida_Keys_01", fx=0.35),
            dict(say="Jason's house in Key Lento has repair projects.", key="projects.", img="Leonida_Keys_02", fx=0.45, tag="FOUND BY PLAYERS"),
            dict(say="One of them is the bedroom wall.", key="bedroom", img="Grassrivers_02", fx=0.5),
            dict(say="Hang the drywall, pick a colour, and roll the paint on yourself.", key="colour,", img="Leonida_Keys_03", fx=0.15, move="r"),
            dict(say="Guides say it gives your relationship a small boost.", key="boost.", img="Port_Gellhorn_06", fx=0.5),
            dict(say="Save this before it's too late.", big="Save this\nbefore it's\ntoo late", img="Vice_City_15", fx=0.5),
        ]),
    "1B": dict(
        slug="lucky_dog_rescue", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="Stranded at sea in GTA 6? Wait for this dog.", big="Stranded at sea?\nWait for\nthis dog", img="Leonida_Keys_01", fx=0.6),
            dict(say="Take a boat out into Gambit Bay, near Key Lento.", key="Gambit", img="Leonida_Keys_05", fx=0.5),
            dict(say="Jump in, swim away, and wait a few minutes.", key="wait", img="Leonida_Keys_01", fx=0.2, move="r"),
            dict(say="Players say a dog on a jet ski comes to rescue you.", key="dog", img="Leonida_Keys_05", fx=0.15, tag="FOUND BY PLAYERS"),
            dict(say="He takes you to an island and digs up cash.", key="cash", img="Leonida_Keys_06", fx=0.2),
            dict(say="Send this to the friend who'd wait all day.", big="Send this to\nthe friend who'd\nwait all day", img="Vice_City_15", fx=0.5),
        ]),
    "4C": dict(
        slug="joystation_console", status="CONFIRMED BY ROCKSTAR", bpm=108,
        lines=[
            dict(say="GTA 6 has video games inside the video game.", big="Video games\ninside\nGTA 6", img="Vice_City_13", fx=0.5),
            dict(say="Turn on the JoyStation at Jason's place.", key="JoyStation.", img="Grassrivers_02", fx=0.6),
            dict(say="Rockstar says an in-house team made these games.", key="team", img="Vice_City_13", fx=0.2, move="r", tag="CONFIRMED BY ROCKSTAR"),
            dict(say="Time Jackers is a twin-stick shooter.", key="Jackers", img="Vice_City_08", fx=0.5),
            dict(say="And Street Trash 3 is all about zombies.", key="zombies.", img="Port_Gellhorn_01", fx=0.5),
            dict(say="Send this to your gaming buddy.", big="Send this to\nyour gaming\nbuddy", img="Vice_City_27", fx=0.5),
        ]),
    "1A": dict(
        slug="cops_want_your_shirt", status="REPORTED IN PREVIEWS", bpm=108,
        lines=[
            dict(say="In GTA 6, the cops are looking for your shirt.", big="The cops are\nlooking for\nyour shirt", img="Vice_City_17", fx=0.5),
            dict(say="Wanted levels now come with Heat clues.", key="Heat", img="Vice_City_17", fx=0.15, move="r", tag="REPORTED IN PREVIEWS"),
            dict(say="Cameras, your face, your car, and your clothes.", key="clothes.", img="Vice_City_09", fx=0.5),
            dict(say="Change your outfit, and that clue drops off.", key="outfit,", img="Boobie_Ike_01", fx=0.62),
            dict(say="Ditch the car too, and walk away calm.", key="calm.", img="Vice_City_22", fx=0.5),
            dict(say="Send this to your getaway driver.", big="Send this to\nyour getaway\ndriver", img="Vice_City_10", fx=0.4),
        ]),
    "6A": dict(
        slug="not_bigfoot_skunkape", status="FOUND BY PLAYERS", bpm=92, mood="chill",
        lines=[
            dict(say="That's not Bigfoot in GTA 6.", big="That's NOT\nBigfoot", img="Grassrivers_08", fx=0.5),
            dict(say="Locals call it the Skunkape.", key="Skunkape.", img="Grassrivers_04", fx=0.5, tag="FOUND BY PLAYERS"),
            dict(say="It's a questline you can only start as Jason, at night.", key="night.", img="Grassrivers_03", fx=0.5),
            dict(say="Look for the posters around Key Lento.", key="posters", img="Leonida_Keys_02", fx=0.3),
            dict(say="Days later, an expert called Kirk gets in touch.", key="Kirk", img="Grassrivers_07", fx=0.6),
            dict(say="Send this to the friend who believes.", big="Send this to\nthe friend\nwho believes", img="Grassrivers_08", fx=0.2),
        ]),
    "2C": dict(
        slug="literal_easter_egg", status="FOUND BY PLAYERS", bpm=100,
        lines=[
            dict(say="Rockstar hid a literal Easter egg in GTA 6.", big="A LITERAL\nEaster egg", img="Ambrosia_04", fx=0.5),
            dict(say="A player climbed a tower for about seven minutes.", key="seven", img="Ambrosia_04", fx=0.2, move="r", tag="FOUND BY PLAYERS"),
            dict(say="At the top, a nest of brightly coloured eggs.", key="eggs.", img="Port_Gellhorn_06", fx=0.5),
            dict(say="Throw one, and a cutscene shows it hitting a car windscreen.", key="windscreen.", img="Vice_City_09", fx=0.5),
            dict(say="The exact tower isn't confirmed yet.", key="tower", img="Mount_Kalaga_National_Park_04", fx=0.5),
            dict(say="Find it first? Tell me where.", big="Find it first?\nTell me where", img="Ambrosia_04", fx=0.8),
        ]),
    "1C": dict(
        slug="pet_the_bodega_cats", status="FOUND BY PLAYERS", bpm=96, mood="chill",
        lines=[
            dict(say="Yes, you can pet the cats in GTA 6.", big="Yes, you can\npet the cats", img="Vice_City_22", fx=0.6),
            dict(say="Rockstar's trailer showed a bodega cat on an ATM.", key="ATM.", img="Vice_City_22", fx=0.2, move="r", tag="CONFIRMED BY ROCKSTAR"),
            dict(say="Players found you can walk up and give them a pet.", key="pet.", img="Vice_City_03", fx=0.5),
            dict(say="Not all of them are friendly, though.", key="friendly,", img="Port_Gellhorn_01", fx=0.5),
            dict(say="Make it your mission to pet every cat in Leonida.", key="every", img="Vice_City_09", fx=0.4),
            dict(say="Send this to the friend with five cats.", big="Send this to\nthe friend with\nfive cats", img="Vice_City_27", fx=0.5),
        ]),
    "6C": dict(
        slug="casinos_you_cant_enter", status="CONFIRMED BY ROCKSTAR", bpm=104,
        lines=[
            dict(say="GTA 6 has casinos you can't walk into.", big="Casinos you\ncan't walk into", img="Vice_City_27", fx=0.5),
            dict(say="A reporter counted at least two big ones.", key="two", img="Vice_City_11", fx=0.3),
            dict(say="Go see them at night. They're lit up like crazy.", key="night.", img="Vice_City_08", fx=0.5),
            dict(say="So why are the doors shut?", key="shut?", img="Vice_City_10", fx=0.6),
            dict(say="Rockstar says gambling didn't fit Jason and Lucia's story.", key="story.", img="Jason_and_Lucia_16", fx=0.45, tag="CONFIRMED BY ROCKSTAR"),
            dict(say="What should be inside? Tell me.", big="What should be\ninside?\nTell me", img="Vice_City_11", fx=0.6),
        ]),
    "2B": dict(
        slug="cat_in_the_back_seat", status="FOUND BY PLAYERS", bpm=108,
        lines=[
            dict(say="In GTA 6, check the back seat before you steal a car.", big="Check the\nback seat\nfirst", img="Port_Gellhorn_01", fx=0.5),
            dict(say="Players found parked cars with a cat inside.", key="cat", img="Vice_City_09", fx=0.6, tag="FOUND BY PLAYERS"),
            dict(say="Take the car anyway,", key="anyway,", img="Vice_City_22", fx=0.5),
            dict(say="and the cat jumps you mid drive.", key="jumps", img="Ambrosia_05", fx=0.5),
            dict(say="Clips show it throwing paws at Jason.", key="paws", img="Vice_City_09", fx=0.15, move="r"),
            dict(say="Send this to the friend who'd lose to the cat.", big="Send this to\nthe friend who'd\nlose to the cat", img="Vice_City_27", fx=0.3),
        ]),
})

# ---- Animal week (8A-8E), fact-checked 28 Nov 2026 ----
# Sources: GTA Culture animals guide (updated 26 Nov 2026), Output Lag "All 255 entries" (updated 26 Nov 2026),
# Red Bull wildlife (20 Oct 2026). Single-source items are worded "guides say" / "players say".
# Follows REEL_LOG rules: 2-line hook, no screenshot used twice in a reel.
REELS.update({
    "8A": dict(
        slug="log_all_255_animals", status="FOUND BY PLAYERS", bpm=100,
        lines=[
            dict(say="Can you log all 255 animals in GTA 6?", big="255 animals.\nLog them all?", img="Leonida_Keys_06", fx=0.5),
            dict(say="Pause, then Progress, then Animals.", key="Animals.", img="Mount_Kalaga_National_Park_05", fx=0.72, tag="FOUND BY PLAYERS"),
            dict(say="Equip your binoculars and zoom in.", key="binoculars", img="Grassrivers_07", fx=0.5),
            dict(say="When Study pops up, hold R1 to log it.", key="Study", img="Leonida_Keys_04", fx=0.5),
            dict(say="Birds, fish, gators, even every dog breed.", key="gators,", img="Grassrivers_01", fx=0.35),
            dict(say="How many have you logged? Tell me.", big="How many have\nyou logged?", img="Leonida_Keys_07", fx=0.5),
        ]),
    "8B": dict(
        slug="it_counts_every_pet", status="FOUND BY PLAYERS", bpm=96, mood="chill",
        lines=[
            dict(say="GTA 6 counts every dog you pet.", big="It counts\nevery dog pet", img="Vice_City_19", fx=0.25),
            dict(say="Walk up to a dog and you get a choice.", key="choice.", img="Vice_City_22", fx=0.5, tag="FOUND BY PLAYERS"),
            dict(say="Pet it, scold it, or study it.", key="scold", img="Leonida_Keys_02", fx=0.45),
            dict(say="The animal log keeps score of every pet, feed and scold.", key="score", img="Vice_City_05", fx=0.5),
            dict(say="Send this to the friend who pets every dog.", big="Send this to\nthe dog petter", img="Vice_City_26", fx=0.5),
        ]),
    "8C": dict(
        slug="dont_fight_a_gator", status="FOUND BY PLAYERS", bpm=108,
        lines=[
            dict(say="Don't pick a fight with a GTA 6 gator.", big="Don't fight\nthis gator", img="Grassrivers_08", fx=0.5),
            dict(say="In the swamps, the alligators fight back.", key="back.", img="Grassrivers_01", fx=0.3, tag="FOUND BY PLAYERS"),
            dict(say="One reviewer emptied a gun into one.", key="emptied", img="Grassrivers_04", fx=0.5),
            dict(say="Ran out of ammo on the next, and got eaten.", key="eaten.", img="Grassrivers_06", fx=0.5),
            dict(say="Guides list a challenge to take down three wild gators.", key="three", img="Grassrivers_03", fx=0.5),
            dict(say="Send this to the friend who'd try anyway.", big="Send this to\nthe one who'd try", img="Grassrivers_05", fx=0.5),
        ]),
    "8D": dict(
        slug="one_clean_shot", status="FOUND BY PLAYERS", bpm=96, mood="chill",
        lines=[
            dict(say="In GTA 6 hunting, it's one shot, or it's worthless.", big="One shot.\nOr worthless.", img="Mount_Kalaga_National_Park_05", fx=0.72),
            dict(say="Jason's army buddy Bret runs hunts near Mount Kalaga.", key="Bret", img="Mount_Kalaga_National_Park_03", fx=0.45, tag="FOUND BY PLAYERS"),
            dict(say="One clean shot. Head or heart.", key="clean", img="Mount_Kalaga_National_Park_04", fx=0.5),
            dict(say="A clean kill stays pristine, and sells for more.", key="pristine,", img="Jason_and_Lucia_16", fx=0.5),
            dict(say="Hunting won't go on your record. Hurting pets will.", key="pets", img="Vice_City_19", fx=0.3),
            dict(say="Send this to your hunting buddy.", big="Send this to\nyour hunting buddy", img="Mount_Kalaga_National_Park_02", fx=0.5),
        ]),
    "8E": dict(
        slug="out_fish_cal", status="FOUND BY PLAYERS", bpm=92, mood="chill",
        lines=[
            dict(say="Think you can out-fish Cal in GTA 6?", big="Can you\nout-fish Cal?", img="Jason_Duval_03", fx=0.4),
            dict(say="After Feng Shui, Cal texts you a fishing spot.", key="Cal", img="Leonida_Keys_01", fx=0.5, tag="FOUND BY PLAYERS"),
            dict(say="Beat him, and guides say you unlock a trophy.", key="trophy.", img="Leonida_Keys_05", fx=0.5),
            dict(say="There are 35 fish to catch, and bait matters.", key="bait", img="Leonida_Keys_04", fx=0.4),
            dict(say="Catch 100, and players say you unlock a fisheye filter.", key="fisheye", img="Leonida_Keys_07", fx=0.5),
            dict(say="Send this to the friend you'd out-fish.", big="Send this to\nyour fishing rival", img="Port_Gellhorn_06", fx=0.5),
        ]),
})

# ---- 9A stealth base infiltration, fact-checked 29 Nov 2026 ----
# Viral clip: @noraneko_0826 on X, 27 Nov 2026 (not reused; idea only). Location: Mile Zero Air Station,
# Goose Key (MotorBiscuit/Yahoo 21 Nov 2026; SVG 24 Nov 2026). Controls: crouch Circle, R2 at Grab, tap Square
# (NerdsChalk; NoobFeed 19 Nov 2026: hold R2 + tap Square from behind). Detection meter -> break line of sight (PPE.pl).
REELS.update({
    "9A": dict(
        slug="sneak_into_the_base", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="Sneak into GTA 6's military base.", big="Sneak into the\nmilitary base", img="Jason_Duval_10", fx=0.62),
            dict(say="A player in Japan went viral doing it.", key="viral", img="Lucia_Caminos_10", fx=0.55, tag="FOUND BY PLAYERS"),
            dict(say="Mile Zero, on Goose Key.", key="Goose", img="Leonida_Keys_03", fx=0.3),
            dict(say="Crouch with Circle. Get behind a guard.", key="behind", img="Lucia_Caminos_04", fx=0.18),
            dict(say="At Grab, hold R2 and tap Square.", key="Grab,", img="Jason_Duval_07", fx=0.5),
            dict(say="Send this to your guns-blazing friend.", big="Send this to\nthe guns-blazing\nfriend", img="Jason_Duval_19", fx=0.5),
        ]),
})

# ---- 9B Don't die with cash on you (Warning hook), fact-checked 1 Dec 2026 ----
# Pocket cash lost when Wasted or Busted: PowerPyx "Buck Me" walkthrough (Nov 2026); 6estrellas BuckMe guide (Nov 2026);
# GameBrief (28 Nov 2026) quoting the in-game Help screen "You can lose all your pocket cash if you're wasted or busted".
# BuckMe money is safe: PowerPyx, GTABoom, TechWiser. Family Savings can never be withdrawn: PowerPyx, GTABoom, 6estrellas.
REELS.update({
    "9B": dict(
        slug="dont_die_with_cash", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="Don't make this mistake in GTA 6.", big="Don't die with\ncash on you", img="Boobie_Ike_01", fx=0.62),
            dict(say="Wasted or busted, you lose every dollar you carry.", key="every", img="Lucia_Caminos_05", fx=0.25, tag="FOUND BY PLAYERS"),
            dict(say="Bank it in BuckMe. That money stays.", key="BuckMe.", img="Vice_City_10", fx=0.4),
            dict(say="But Family Savings never comes back out.", key="never", img="Jason_and_Lucia_03", fx=0.45),
            dict(say="Send this to the friend who always dies rich.", big="Send this to the\nfriend who dies rich", img="Raul_Bautista_03", fx=0.45),
        ]),
})

# ---- Warning-hook test (user request 1 Dec 2026): "Don't ..." hooks on the next 5 queued reels ----
# Facts unchanged from each reel's fact check; only the hook line changes, and one middle line is cut to stay <= 13 s.
def _warn(rid, say, big, drop=None):
    L = REELS[rid]["lines"]
    L[0].update(say=say, big=big)
    if drop is not None:
        del L[drop]
_warn("1C", "Don't pet every cat in GTA 6.", "Don't pet\nevery cat", drop=4)            # drops "Make it your mission to pet every cat"
_warn("6C", "Don't try to walk into a GTA 6 casino.", "Don't try the\ncasino doors", drop=2)  # drops "Go see them at night"
_warn("8C", "Don't pick a fight with a GTA 6 gator.", "Don't fight\nthis gator", drop=4)  # drops the guides' challenge line
_warn("2B", "Don't steal a car with a cat inside.", "Don't steal a car\nwith a cat in it")
_warn("8D", "Don't take two shots when you hunt in GTA 6.", "Don't take\ntwo shots", drop=2)  # drops "One clean shot. Head or heart."
REELS["2B"]["lines"][1]["say"] = "Players found cats hiding in parked cars."

# ---- 10A-10C "Tommy's Vice City in GTA 6" series, fact-checked 1 Dec 2026 ----
# Vercetti Estate on Starfish Island, white columns + fountain, doors locked but grounds walkable:
#   GTABoom (22 Nov), gmtreks (26 Nov), MetaForge (25 Nov), Retrobroker (26 Nov), GTA6.house (23 Nov). Exact spot on the island disputed.
# Ocean Beach returns with the Ocean View Hotel: GrandLeonida map guide (21 Nov), Retrobroker (26 Nov). Ocean View = Tommy's first safehouse (2002 game).
# Vice Point / Little Haiti not found in GrandLeonida's map data (21 Nov); other wikis disagree -> UNTESTED, framed as a question.
REELS.update({
    "10A": dict(
        slug="tommys_mansion_is_back", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="Tommy Vercetti's mansion is still in GTA 6.", big="Tommy's mansion\nis still here", img="Vice_City_26", fx=0.5),
            dict(say="It's back on Starfish Island.", key="Starfish", img="Vice_City_15", fx=0.55, tag="FOUND BY PLAYERS"),
            dict(say="White columns. The same fountain.", key="fountain.", img="Vice_City_17", fx=0.5),
            dict(say="The doors are locked, but you can walk the grounds.", key="grounds.", img="Vice_City_11", fx=0.5),
            dict(say="Send this to the friend who played in 2002.", big="Send this to your\n2002 Vice City friend", img="Vice_City_01", fx=0.5),
        ]),
    "10B": dict(
        slug="tommys_first_hotel", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="Tommy's first hideout is back in GTA 6.", big="Tommy's first\nhideout is back", img="Vice_City_03", fx=0.5),
            dict(say="The Ocean View Hotel, on Ocean Beach.", key="Ocean", img="Vice_City_05", fx=0.12, tag="FOUND BY PLAYERS"),
            dict(say="In 2002, this is where Vice City started.", key="2002,", img="Vice_City_24", fx=0.5),
            dict(say="Go stand where Tommy stood.", key="Tommy", img="Vice_City_27", fx=0.5),
            dict(say="Which 2002 spot should I find next? Tell me.", big="Which 2002 spot\nshould I find next?", img="Vice_City_08", fx=0.5),
        ]),
    "10C": dict(
        slug="where_did_vice_point_go", status="UNTESTED · TEST IT", bpm=104,
        lines=[
            dict(say="Where did Vice Point go?", big="Where did\nVice Point go?", img="Vice_City_09", fx=0.5),
            dict(say="Ocean Beach and Starfish Island came back.", key="back.", img="Vice_City_10", fx=0.5),
            dict(say="But one map guide still can't find Vice Point or Little Haiti.", key="can't", img="Vice_City_22", fx=0.5, tag="UNTESTED · TEST IT"),
            dict(say="Renamed? Or gone?", key="gone?", img="Vice_City_02", fx=0.5),
            dict(say="Found it? Tell me where.", big="Found it?\nTell me where", img="Vice_City_27", fx=0.5),
        ]),
})
# 8E cut to <= 13 s (1 Dec 2026): drop the single-source fisheye-filter line.
del REELS["8E"]["lines"][4]

# ---- 11A story + transformation test (user's "storytelling ladder", 1 Dec 2026) ----
# Structure: setup -> problem -> turn -> transformation (same place, different result) -> send.
# Facts: Mile Zero Air Station on Goose Key, stealth controls (see 9A sources).
REELS.update({
    "11A": dict(
        slug="guns_blazing_vs_ghost", status="FOUND BY PLAYERS", bpm=104,
        lines=[
            dict(say="You run into the military base, guns blazing.", big="You go in\nguns blazing", img="Grassrivers_03", fx=0.5),
            dict(say="You don't make it past the gate.", key="gate.", img="Vice_City_22", fx=0.5),
            dict(say="So try it the quiet way.", key="quiet", img="Lucia_Caminos_10", fx=0.5, tag="FOUND BY PLAYERS"),
            dict(say="Crouch. Get behind a guard. Grab.", key="Grab.", img="Lucia_Caminos_04", fx=0.2),
            dict(say="Same base. Nobody saw you.", big="Same base.\nNobody saw you.", img="Jason_Duval_10", fx=0.62),
            dict(say="Send this to your guns-blazing friend.", key="guns-blazing", img="Leonida_Keys_01", fx=0.6),
        ]),
    "12A": dict(
        slug="dont_skip_the_gym", status="FOUND BY PLAYERS", bpm=108, credit="Gameplay: our own capture",
        lines=[
            dict(say="Don't skip the gym in GTA 6.", big="Don't skip\nthe gym\nin GTA 6", vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=0.4, cx=1900)),
            dict(say="Repeat a lift, and Jason needs time to recover.", key="recover.", vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=8.0, mode="lb", tx=1150, tw=1880, ty_fg=740)),
            dict(say="Switch it up. Three lifts finish the workout.", key="Three", vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=14.5, cx=1960), tag="FOUND BY PLAYERS"),
            dict(say="Strength builds muscle, and permanently extends your health.", key="health.", vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=24.0, cx=1960)),
            dict(say="Send this to your gym bro.", big="Send this to\nyour gym bro", gap=0.05, vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=30.0, cx=1880)),
            dict(say="Even Jason trains more than him.", big="Even Jason\ntrains more\nthan him", big_cols=[(255,255,255),(255,214,0)], vid=dict(src="/mnt/user-data/uploads/IMG_6079.mov", t=32.4, cx=1880)),
        ]),
})

# ---- 13A-13K (9 Dec 2026): "FREE IN GTA 6" series + cars, watches, hunting. 3 hooks per reel:
# H1 stake (frame 0) · H2 twist (~4 s) · H3 save reason (~8 s) · send line. Facts: REEL_LOG.md "Batch 13 fact check".
FP = "FOUND BY PLAYERS"
REELS.update({
    "13A": dict(slug="free_fast_furious_car", status="FREE IN GTA 6 #1", bpm=104, lines=[
        dict(say="The Fast and Furious car is in GTA 6.", big="The Fast & Furious\ncar is in GTA 6", img="Vice_City_24", fx=0.45),
        dict(say="Vespucci Island. A mansion garage.", key="garage.", img="Vice_City_17", fx=0.5, tag=FP),
        dict(say="Steal it? Still not yours.", key="not", img="Jason_Duval_02", fx=0.5),
        dict(say="Moses, Chapter 2: your first car registers free.", key="free.", img="Port_Gellhorn_06", fx=0.5),
        dict(say="Send this to your car guy.", big="Save this.\nSend it to your car guy", img="Vice_City_24", fx=0.6),
    ]),
    "13B": dict(slug="free_supercar_five_photos", status="FREE IN GTA 6 #2", bpm=104, lines=[
        dict(say="Five photos. One free supercar.", big="5 photos =\n1 free supercar", img="Vice_City_09", fx=0.4),
        dict(say="Find the five ten-ten murals in Vice City.", key="murals", img="Vice_City_03", fx=0.5, tag=FP),
        dict(say="Photo all five: a ninety-five Cheetah is yours.", key="Cheetah", img="Vice_City_24", fx=0.4,
             sfx=[("shutter", "w0+0.00", -7), ("shutter", "w0+0.19", -8), ("shutter", "w0+0.38", -7), ("shutter", "w0+0.57", -8), ("shutter", "w0+0.76", -6),
                  ("car_start", "w-2+0.05", -9, 1.9)]),
        dict(say="Garage code? One zero one zero.", key="code?", img="Vice_City_22", fx=0.5,
             sfx=[("beep", "w2", -9), ("beep", "w3", -9), ("beep", "w4", -9), ("beep", "w5", -9), ("garage_door", "w5+0.42", -10, 2.4)]),
        dict(say="Mural five tricks everyone. It's on our page.", big="Mural 5 tricks\neveryone. See our page", img="Vice_City_27", fx=0.5),
    ]),
    "13C": dict(slug="the_mural_everyone_gets_wrong", status="FREE IN GTA 6 #3", bpm=104, lines=[
        dict(say="This photo won't count.", big="This photo\nwon't count", img="Vice_City_11", fx=0.4),
        dict(say="The fifth mural is on the Crosstown rail bridge.", key="bridge.", img="Vice_City_27", fx=0.6, tag=FP),
        dict(say="Shoot the plain bridge, and the game says something's missing.", key="missing.", img="Vice_City_03", fx=0.4),
        dict(say="Stand on the colourful side. Wait for the colourful train.", key="train.", img="Vice_City_09", fx=0.5),
        dict(say="Send this to whoever's stuck on four of five.", big="Stuck on\n4 of 5?", img="Vice_City_15", fx=0.5),
    ]),
    "13D": dict(slug="keep_the_car_you_stole", status="FREE IN GTA 6 #4", bpm=104, lines=[
        dict(say="Your stolen car vanishes when you reload.", big="Your stolen car\nvanishes on reload", img="Vice_City_09", fx=0.6),
        dict(say="Unless you register it. Moses, or a Pay 'n' Spray.", key="register", img="Port_Gellhorn_03", fx=0.5, tag=FP),
        dict(say="Scan it first. The app shows the fee.", key="fee.", img="Jason_Duval_02", fx=0.5),
        dict(say="Then Scooter Bros brings it to you, anywhere.", key="anywhere.", img="Vice_City_15", fx=0.5),
        dict(say="Save this. Send it to your getaway driver.", big="Save this.\nSend it to your driver", img="Vice_City_24", fx=0.45),
    ]),
    "13E": dict(slug="five_grand_in_jasons_old_house", status="FREE IN GTA 6 #5", bpm=104, lines=[
        dict(say="Five thousand dollars survived the fire.", big="$5,000 survived\nthe fire", img="Jason_and_Lucia_03", fx=0.5),
        dict(say="Jason's rainy day fund. Under the bedroom floor, in Key Lento.", key="floor,", img="Leonida_Keys_03", fx=0.5, tag=FP),
        dict(say="But cops watch the front door and the dock.", key="cops", img="Vice_City_17", fx=0.5),
        dict(say="Sneak in from the side. Grab it. Get out.", key="Grab", img="Lucia_Caminos_10", fx=0.5),
        dict(say="Save this for your first broke day.", big="Save this for\nyour broke day", img="Boobie_Ike_01", fx=0.6),
    ]),
    "13F": dict(slug="fastest_car_is_free", status=FP, bpm=108, lines=[
        dict(say="The fastest car in GTA 6 is free.", big="The fastest car\nin GTA 6 is free", img="Vice_City_26", fx=0.5),
        dict(say="It's not on the map. Scan ten No Flusher tags.", key="tags.", img="Vice_City_05", fx=0.6, tag=FP),
        dict(say="They lead to Andrew Node's Thrax. No tracker.", key="tracker.", img="Vice_City_17", fx=0.5),
        dict(say="Register it. But don't mod it.", key="mod", img="Port_Gellhorn_03", fx=0.5),
        dict(say="Send this to your fastest friend.", big="Send this to your\nfastest friend", img="Vice_City_24", fx=0.6),
    ]),
    "13G": dict(slug="supercar_keys_inside", status=FP, bpm=108, lines=[
        dict(say="This supercar has the keys inside.", big="This supercar has\nthe keys inside", img="Vice_City_10", fx=0.5),
        dict(say="The Royal Ruby Emerus. Vespucci Island, mansion garage.", key="Emerus.", img="Vice_City_17", fx=0.5, tag=FP),
        dict(say="But guards watch the front gate.", key="gate.", img="Vice_City_21", fx=0.5),
        dict(say="Go over the hedge. No alarm, no tracker.", key="hedge.", img="Vice_City_26", fx=0.5),
        dict(say="Save this. Send it to your car thief friend.", big="Save this for\nyour next heist", img="Vice_City_15", fx=0.5),
    ]),
    "13H": dict(slug="cant_buy_these_watches", status=FP, bpm=104, lines=[
        dict(say="You can't buy GTA 6's best watches.", big="You can't buy\nthese watches", img="Jason_Duval_06", fx=0.55),
        dict(say="Thirty-four of them. No shop sells them.", key="sells", img="Vice_City_21", fx=0.5, tag=FP),
        dict(say="Find ten, and you can move time forward.", key="time", img="Vice_City_27", fx=0.5),
        dict(say="First one: Kingpin Bowling, Port Gellhorn.", key="Gellhorn.", img="Port_Gellhorn_06", fx=0.5),
        dict(say="Save this. How many have you found?", big="How many\nhave you found?", img="Brian_Heder_03", fx=0.5),
    ]),
    "13I": dict(slug="crocodile_worth_28k", status=FP, bpm=104, lines=[
        dict(say="This crocodile is worth twenty-eight thousand dollars.", big="This croc is\nworth $28,250", img="Grassrivers_08", fx=0.5),
        dict(say="But it isn't there until Bret texts you the clue.", key="clue.", img="Grassrivers_04", fx=0.5, tag=FP),
        dict(say="Island between Wetman Bay and Cottonmouth Lake.", key="Cottonmouth", img="Grassrivers_05", fx=0.5),
        dict(say="One clean shot. Damage it, and the price drops.", key="drops.", img="Grassrivers_07", fx=0.6),
        dict(say="Save this for your next hunt.", big="Save this for\nyour next hunt", img="Mount_Kalaga_National_Park_05", fx=0.5),
    ]),
    "13J": dict(slug="bret_wont_buy_bad_kills", status=FP, bpm=104, lines=[
        dict(say="Bret won't pay for a bad kill.", big="Bret won't pay\nfor a bad kill", img="Mount_Kalaga_National_Park_05", fx=0.4),
        dict(say="Only Pristine or Good. Use the right rifle.", key="Pristine", img="Mount_Kalaga_National_Park_04", fx=0.5, tag=FP),
        dict(say="And a normal deer tops out at five hundred and five dollars.", key="deer", img="Mount_Kalaga_National_Park_03", fx=0.5),
        dict(say="Big animals? Send Bret a photo. He collects them.", key="photo.", img="Grassrivers_07", fx=0.5),
        dict(say="Save this before your next hunt.", big="Save this before\nyour next hunt", img="Grassrivers_04", fx=0.5),
    ]),
    "13K": dict(slug="hunting_is_jason_only", status=FP, bpm=104, lines=[
        dict(say="Lucia can't do this job.", big="Lucia can't\ndo this job", img="Lucia_Caminos_10", fx=0.5),
        dict(say="Hunting for money is Jason only.", key="Jason", img="Mount_Kalaga_National_Park_03", fx=0.5, tag=FP),
        dict(say="Chapter 2, after Coffee Break: the mission Veteran Hunted.", key="Hunted.", img="Mount_Kalaga_National_Park_02", fx=0.5),
        dict(say="Then Bret buys what you hunt, at his cabin on Mount Kalaga.", key="cabin", img="Mount_Kalaga_National_Park_04", fx=0.5),
        dict(say="Save this. Team Jason or team Lucia?", big="Team Jason or\nteam Lucia?", img="Jason_and_Lucia_13", fx=0.5),
    ]),
})

# ---- 14A/14B (13 Dec 2026): first OPEN-LOOP reels (reel-code/OPEN_LOOP_RULE.md, experiment 40).
# Only line 1 is a hook; every later line answers the last question and opens the next. Badge = the visible question.
RED = (255, 80, 80); GRN = (90, 230, 140); GRY = (170, 165, 185); YEL = (255, 214, 60)
REELS.update({
    "14A": dict(slug="can_you_clear_3_gators", status=FP, bpm=108, lines=[
        dict(say="Can you clear three gators?", big="Can you clear\n3 gators?", img="Grassrivers_04", fx=0.82,
             cnt=[(0.5, "0 / 3", YEL)]),
        dict(say="One reviewer tried. He got eaten.", key="eaten.", img="Grassrivers_07", fx=0.55, tag=FP,
             cnt=[(1.6, "0 / 3", RED)]),
        dict(say="He emptied his gun into gator one,", key="one,", img="Grassrivers_01", fx=0.22,
             cnt=[(1.2, "1 / 3", YEL)]),
        dict(say="and had nothing left for gator two.", key="two.", img="Grassrivers_03", fx=0.5,
             cnt=[(1.2, "1 / 3  FAIL", RED)]),
        dict(say="Guides list it as a real challenge. Three wild gators.", key="challenge.", img="Grassrivers_02", fx=0.5,
             cnt=[(0.98, "3 GATORS = CHALLENGE", GRN)]),
        dict(say="Send this to the friend who'd try anyway.", big="Send this to the\nfriend who'd try", img="Grassrivers_06", fx=0.12,
             cnt=[(0.3, "0 / 3", YEL)]),
    ]),
    "14B": dict(slug="25k_gator_on_a_golf_course", status=FP, bpm=108, rate="+12%", lines=[
        dict(say="Your next twenty-five grand is on a golf course.", big="Your next $25,000 is\non a golf course", img="Vice_City_10", fx=0.4,
             cnt=[(0.6, "$25,000 ?", YEL)]),
        dict(say="A gator. Fourth hole, Leaf Links.", key="Leaf", img="Grassrivers_08", fx=0.55, tag=FP,
             cnt=[(0.4, "HOLE 4", YEL)]),
        dict(say="It's not there till Bret texts you.", key="Bret", img="Mount_Kalaga_National_Park_01", fx=0.5,
             cnt=[(1.0, "LOCKED", GRY)]),
        dict(say="Shoot it: security comes. Then cops.", key="cops.", img="Vice_City_17", fx=0.3,
             cnt=[(1.4, "COPS", RED)]),
        dict(say="Clean shot: twenty-five. Messy: fourteen.", key="Clean", img="Vice_City_15", fx=0.5,
             cnt=[(0.62, "$25,000", GRN), (2.14, "$14,250", RED)]),
        dict(say="Would you risk it?", big="Would you\nrisk it?", img="Vice_City_11", fx=0.4,
             cnt=[(0.2, "$25,000 ?", YEL)]),
    ]),
})
