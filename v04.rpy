init python:
    renpy.music.register_channel("background", "sfx", loop=False)
    renpy.music.set_volume(0.7, channel="background")#NOOBIST Does this command affect previous scripts? I mean, does the “stop sound” button still work as intended?
    #Valeria's Mission
    #LIVING LIKE IT'S THE 80'S

label v04:
    play music "audio/music/cowboy1.ogg" fadein 2.0
    scene x1 with dissolve
    play sound "audio/sfx/map.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/heels3.ogg" loop
    n "The scorching midday sun blazes overhead, baking the empty road in a shimmering haze."
    n "Two figures move down the asphalt: one tall and equine, the other small and very much human."
    stop sound fadeout 2.0

    scene x2 with dissolve
    n "The rhythmic click of high heels tries, and fails, to compete with the heavy clop of hooves beside her."
    n "A lone woman keeps pace with the massive horse-man towering next to her."
    n "Her eyes scan the sidewalks again and again, as if desperate to find a familiar face among the stares and whispers."

    scene x3 with dissolve
    play sound "audio/sfx/heels3.ogg" loop
    n "A rough hemp rope coils around her wrists, digging in with every step. No need for words. Every passerby knows exactly who she is and what's going on."
    n "Each time she shifts, the rope tightens like it's warning her not to even think about it."
    
    n "Whoever tied her up did it with practiced confidence. There's no fighting that knot."
    stop sound fadeout 2.0
    scene x4 with dissolve
    Prisoner.c "¡Mierda…!"
    Don.c "Now, now, buttercup."
    Don.c "Don't go gettin' all droopy and dramatic on me."
    Don.c "Ain't no use gettin' tangled up in worry."
    Don.c "Deep down, you had to know this day'd come struttin' along eventually."
    Don.c "'Sides, we're here now, so you can quit wrigglin'. Time to put them feet up."
    Don.c "Let's rustle up some grub."

    scene x5 with dissolve
    play sound "audio/sfx/neigh2.ogg"
    Don.c "Yee-haw!! The Slurp and Swallow Pub! Ain't she a sight?"
    Don.c "Missed this ol' place. My personal cookhouse whenever I'm off the homestead."
    Don.c "Now, keep that fiery Spanish tongue tucked away and let me handle the jawin'."
    Don.c "Owner and I go way back. Wild as popcorn in a hot skillet, that one."
    Don.c "But she's got a soft spot for yours truly."
    Don.c "Giddy-up!"
    n "With that, the mismatched pair heads toward the door, drawing even more curious looks as they go."
    stop music fadeout 2.0
    stop sound channel "background" fadeout 2.0
    call screen transition_screen(_("LUNCHTIME RUSH AT THE RESTAURANT")) with dissolve

    scene x6 with dissolve
    play sound "audio/sfx/interior.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/plate1.ogg"
    play music "audio/music/conversation4.ogg" fadein 2.0
    $ intro_apply_stats(money=[(Valeria, 2000)])
    n "Another packed lunch rush leaves [Valeria.c] exhausted, but as she finishes this last order, she realizes she has earned roughly two thousand dollars profit in the last week."
    $ voice("<volume 1.32>audio/voice/v024/val/v11.mp3")
    Valeria.c "One fish and chips special, extra coleslaw, lemon on the side."
    $ voice("<volume 1.32>audio/voice/v024/val/v12.mp3")
    Valeria.c "Fresh out of the fryer, sugar. Careful with those fingers, it's still hissing."

    scene x7 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v13.mp3")
    Valeria.c "Can I fetch you anything else? More sauce? Maybe another cold drink?"
    Customer.c "No ma'am, thank you. Everything looks delicious."
    $ voice("<volume 1.32>audio/voice/v024/val/v14.mp3")
    Valeria.c "Mm-hmm, that's what they all say before falling in love with it."
    $ voice("<volume 1.32>audio/voice/v024/val/v15.mp3")
    Valeria.c "We don't get called the best in town for nothin', darlin'."
    $ voice("<volume 1.32>audio/voice/v024/val/v16.mp3")
    Valeria.c "Just holler if you need me, okay?"
    $ voice("<volume 1.32>audio/voice/v024/val/v17.mp3")
    Valeria.c "Enjoy!"

    scene x8 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v18.mp3")
    Valeria.tc "Phew..."
    $ voice("<volume 1.32>audio/voice/v024/val/v19.mp3")
    Valeria.tc "Lunch rush givin' me whiplash again."
    $ voice("<volume 1.32>audio/voice/v024/val/v20.mp3")
    Valeria.tc "And [Evan.c] still hasn't hired extra hands. I swear that man thinks I'm a whole army."
    $ voice("<volume 1.32>audio/voice/v024/val/v21.mp3")
    Valeria.tc "Good thing I actually like this job, or I'd have keeled over by now."

    scene x9 with dissolve
    play sound "audio/sfx/chair.ogg"
    n "With her customers happily focused on their plates, [Valeria.c] finally lets herself sink into a chair for just a moment of peace."
    n "[Evan.c] bursts out of the storage room, clutching something big and oddly shaped, muttering to himself as he hurries past."
    Evan.c "... finally find someplace worthy of this..."

    scene x10 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v22.mp3")
    Valeria.tc "What on God's green earth is that man up to now?"
    n "Absentmindedly, she grabs a cookie from the counter while watching [Evan.c] scan the walls like he's solving a mystery."

    scene x11 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v23.mp3")
    Valeria.tc "If I wasn't so hungry, I'd have half a mind to shake that man back into reality."
    $ voice("<volume 1.32>audio/voice/v024/val/v24.mp3")
    Valeria.tc "But no... priorities, [Valeria.c], priorities."
    $ voice("<volume 1.32>audio/voice/v024/val/v25.mp3")
    Valeria.tc "And right now, the priority is—"

    scene x12 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v26.mp3")
    Valeria.tc "Finally sitting down for one peaceful minute."
    $ voice("<volume 1.32>audio/voice/v024/val/v27.mp3")
    Valeria.tc "I swear, if [Evan.c] brings another weird project through that door, I'm transferring myself to another dimension."
    scene x12a with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v28.mp3")
    Valeria.tc "At least the girls left some cookies out... thank the heavens for small mercies."

    scene x13 with dissolve
    play sound "audio/sfx/eat2.ogg"
    n "She pops the cookie into her mouth in one satisfying bite, letting the sweetness melt away the stress of the day."
    $ voice("<volume 1.32>audio/voice/v024/val/v29.mp3")
    Valeria.tc "Mmmm. The girls did a great job."
    $ voice("<volume 1.32>audio/voice/v024/val/v30.mp3")
    Valeria.tc "They actually followed my recipe this time."
    $ voice("<volume 1.32>audio/voice/v024/val/v31.mp3")
    Valeria.tc "This cookie's absolutely delicious."
    stop sound fadeout 2.0
    scene x14 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v32.mp3")
    Valeria.tc "...and what in the name of Jesus is that fool doing now??"
    n "Across the restaurant, [Evan.c] is feverishly busying himself with the far wall."

    scene x15 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    n "As she squints, it becomes clear he's hanging an 'Employee of the Month' picture."
    n "His own face smiles proudly back at him, larger than life."
    Evan.c "Perfect. Just perfect."
    Evan.c "[Valeria.short_name]! Take a look!"
    Evan.c "What do you think?"
    Evan.c "Quite the handsome stud of a husband you have, huh?"
    Evan.c "Just look at that smile!"

    scene x16 with hpunch
    n "[Valeria.c] rubs her forehead, trying to push away the headache closing in. She sighs."
    $ voice("<volume 1.32>audio/voice/v024/val/v33.mp3")
    Valeria.c "Yes, dear. So very handsome. I'm the luckiest girl in this whole restaurant, for sure."
    Evan.c "And you get to have me all for yourself."
    $ voice("<volume 1.32>audio/voice/v024/val/v34.mp3")
    Valeria.c "(under her breath) I'd be even luckier if my husband actually did something useful around here."
    stop sound channel "background" fadeout 2.0
    scene x17 with dissolve
    play music "audio/music/cowboy1.ogg" fadein 2.0
    play sound "audio/sfx/door3.ogg"
    n "The doors swung open with the dramatic flair of a saloon in an old western..."
    n "Boots clack against the floor as if he's been practicing the entrance for weeks."
    n "A dust cloud follows as he struts like the human equivalent of a country ringtone nobody asked for."
    scene x18 with dissolve
    play sound "audio/sfx/footsteps6.ogg"
    Don.c "(sniffing deeply) Hell in tarnation! How I've missed those sweet, sweet smells!"
    Don.c "Like a pony lost in the desert, finally finding an oasis! So have I found this place… well, you get the picture, darlin'!"

    stop sound fadeout 2.0
    scene x19 with dissolve
    Don.c "A table for one if you'd be so inclined."
    Don.c "My guest here is more than comfortable standing."
    Don.c "Tracking her down this morning got me hungry enough to eat the ass off a rotten coyote."
    Don.c "A bit of straw for my trusty companion as well."

    scene x20 with dissolve
    Evan.c "Mr. [Don.last_name]!!"
    Evan.c "To what do we owe this immense pleasure?"
    n "[Evan.c] stumbles over his words and his feet as he rushes to greet [Don.c]."
    Evan.c "It's been far too long since we've seen you!"
    Evan.c "Welcome! Welcome!"

    scene x21 with dissolve
    Don.c "Good to be back, Allen."
    Evan.c "It's actually [Evan.c]."
    Don.c "Sure thing, Everett."
    Don.c "My guts were rumblin' like a boulder rollin' downhill, and I knew there was only {i}one{/i} place fit to tame that kinda hunger."
    play sound "audio/sfx/spitting3.ogg"
    n "Firing a massive wad of spit into his palm, he reaches out for [Evan.c]'s hand."
    Don.c "Put 'er there, cowpoke."

    scene x22 with dissolve
    play sound "audio/sfx/watery.ogg"
    n "Without even blinking, [Evan.c] grabs [Don.c]'s hand. The wet slap echoes through the restaurant as spit oozes between their palms."
    Don.c "You shake hands like a boiled jellyfish, Ethan."
    Don.c "Gonna drag you out to the farm one day. See if we can hammer some grit into ya!"

    scene x23 with dissolve
    play sound "audio/sfx/neigh1.ogg"
    n "Behind them, Apple Jack plods deeper into the restaurant like she owns the place, stopping right in front of [Evan.c]'s freshly hung portrait."
    n "She stares at it. Snorts. Brays. Snorts louder."
    Don.c "Seems my partner back there has something to say about your portrait on the wall."
    Don.c "Don't mind her. She probably smells food on it."
    Don.c "Or maybe she's still mad after I dragged that goddamn banshee-woman all across the desert."

    scene x24 with dissolve
    play sound "audio/sfx/neigh1.ogg"
    n "With a sharp, offended snort, Apple Jack clamps her teeth around the portrait and tears it clean off the wall."
    Don.c "Easy, big hoss! Easy now!"
    Don.c "You drop that right now or it's the glue factory for you, girl!"

    scene x25 with vpunch
    play sound "audio/sfx/glass_shatter2.ogg"
    n "Apple Jack does not, in fact, drop it."
    n "Instead, she flings the portrait to the floor, lifts one massive hoof, and stomps it like it owes her money."

    n "Glass shatters. Wood cracks. [Evan.c]'s smiling face is shredded into glittering confetti across the tiles."

    scene x26 with vpunch
    Evan.c "Oh no! Come on!"
    Evan.c "I spent my whole morning setting that up! Now I gotta take another picture, buy a new frame, measure the wall again..."
    Don.c "Zip your mouth hole, Allen. Not my concern. You're blowing more steam than a locomotive climbing uphill."
    Don.c "How 'bout you quit your whinin' and rustle me up some grub? Sun's high and I still got lawkeepin' to do."

    scene x27 with vpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v35.mp3")
    Valeria.c "Enough of this foolishness, Mr. [Don.last_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v36.mp3")
    Valeria.c "Get that flea-ridden horse under control before she destroys the place!"
    $ voice("<volume 1.32>audio/voice/v024/val/v36a.mp3")
    Valeria.c "Didn't you see the sign on the wall? No horses!"
    $ voice("<volume 1.32>audio/voice/v024/val/v37.mp3")
    Valeria.c "While you're at it, can you explain why you're dragging this poor woman around? She's half-naked AND has her hands tied behind her back!?"
    $ voice("<volume 1.32>audio/voice/v024/val/v38.mp3")
    Valeria.c "Does that look even remotely normal to you?"

    scene x28 with dissolve
    Don.c "Oh, my sweet Texas rose... I'll have you know I'm protecting you and the fine folks of this city from its dark underbelly."
    Don.c "Don't let them pretty eyes fool ya. She's about as innocent as a rodeo clown found pants-down in the sheep pen."
    Don.c "I'm too hungry for the full tale, so here's the miniature version:"
    Don.c "She's been doin' illegal strip shows."
    Don.c "And 'round these parts, no permit means BIG trouble. Real big."
    Don.c "Ain't that right, señorita?"
    Don.c "Another law-breakin' lady thinkin' she can wiggle past justice."
    Don.c "Time for her to head back to where she belongs."

    scene x29 with dissolve
    Prisoner.c "¡Vete a la mierda, pendejo!"
    Prisoner.c "¡Yo no soy ninguna puta, desgraciado!"
    $ Mariana.c.color = character_DBs["mariana"]["color"]
    $ Mariana.tc.color = character_DBs["mariana"]["color"]
    Mariana.c "My name is [Mariana.c]!"
    $ Mariana.unlock_profile()

    scene x30 with dissolve
    Mariana.c "Por favor... I haven't done anything illegal!"
    Mariana.c "Please. Talk some sense into this caveman."

    scene x31 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v39.mp3")
    Valeria.c "Mr. [Don.last_name], you untie this poor girl {i}right now{/i}!"
    $ voice("<volume 1.32>audio/voice/v024/val/v40.mp3")
    Valeria.c "That has to be the most ridiculously stupid, far-fetched story I've ever heard!"
    $ voice("<volume 1.32>audio/voice/v024/val/v41.mp3")
    Valeria.c "And coming from you, that's saying something."
    $ voice("<volume 1.32>audio/voice/v024/val/v42.mp3")
    Valeria.c "Now, you let her go or I'll be calling the police, and they can deal with you and your perverted delusions."
    scene x32 with hpunch
    play sound "audio/sfx/paper.ogg"
    Don.c "Now hold your horses there, sweet tits."
    Don.c "Callin' the sheriff'll get you about as far as paddlin' a canoe uphill with a fork."
    Don.c "'Cause as you can see…"
    Don.c "I've been deputized. Just this mornin'."
    Don.c "You can go ahead and call me Marshall [Don.last_name] if it tickles your fancy."

    scene x33 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v43.mp3")
    Valeria.c "Give me that!"
    n "Snatching the paper out of his hand, [Valeria.c] unfolds the letter with the grace of someone peeling duct tape off a hairy leg."
    n "She reads the official-looking document aloud, her expression twisting between disbelief and rage."
    n "By order of the Department of Moral High Ground..."
    n "Mr. [Don.full_name] is hereby deputized to aid and assist the municipal police force in their ongoing efforts to purge morally bankrupt elements from the city."
    n "All methods and means of detaining or expelling said elements fall within Mr. [Don.last_name]'s jurisdiction..."
    n "Any attempt to interfere may be considered an unlawful act, punishable to the fullest extent of the law."

    scene x34 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v44.mp3")
    Valeria.tc "I can't believe him. I truly can't."
    $ voice("<volume 1.32>audio/voice/v024/val/v45.mp3")
    Valeria.c "This is absolutely ridiculous!"
    $ voice("<volume 1.32>audio/voice/v024/val/v46.mp3")
    Valeria.tc "That poor girl is terrified, and he's parading her around like some trophy."
    $ voice("<volume 1.32>audio/voice/v024/val/v47.mp3")
    Valeria.tc "How can he pretend any of this is justified? Money? Ego? Some twisted need to feel important?"
    $ voice("<volume 1.32>audio/voice/v024/val/v48.mp3")
    Valeria.tc "I thought he had at least a shred of decency... enough to see she's a human being, not some prop in his cowboy fantasy."

    scene x35 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v49.mp3")
    Valeria.c "Oh shut it. I don't believe a word coming out of your mouth!"
    $ voice("<volume 1.32>audio/voice/v024/val/v50.mp3")
    Valeria.c "Not one single damn word."
    $ voice("<volume 1.32>audio/voice/v024/val/v51.mp3")
    Valeria.c "Even if this letter is real, which I doubt it is, there has to be some legal process to free her."
    $ voice("<volume 1.32>audio/voice/v024/val/v52.mp3")
    Valeria.c "A fee, a fine, something official that can be paid."
    $ voice("<volume 1.32>audio/voice/v024/val/v53.mp3")
    Valeria.c "And why the hell would she even need a permit to dance?!"

    scene x36 with dissolve
    Don.c "Heh... that's city law for ya."
    Don.c "They say it's to 'prevent spontaneous public gyrations endangering pedestrians'."
    Don.c "Some idiot twirled too close to traffic one day and now everyone's paying for it."
    Don.c "And you're right, money solves a whole lot of problems."
    Don.c "Problem is... the kind of fine we're talkin' about? Way outta your league, darling."
    Don.c "Wouldn't want you selling your fancy shoes now, would we?"

    scene x37 with dissolve
    Don.c "But hey, you know me."
    Don.c "I ain't some heartless gringo."
    Don.c "There are always... how can I put this?"
    Don.c "Always alternate ways to skin an angry cat."
    Don.c "If you catch my drift."

    scene x38 with dissolve
    Mariana.c "¿Qué quiere decir?"
    Mariana.c "What does he mean? Alternate?"

    scene x39 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v54.mp3")
    Valeria.c "Exactly what you're thinking, honeybun."
    $ voice("<volume 1.32>audio/voice/v024/val/v55.mp3")
    Valeria.c "And knowing Mr. [Don.last_name]..."
    $ voice("<volume 1.32>audio/voice/v024/val/v56.mp3")
    Valeria.c "It's something disgusting enough that we'd regret it the moment the door closed."
    $ voice("<volume 1.32>audio/voice/v024/val/v57.mp3")
    Valeria.c "Isn't that right, 'Marshall'?"

    scene x40 with dissolve
    Don.c "Now, now sweet cheeks. No need to be so harsh with ol' [Don.c]."
    Don.c "I'm just trying to do the right thing here."
    Don.c "I tell you what. You pay the 'Freedom Fee' and hips and lips here is free to go."
    Don.c "Otherwise, I'll move along with my prey in tow."
    Don.c "Don't say [Don.c] doesn't do anything for you."
    Don.c "The choice is yours."

    $ config.menu_include_disabled = True

    menu:
        "Buy her freedom ({color=e60712}{i}-$1500{/color}{/i}, {color=e809ce}{i}+1 [Mariana.c]{/color}{/i})" if Valeria.money >= 1500: #NOOBIST
            $ intro_apply_stats(money=[(Valeria, -1500)], rom=[(Mariana, CharacterType.VALERIA, 1)])
            scene x41money1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v58.mp3")
            Valeria.c "Let me get this straight, just so I don't lose my mind."
            $ voice("<volume 1.32>audio/voice/v024/val/v59.mp3")
            Valeria.c "I hand over this so-called 'Freedom Fee' and you magically become a man of honor who lets her walk?"
            $ voice("<volume 1.32>audio/voice/v024/val/v60.mp3")
            Valeria.c "No extra tricks? No fine print? No greasy strings attached?"
            $ voice("<volume 1.32>audio/voice/v024/val/v61.mp3")
            Valeria.c "Because this smells rotten, even for you."
            $ voice("<volume 1.32>audio/voice/v024/val/v62.mp3")
            Valeria.c "And God knows your standards are already buried in the dirt."

            scene x41money2 with dissolve
            Don.c "Now YOU listen up real careful, honey peach."
            Don.c "I might be the long arm of the law today, but underneath this badge?"
            Don.c "I'm a cowboy through 'n through."
            Don.c "And a cowboy's word... well, that's as solid as a steel horseshoe."
            Don.c "You pay the fee, and she's all yours."
            Don.c "And by 'yours,' I mean her problems become yours too."
            Don.c "'Cause after her arrest, there's sure as hell no job for her left at the club."

            scene x41money3 with dissolve
            play sound "audio/sfx/money1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v63.mp3")
            Valeria.c "Fine. You want money? Take it."
            $ voice("<volume 1.32>audio/voice/v024/val/v64.mp3")
            Valeria.c "Take your filthy little payout and get the hell off my property."
            $ voice("<volume 1.32>audio/voice/v024/val/v65.mp3")
            Valeria.c "She'll work here until I figure something better out. At least I won't exploit her."
            $ voice("<volume 1.32>audio/voice/v024/val/v66.mp3")
            Valeria.c "God… I actually used to think you had a limit, [Don.last_name]."
            $ voice("<volume 1.32>audio/voice/v024/val/v67.mp3")
            Valeria.c "But seeing you now?"
            $ voice("<volume 1.32>audio/voice/v024/val/v68.mp3")
            Valeria.c "Turns out there's no bottom to how low you'll crawl."

            scene x41money4andsex1 with dissolve
            play sound "audio/sfx/ropecut2.ogg"
            n "Pulling out his knife, [Don.c] bends down and begins cutting the ropes."
            Don.c "Trust me, blondie... there are much worse men out there than ol' [Don.c]."
            Don.c "You're BOTH lucky I was the one that tracked her down."
            Don.c "You wouldn't have been given this chance otherwise."
            Don.c "That's not another promise."
            Don.c "That's a guarantee."
            stop sound fadeout 2.0
            scene x41money4andsex2 with dissolve
            play sound "audio/sfx/ropecut1.ogg"
            n "Pulling the last of the rope away, [Don.c] stands up and faces both women."
            Don.c "Now, Mamacita, if you know what's good for you, you'll take care of getting that permit before shaking those fat titties of yours anymore."
            Don.c "You're lucky Miss. [Valeria.c] was here and that I've got a big ol' soft spot in my heart for her."
            Don.c "Next time you won't be so lucky."

            scene x41money5 with dissolve
            n "[Mariana.c] latches on to [Valeria.c] like a lost child who's found her mother. [Valeria.short_name]'s protective instincts kick into high gear."
            $ voice("<volume 1.32>audio/voice/v024/val/v69.mp3")
            Valeria.c "Now it's YOUR turn to listen mister."
            $ voice("<volume 1.32>audio/voice/v024/val/v70.mp3")
            Valeria.c "I'll have no more of that sort of talk in here."
            $ voice("<volume 1.32>audio/voice/v024/val/v71.mp3")
            Valeria.c "You can just turn around and boot, scoot, boogie out those doors."
            $ voice("<volume 1.32>audio/voice/v024/val/v72.mp3")
            Valeria.c "Only because you have some shred of decency left, you're welcome to come back again... down the road."
            $ voice("<volume 1.32>audio/voice/v024/val/v73.mp3")
            Valeria.c "I'm still mad and you still need to leave but..."
            $ voice("<volume 1.32>audio/voice/v024/val/v74.mp3")
            Valeria.c "Thank you [Don.c]."

            scene x41money6 with dissolve
            Don.c "Giddy up, Apple Jack. We got a long dusty road ahead of us."
            Don.c "Miss [Valeria.short_name], Miss Titty LaRue, a pleasure as always."
            n "Looking over at [Evan.c], [Don.c] can't help but smirk."
            Don.c "Antoine, we'll see each other again."
            Don.c "Work on that handshake."
            Evan.c "It's, uh, [Evan.c]..."
            Evan.c "And what about my frame? It's completely destroyed, and I think you should—"

            scene x41money7 with dissolve
            play sound "audio/sfx/door3.ogg"
            n "But his voice dies in the air. The cowboy and his mud-covered horse are already trotting out the front door, leaving a trail of hay, bootprints, and humiliation behind."
            Evan.c "...I seriously need to invest in a bigger 'No Horses Allowed' sign. Maybe neon. Maybe two."

            scene x41money8 with dissolve
            Mariana.c "Gracias, Ms. [Valeria.short_name]."
            Mariana.c "I'm so sorry about your money."
            Mariana.c "Please, let me help. I will work, I will clean, I will do anything to repay you. I..."
            Mariana.c "...I can cook and clean. I'll work all hours of the day. I can..."
            $ voice("<volume 1.32>audio/voice/v024/val/v75.mp3")
            Valeria.c "... Oh honeybunch. It's okay. Don't think about that stuff right now."
            $ voice("<volume 1.32>audio/voice/v024/val/v76.mp3")
            Valeria.c "We'll sort things out together. We always do."
            $ voice("<volume 1.32>audio/voice/v024/val/v77.mp3")
            Valeria.c "What matters is that you're safe. That's all I care about."

        "Pregnancy test":
            play sound "audio/sfx/vjuh2.ogg"
            scene x41sex1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v78.mp3")
            Valeria.c "That's simply too much money. We just don't have enough to cover it."
            Don.c "Completely understandable sweet cheeks."
            Don.c "That's really a shame, but the law is the law."
            n "He tips his hat like he's proud of saying absolutely nothing of value."

            scene x41sex2 with dissolve
            Don.c "'Fore we wrap this up, though... one teensy bit of business left."
            $ voice("<volume 1.32>audio/voice/v024/val/v79.mp3")
            Valeria.c "What 'business' now?"
            Don.c "Well... girls in her line of work tend to get a lil' more frisky than jackrabbits after a spring rain."

            scene x41sex3 with dissolve
            Don.c "And when they get frisky, sometimes they end up with… complications."
            Don.c "No permit is one thing. Pregnant {i}and{/i} illegal? Sheriff hates that combo."
            Don.c "So before anything else we gotta make sure our señorita here ain't carryin' a surprise."

            scene x41sex4 with hpunch
            Mariana.c "¿Pregnant? ME? ¡Por favor! Impossible!"
            Don.c "Only one way to know, cupcake. Test time."

            scene x41money4andsex1 with dissolve
            play sound "audio/sfx/ropecut2.ogg"
            Don.c "So chop-chop. I got a bounty to turn in before sundown."
            Don.c "We got places to be and a fat bounty to collect."
            stop sound fadeout 2.0
            scene x41money4andsex2 with dissolve
            play sound "audio/sfx/ropecut1.ogg"
            Don.c "Alrighty then, outhouse is right over yonder."
            Don.c "Go dribble on the stick and let's see if this day's fixin' to get better or real damn complicated."
            Don.c "And no funny business. Ol' [Don.c]'s watchin'... both of ya."

            scene x41sex5 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v80.mp3")
            Valeria.c "Mr. [Don.last_name]! Of all the foolishness I've heard from you, this has to be the most ridiculous thing I've ever heard."
            $ voice("<volume 1.32>audio/voice/v024/val/v81.mp3")
            Valeria.c "I will NOT stand here and let you bully her like this!"
            Don.c "Ain't bullying, pumpkin. Just procedure."
            Don.c "Y'all suggesting we skip the test? No can-do, missy. That's straight-to-jail territory, says so right in the teeny-tiny fine print."
            $ voice("<volume 1.32>audio/voice/v024/val/v82.mp3")
            Valeria.c "Oh, unbelievable! Fine!"
            
            scene x41sex6 with dissolve
            play sound "audio/sfx/heels2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v83.mp3")
            Valeria.c "We'll do it your way."
            $ voice("<volume 1.32>audio/voice/v024/val/v84.mp3")
            Valeria.c "Wouldn't want to 'break the law,' now would we?"
            $ voice("<volume 1.32>audio/voice/v024/val/v85.mp3")
            Valeria.c "Come on, honey."
            $ voice("<volume 1.32>audio/voice/v024/val/v86.mp3")
            Valeria.c "Let's get this nightmare over with."
            stop sound fadeout 2.0
            scene x41sex7 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v87.mp3")
            Valeria.c "Take the first stall, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v88.mp3")
            Valeria.c "The sooner we're done, the sooner we can breathe again."
            $ voice("<volume 1.32>audio/voice/v024/val/v89.mp3")
            Valeria.c "And YOU, Mr. [Don.last_name]—"
            $ voice("<volume 1.32>audio/voice/v024/val/v90.mp3")
            Valeria.c "You stay put. Feet glued to the floor."
            $ voice("<volume 1.32>audio/voice/v024/val/v91.mp3")
            Valeria.c "You've caused more than enough trouble for one day."

            scene x41sex8 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            Mariana.tc "Unbelievable..."
            Mariana.tc "A pregnancy test. Dios mío…"

            scene x41sex9 with dissolve
            Mariana.tc "Okay… breathe, [Mariana.c]. You've handled worse nights than this."
            Mariana.tc "Yes. I've had sex at the club, but never sloppy, never stupid. I'm not some amateur."

            scene x41sex10 with dissolve
            Mariana.tc "Most guys don't even want to risk it. They pay extra to finish in my mouth."
            Mariana.tc "Control, hygiene, no surprises. That's the entire point."
            Mariana.tc "And of course... men go loco when they see you swallow. Easy money and a clean exit."

            scene x41sex11 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            Mariana.tc "But try explaining that to this cowboy caveman out there."
            Mariana.tc "He doesn't care about logic. Or facts. Or basic human intelligence. Or basic human rights."

            scene x41sex12 with dissolve
            Mariana.tc "Alright... focus."
            Mariana.tc "Just get this over with."

            scene x41sex13 with dissolve
            Mariana.tc "Think… waterfalls… rivers… rain… anything wet..."
            Mariana.tc "…come on, cuerpo mío, work with me."

            scene x41sex14 with dissolve
            Mariana.tc "Ugh! Seriously?!"
            Mariana.tc "Not even a drop? Perfect."

            scene x41sex15 with dissolve
            Mariana.c "It's not working, Señor [Don.last_name]."
            Mariana.c "I can't magically pee on command."
            Mariana.c "So unless you want to come in there and squeeze my bladder yourself, this is all you're getting."

            scene x41sex16 with dissolve
            Don.c "Listen here, Chica... I said take the damn test."
            Don.c "You're already on thin ice, so don't push your luck."
            Don.c "Get your criminal ass back in that stall and make it happen."
            Don.c "We can keep this civil... or I can go full Wild West on you."
            Don.c "Your call, cowgirl. And make it quick, I'm runnin' outta patience."

            scene x41sex17choice with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v91a.mp3")
            Valeria.tc "This has gone far enough."
            $ voice("<volume 1.32>audio/voice/v024/val/v92.mp3")
            Valeria.tc "He's not enforcing the law, he's getting off on this power trip."
            $ voice("<volume 1.32>audio/voice/v024/val/v93.mp3")
            Valeria.tc "I need to find a way to help her before that creep pushes it any further."
            $ voice("<volume 1.32>audio/voice/v024/val/v94.mp3")
            Valeria.tc "Think, [Valeria.short_name], think..."
            $ voice("<volume 1.32>audio/voice/v024/val/v95.mp3")
            Valeria.tc "Alright. If I can get her calm enough, maybe she'll manage the damn test."
            $ voice("<volume 1.32>audio/voice/v024/val/v96.mp3")
            Valeria.tc "A joke, a distraction, whatever works. Anything's better than letting him bark orders at her."
            $ voice("<volume 1.32>audio/voice/v024/val/v97.mp3")
            Valeria.tc "...Though knowing [Don.c], he'd probably prefer something sleazy and 'hands-on'."
            $ voice("<volume 1.32>audio/voice/v024/val/v98.mp3")
            Valeria.tc "Ugh. Disgusting."

            call v04_1 from _call_v04_1

    call screen transition_screen(_("AFTER A TOUR OF THE DINING ROOM AND KITCHEN")) with dissolve
    call screen transition_screen(_("20 MINUTES LATER...")) with dissolve

    scene x42 with dissolve
    play music "audio/music/conversation6.ogg" fadein 2.0
    n "With the [Don.c] drama finally behind them, [Valeria.c] gladly accepts [Mariana.c]'s offer to help around the restaurant."
    n "Just having her there seems to breathe new life into [Valeria.c], as if the whole place brightens with her presence."

    scene x43 with dissolve
    Mariana.c "Well? How do I look?"
    $ voice("<volume 1.32>audio/voice/v024/val/v226.mp3")
    Valeria.c "Oh, sugar pop, you look absolutely gorgeous!"
    $ voice("<volume 1.32>audio/voice/v024/val/v227.mp3")
    Valeria.c "I know the outfit's a little... revealing, but the customers will love it."
    Mariana.c "Thank you, Miss [Valeria.c]. I don't mind at all."
    Mariana.c "You {i}do{/i} remember where I used to work, right? Hehe."
    $ voice("<volume 1.32>audio/voice/v024/val/v228.mp3")
    Valeria.c "Hehe, that's very true, darling!"
    $ voice("<volume 1.32>audio/voice/v024/val/v229.mp3")
    Valeria.c "You're just such a sweetheart... it's easy to forget everything you had to go through."
    $ voice("<volume 1.32>audio/voice/v024/val/v230.mp3")
    Valeria.c "But that's all behind you now. What matters is the future, okay?"

    scene x45 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v231.mp3")
    Valeria.c "Now honey, let me show you how things work around here."
    $ voice("<volume 1.32>audio/voice/v024/val/v232.mp3")
    Valeria.c "First, we take orders from the customers."

    scene x46 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v233.mp3")
    Valeria.c "Then we cook right over here."

    scene x47 with dissolve
    play sound "audio/sfx/vjuh3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v234.mp3")
    Valeria.c "And most important of all... we serve with a big smile."
    $ voice("<volume 1.32>audio/voice/v024/val/v235.mp3")
    Valeria.c "That's pretty much it."
    $ voice("<volume 1.32>audio/voice/v024/val/v236.mp3")
    Valeria.c "Easy-peasy!"

    scene x48 with dissolve
    play sound "audio/sfx/foodorders.ogg"
    $ voice("audio/voice/v024/zoey/z1082.mp3")
    Zoey.c "Mom!"
    $ voice("audio/voice/v024/zoey/z1083.mp3")
    Zoey.c "Order up!"

    scene x49 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v237.mp3")
    Valeria.c "On it, honey-bunch!"
    $ voice("<volume 1.32>audio/voice/v024/val/v238.mp3")
    Valeria.c "Alright, here we go!"
    $ voice("<volume 1.32>audio/voice/v024/val/v239.mp3")
    Valeria.c "Fish and chips, our specialty!"
    $ voice("<volume 1.32>audio/voice/v024/val/v240.mp3")
    Valeria.c "Come on, sweetheart, I'll give you a little tour while we get this order started."
    $ voice("<volume 1.32>audio/voice/v024/val/v241.mp3")
    Valeria.c "This is going to be so much fun!"

    scene x50 with dissolve
    play sound "audio/sfx/fridgeopen.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v242.mp3")
    Valeria.c "Pretty much everything on the menu starts right here in the pantry."
    $ voice("<volume 1.32>audio/voice/v024/val/v243.mp3")
    Valeria.c "We just make sure to rotate the stock properly so nothing goes bad on us."

    scene x51 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v244.mp3")
    Valeria.c "And remember, everything we serve is made from scratch."
    $ voice("<volume 1.32>audio/voice/v024/val/v245.mp3")
    Valeria.c "None of that pre-packaged nonsense everyone else uses these days."
    $ voice("<volume 1.32>audio/voice/v024/val/v246.mp3")
    Valeria.c "They might look stinky and slimy now, but oh honey... they're going to be {i}sooo{/i} delicious once we're done with them."

    scene x52 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v247.mp3")
    Valeria.c "Hope you don't mind a little fish guts and scales! Hehe."

    scene x53 with dissolve
    play sound "audio/sfx/knife1.ogg"
    Mariana.c "No, Miss [Valeria.short_name]. Not at all."
    Mariana.c "I helped out every day at the homeless shelter in my home city."
    Mariana.c "I don't mind getting my hands dirty."
    $ voice("<volume 1.32>audio/voice/v024/val/v248.mp3")
    Valeria.c "Oh, sweetie... you're just the most precious thing, aren't you?"

    scene x54 with dissolve
    play sound "audio/sfx/cutting1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v249.mp3")
    Valeria.c "Now that we've filleted our fish, it's time for the batter."
    $ voice("<volume 1.32>audio/voice/v024/val/v250.mp3")
    Valeria.c "First, we gather all our ingredients and lay them out for quick access."

    scene x55 with dissolve
    play sound "audio/sfx/vjuh3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v251.mp3")
    Valeria.c "The secret to the batter is to use extra eggs when preparing it."

    scene x56 with dissolve
    play sound "audio/sfx/egg1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v252.mp3")
    Valeria.c "Don't tell anyone, but the extra eggs help the batter become extra light and fluffy once we start frying it."
    $ voice("<volume 1.32>audio/voice/v024/val/v253.mp3")
    Valeria.c "Be extra careful when cracking them. A stray eggshell can ruin a perfectly delicious dish."

    scene x57 with dissolve
    play sound "audio/sfx/mix.ogg" loop
    $ voice("<volume 1.32>audio/voice/v024/val/v254.mp3")
    Valeria.c "Next, we mix, mix, mix."
    $ voice("<volume 1.32>audio/voice/v024/val/v255.mp3")
    Valeria.c "Make sure it's nice and smooth, with no lumps."
    $ voice("<volume 1.32>audio/voice/v024/val/v256.mp3")
    Valeria.c "Add a little seasoning and voilà!"
    stop sound fadeout 2.0
    scene x58 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v257.mp3")
    Valeria.c "We're ready for the fish!"
    $ voice("<volume 1.32>audio/voice/v024/val/v258.mp3")
    Valeria.c "Next, we coat the fish in some flour."
    $ voice("<volume 1.32>audio/voice/v024/val/v259.mp3")
    Valeria.c "It absorbs the moisture and helps the batter stick to the fish."
    $ voice("<volume 1.32>audio/voice/v024/val/v260.mp3")
    Valeria.c "Make sure you give it a little spank, hehe... it gets rid of any extra flour."

    scene x59 with dissolve
    play sound "audio/sfx/dip.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v261.mp3")
    Valeria.c "A little dip, dip, dip in the batter."
    stop sound fadeout 2.0
    scene x60 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v262.mp3")
    Valeria.c "And finally, a nice, even coating of my secret herbs and spices."
    Mariana.c "Oh? What's in there?"
    $ voice("<volume 1.32>audio/voice/v024/val/v263.mp3")
    Valeria.c "Oh, sugar, never mind."
    $ voice("<volume 1.32>audio/voice/v024/val/v264.mp3")
    Valeria.c "It's called a secret for a reason, honey bun. Hehe."

    scene x61 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v265.mp3")
    Valeria.c "Now, grab these potatoes and start cutting, missy."
    $ voice("<volume 1.32>audio/voice/v024/val/v266.mp3")
    Valeria.c "Shouldn't be too much trouble, should it, sugar?"

    scene x62 with dissolve
    Mariana.c "No... goodness, no, Ms. [Valeria.short_name]."

    scene x63 with dissolve
    play sound "audio/sfx/oilpour1.ogg"
    n "[Valeria.c] reaches for the oil, tilting the bottle over the hot pan. A steady golden stream pools at the bottom, shimmering as it spreads."
    Mariana.c "Estoy muy contenta... very happy."
    Mariana.c "I love being here."

    scene x64 with dissolve
    play sound "audio/sfx/oilpour2.ogg" loop
    Mariana.c "I've worked in many kitchens while I was growing up."
    Mariana.c "Mostly washing dishes, really."
    Mariana.c "But I learned what I could and made myself helpful whenever needed."
    $ voice("<volume 1.32>audio/voice/v024/val/v267.mp3")
    Valeria.c "That's so lovely of you, dear!"

    scene x65 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v268.mp3")
    Valeria.c "So you know how to cook then?"
    $ voice("<volume 1.32>audio/voice/v024/val/v269.mp3")
    Valeria.c "Well, we'll just have to do this more often!"
    $ voice("<volume 1.32>audio/voice/v024/val/v270.mp3")
    Valeria.c "Share our kitchen secrets, hehe."
    Mariana.c "Sí, sí, Miss [Valeria.short_name]."
    Mariana.c "Such a wonderful idea. I would love that."
    Mariana.c "Yo solo sé cocinar comida mexicana… pero quizás tenga uno o dos secretitos, hehe."

    scene x66 with dissolve
    play sound "audio/sfx/cutting2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v271.mp3")
    Valeria.c "Hehe, sorry sweetie, I missed that last part."
    $ voice("<volume 1.32>audio/voice/v024/val/v272.mp3")
    Valeria.c "My Spanish just isn't what it used to be, hehe."
    Mariana.c "Ay, lo siento, Miss [Valeria.short_name]. My English is still not the best."
    $ voice("<volume 1.32>audio/voice/v024/val/v273.mp3")
    Valeria.c "Nonsense! Your English is as perfect as a peach."
    $ voice("<volume 1.32>audio/voice/v024/val/v274.mp3")
    Valeria.c "If anything, {i}I'm{/i} the one who needs to brush up on Spanish."
    $ voice("<volume 1.32>audio/voice/v024/val/v275.mp3")
    Valeria.c "How about we help each other?"
    $ voice("<volume 1.32>audio/voice/v024/val/v276.mp3")
    Valeria.c "You teach me Spanish, I teach you English."
    $ voice("<volume 1.32>audio/voice/v024/val/v277.mp3")
    Valeria.c "We'll do it together, sweetheart."
    $ voice("<volume 1.32>audio/voice/v024/val/v278.mp3")
    Valeria.c "How's that sound?"
    stop sound fadeout 2.0
    stop music fadeout 2.0
    scene x67 with dissolve
    play music "audio/music/Demon Sound - Shadows Fear the Spark.ogg" fadein 2.0
    play sound "audio/sfx/door3.ogg"
    Mariana.c "Eso suena genial… that sounds wonderful!"
    Mariana.c "I feel so happy here, I feel so—"
    $ voice("audio/voice/v024/zoey/z1084.mp3")
    Zoey.c "MOM!"
    $ voice("audio/voice/v024/zoey/z1085.mp3")
    Zoey.c "Are you actually kidding me right now?"

    scene x68 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v279.mp3")
    Valeria.c "What's wrong, pumpkin?"
    $ voice("audio/voice/v024/zoey/z1086.mp3")
    Zoey.c "What's wrong?"
    $ voice("audio/voice/v024/zoey/z1087.mp3")
    Zoey.c "Mom, do we really have to wear these clothes?"
    $ voice("audio/voice/v024/zoey/z1088.mp3")
    Zoey.c "They barely cover anything!"
    $ voice("audio/voice/v024/zoey/z1089.mp3")
    Zoey.c "You can literally see my nipples!"

    scene x69 with dissolve
    play sound "audio/sfx/oilpour2.ogg" loop
    $ voice("<volume 1.32>audio/voice/v024/val/v280.mp3")
    Valeria.c "Sorry, honey. I know... it's ridiculous."
    $ voice("<volume 1.32>audio/voice/v024/val/v281.mp3")
    Valeria.c "But yes, we have to wear them."
    $ voice("<volume 1.32>audio/voice/v024/val/v282.mp3")
    Valeria.c "[Victor.c] decided to 'update' the dress code again."
    $ voice("<volume 1.32>audio/voice/v024/val/v283.mp3")
    Valeria.c "That man... I swear, every time he tries to help, he makes things WORSE."
    $ voice("<volume 1.32>audio/voice/v024/val/v284.mp3")
    Valeria.c "I'm going to talk to him. And this time he's actually going to listen."
    stop sound fadeout 2.0
    scene x70 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v285.mp3")
    Valeria.c "Oh! Before I forget, come here, sweetheart."
    $ voice("<volume 1.32>audio/voice/v024/val/v286.mp3")
    Valeria.c "This is [Mariana.c]."
    $ voice("<volume 1.32>audio/voice/v024/val/v287.mp3")
    Valeria.c "She's going to be working with us from now on."
    $ voice("<volume 1.32>audio/voice/v024/val/v288.mp3")
    Valeria.c "So be nice to her and show her the ropes, okay?"

    scene x71 with dissolve
    $ voice("audio/voice/v024/zoey/z1090.mp3")
    Zoey.c "That's great, Mom."
    $ voice("audio/voice/v024/zoey/z1091.mp3")
    Zoey.c "We seriously needed the extra help."
    $ voice("audio/voice/v024/zoey/z1092.mp3")
    Zoey.c "Really nice to meet you, [Mariana.c]."
    Mariana.c "¡Tú también! Very happy to be here."

    scene x72 with dissolve
    $ voice("audio/voice/v024/zoey/z1093.mp3")
    Zoey.c "Oh, uh, Mom?"
    $ voice("audio/voice/v024/zoey/z1094.mp3")
    Zoey.c "Would it be okay if I left a little early today?"
    $ voice("audio/voice/v024/zoey/z1095.mp3")
    Zoey.c "I've got a few school things to sort out… you know."

    scene x73 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v289.mp3")
    Valeria.c "Of course, pumpkin."
    $ voice("<volume 1.32>audio/voice/v024/val/v290.mp3")
    Valeria.c "Just don't stay out too late, alright?"
    $ voice("audio/voice/v024/zoey/z1096.mp3")
    Zoey.c "Thanks, Mom. Love you."
    $ voice("<volume 1.32>audio/voice/v024/val/v291.mp3")
    Valeria.c "Love you too, sweetie. Stay safe."
    play sound "audio/sfx/doorclose.ogg"
    scene x74 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v292.mp3")
    Valeria.c "Alright sweetheart, looks perfect."
    $ voice("<volume 1.32>audio/voice/v024/val/v293.mp3")
    Valeria.c "Let's get it plated and out there before it gets cold."
    stop music fadeout 2.0
    scene x75 with dissolve
    play music "audio/music/conversation4.ogg" fadein 2.0
    play sound "audio/sfx/heels2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v294.mp3")
    Valeria.c "And remember, customers can be a handful."
    $ voice("<volume 1.32>audio/voice/v024/val/v295.mp3")
    Valeria.c "But what's the number one rule when dealing with them?"
    Mariana.c "...Smile?"
    $ voice("<volume 1.32>audio/voice/v024/val/v296.mp3")
    Valeria.c "Exactly. Flash that pretty smile of yours."
    $ voice("<volume 1.32>audio/voice/v024/val/v297.mp3")
    Valeria.c "Atta girl."
    stop sound fadeout 2.0
    scene x76 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v298.mp3")
    Valeria.c "Sorry for the wait, sir."
    $ voice("<volume 1.32>audio/voice/v024/val/v299.mp3")
    Valeria.c "One fish and chips special, straight from the fryer."

    scene x77 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v300.mp3")
    Valeria.c "Anything else we can get for you today?"

    scene x78 with dissolve
    play sound "audio/sfx/zippo.ogg" loop
    n "click... click... click..."
    n "The man doesn't answer."
    n "He sits there, eyes half-lidded, staring at the flame of his Zippo like the world outside doesn't exist."
    n "click... click..."
    stop sound fadeout 2.0
    scene x79 with dissolve
    play sound "audio/sfx/plate1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v301.mp3")
    Valeria.c "...Right. Okay then."
    $ voice("<volume 1.32>audio/voice/v024/val/v302.mp3")
    Valeria.c "[Mariana.c], darling—would you?"

    scene x80 with dissolve
    Mariana.c "Disfrútelo, señor."
    Mariana.c "We hope you like it."

    scene x81 with dissolve
    play sound "audio/sfx/zippo2.ogg"
    n "... CLICK..."

    scene x82 with dissolve
    Stranger "Hmph..."
    Stranger "Anything else you can get me?"

    scene x83 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Stranger "Name's [Pedro.last_name]."
    $ Pedro.unlock_profile()
    Pedro.c "[Pedro.c]."
    Pedro.c "And actually... yeah."
    Pedro.c "There is one more thing."

    scene x84 with dissolve
    play sound "audio/sfx/money4.ogg"
    Pedro.c "I'll take her."
    Pedro.c "[Mariana.c]."
    Pedro.c "Or should I say... your little stage name."
    Pedro.c "'Mommy Milkers.'"
    Pedro.c "Don't play dumb. I know exactly who she is."
    Pedro.c "Name your price."
    stop sound fadeout 2.0
    scene x85 with hpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v303.mp3")
    Valeria.c "Excuse me?"
    $ voice("<volume 1.32>audio/voice/v024/val/v304.mp3")
    Valeria.c "Are you out of your damn mind?"
    $ voice("<volume 1.32>audio/voice/v024/val/v305.mp3")
    Valeria.c "She is a person, not something you buy like a side of beef."
    $ voice("<volume 1.32>audio/voice/v024/val/v306.mp3")
    Valeria.c "You don't get to walk in here and talk about her like that."
    $ voice("<volume 1.32>audio/voice/v024/val/v307.mp3")
    Valeria.c "Finish your meal and get out of my restaurant."
    $ voice("<volume 1.32>audio/voice/v024/val/v308.mp3")
    Valeria.c "Now."

    scene x86 with dissolve
    play sound "audio/sfx/heels2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v309.mp3")
    Valeria.c "Come on sweetheart."
    $ voice("<volume 1.32>audio/voice/v024/val/v310.mp3")
    Valeria.c "We're done talking to this jackass."
    stop sound fadeout 2.0
    scene x87 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v311.mp3")
    Valeria.c "Hey, look at me honey."
    $ voice("<volume 1.32>audio/voice/v024/val/v312.mp3")
    Valeria.c "Don't you let that creep crawl under your skin."
    $ voice("<volume 1.32>audio/voice/v024/val/v313.mp3")
    Valeria.c "People like him think the world is a catalog."
    $ voice("<volume 1.32>audio/voice/v024/val/v313a.mp3")
    Valeria.c "But we don't tolerate that garbage here."
    $ voice("<volume 1.32>audio/voice/v024/val/v314.mp3")
    Valeria.c "This is a family place, not some filthy backroom."
    $ voice("<volume 1.32>audio/voice/v024/val/v315.mp3")
    Valeria.c "You're safe here. And you're worth more than anything that man could ever hold in his disgusting wallet."

    scene x88 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v316.mp3")
    Valeria.c "Don't worry about it at all."
    $ voice("<volume 1.32>audio/voice/v024/val/v317.mp3")
    Valeria.c "You did an amazing job."

    scene x89 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v318.mp3")
    Valeria.c "I'm proud of you and very glad that we've found each other."

    scene x90 with dissolve
    play sound "audio/sfx/door3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v319.mp3")
    Valeria.c "We have another customer."
    $ voice("<volume 1.32>audio/voice/v024/val/v320.mp3")
    Valeria.c "Go take his order and remember to keep smiling."

    scene x91 with dissolve
    play sound "audio/sfx/foodorders.ogg"
    Stranger "Excuse me, miss?"
    Stranger "I think I'm ready to order."

    scene x92 with dissolve
    play sound "audio/sfx/footsteps4.ogg"
    Mariana.c "Sí! Of course, sir!"
    Mariana.c "What can I get you this afternoon?"
    stop sound fadeout 2.0
    scene x93 with dissolve
    Stranger "Actually… do you have any specials today?"
    Mariana.c "Sí, señor! We have a few."
    Mariana.c "Our fish and chips are very popular."
    Mariana.c "And we've got a fresh soup and sandwich combo."
    Mariana.c "Also lasagna with garlic bread, just made this morning!"
    Mariana.c "Pero… if you want something really good…"
    Mariana.c "I can make tacos."
    Mariana.c "Real tacos. The way my mamá taught me."

    scene x94 with dissolve
    Stranger "Tacos, huh?"
    Stranger "...You make them yourself?"

    scene x95 with dissolve
    Mariana.c "Sí! Everything fresh."
    Mariana.c "Corn tortillas, seasoned meat, pico... all made by me!"
    Mariana.c "People usually love it."


    scene x96 with dissolve
    Stranger "Heh... sounds better than soup, I'll tell you that."
    Stranger "Alright, you convinced me."
    Stranger "I'll take the tacos."

    scene x97 with dissolve
    play sound "audio/sfx/writing.ogg"
    Mariana.c "Perfect! You won't regret it, señor."
    Mariana.c "Would you like something to drink?"
    Mariana.c "Horchata, water, tea...?"
    Stranger "Water's fine."
    Stranger "Just bring those famous tacos of yours."
    
    scene x98 with dissolve
    Mariana.c "Right away!"
    Mariana.c "I'll prepare them with mucho cariño."

    scene x99 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v321.mp3")
    Valeria.c "Perfect, sugar! Come here!"
    $ voice("<volume 1.32>audio/voice/v024/val/v322.mp3")
    Valeria.c "You did amazing!"

    scene x100 with dissolve
    play sound "audio/sfx/hug1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v323.mp3")
    Valeria.c "You're a natural!"
    $ voice("<volume 1.32>audio/voice/v024/val/v324.mp3")
    Valeria.c "I'm so proud of you!"
    stop sound fadeout 2.0
    scene x101 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v325.mp3")
    Valeria.c "Head on back to the kitchen and get his meal started, sweetheart."
    $ voice("<volume 1.32>audio/voice/v024/val/v326.mp3")
    Valeria.c "It's nothing complicated. And I left the recipe book open for you, just in case."
    $ voice("<volume 1.32>audio/voice/v024/val/v327.mp3")
    Valeria.c "You've got this, pumpkin."

    scene x102 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v328.mp3")
    Valeria.tc "Ahh... finally."
    $ voice("<volume 1.32>audio/voice/v024/val/v329.mp3")
    Valeria.tc "With [Mariana.c] helping out, maybe, just maybe, things might start settling down around here."

    scene x103 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v330.mp3")
    Valeria.tc "Everyone's fed, happy, and the place isn't on fire for once."
    $ voice("<volume 1.32>audio/voice/v024/val/v331.mp3")
    Valeria.tc "It's about time something good happened around here..."

    scene x104 with hpunch
    play sound "audio/sfx/bite.ogg"
    n "Her thoughts stop dead as she spots [Evan.c] strolling right up to {i}his{/i} table."
    n "[Pedro.c], the same creep she'd thrown out earlier."

    scene x105 with dissolve
    Pedro.c "...with milk."
    Pedro.c "And have the new waitress bring it over."
    Pedro.c "You know the one."

    scene x106 with dissolve
    Evan.c "Absolutely, sir!"
    Evan.c "One latte, milk on the side!"
    Evan.c "Delivered personally by our newest member of the Slurp and Swallow family!"
    Evan.c "Anything you want, customer's always right, right?"
    $ voice("<volume 1.32>audio/voice/v024/val/v332.mp3")
    Valeria.c "[Evan.c]!"
    $ voice("<volume 1.32>audio/voice/v024/val/v333.mp3")
    Valeria.c "Here. Now."

    scene x107 with hpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v334.mp3")
    Valeria.c "What the hell do you think you're doing?"
    $ voice("<volume 1.32>audio/voice/v024/val/v335.mp3")
    Valeria.c "That man is trash, [Evan.c]. Absolute trash."
    $ voice("<volume 1.32>audio/voice/v024/val/v336.mp3")
    Valeria.c "And you thought it was a great idea to send [Mariana.c] right back to the same creep who was harassing her not even five minutes ago?"
    Evan.c "Honey, let's not get carried away."
    Evan.c "He seems like a perfect gentleman."
    Evan.c "And besides, anyone that wears sunglasses inside usually has a lot of money."
    Evan.c "He could be a great return customer."
    Evan.c "The customer is always right, remember?"
    scene x108 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v337.mp3")
    Valeria.c "I... I don't even know what to say [Evan.c]."
    $ voice("<volume 1.32>audio/voice/v024/val/v338.mp3")
    Valeria.c "Out of my way. I'll handle his order."
    scene x109 with dissolve
    play sound "audio/sfx/heels2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v339.mp3")
    Valeria.c "Unbelievable."
    $ voice("<volume 1.32>audio/voice/v024/val/v340.mp3")
    Valeria.tc "He's going to give me a heart attack one of these days."
    $ voice("<volume 1.32>audio/voice/v024/val/v341.mp3")
    Valeria.tc "How can someone be absolutely clueless?"
    stop sound fadeout 2.0
    scene x110 with dissolve
    play sound "audio/sfx/fridgeopen.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v342.mp3")
    Valeria.tc "Fine. I'll serve the creep myself."
    $ voice("<volume 1.32>audio/voice/v024/val/v343.mp3")
    Valeria.tc "And then I'm kicking him out the second he steps out of line."
    scene x111 with dissolve
    Mariana.c "Miss [Valeria.short_name]?"
    Mariana.c "¿Todo bien? You look... upset."

    scene x112 with dissolve
    play sound "audio/sfx/touchontable.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v344.mp3")
    Valeria.c "Oh, sugar, don't you worry your pretty little head."
    $ voice("<volume 1.32>audio/voice/v024/val/v345.mp3")
    Valeria.c "Everything is fine."
    $ voice("<volume 1.32>audio/voice/v024/val/v346.mp3")
    Valeria.c "It's just my airhead husband and his bad decisions again."

    scene x113 with dissolve
    play sound "audio/sfx/pouring.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v347.mp3")
    Valeria.c "He has absolutely no problem letting rude customers run wild around here."
    $ voice("<volume 1.32>audio/voice/v024/val/v348.mp3")
    Valeria.c "He's practically kissing that [Pedro.c] guy's feet out there."
    $ voice("<volume 1.32>audio/voice/v024/val/v349.mp3")
    Valeria.c "And now, instead of leaving, he wants a latte. And wants {i}you{/i} to serve him."
    $ voice("<volume 1.32>audio/voice/v024/val/v350.mp3")
    Valeria.c "Yeah, no. I'll take it out there myself and then toss his ass right out the door."

    scene x114 with dissolve
    Mariana.c "Thank you, Miss [Valeria.short_name]... but really, it's fine."
    Mariana.c "I've dealt with men like him my whole life."
    Mariana.c "I can handle it."
    $ voice("<volume 1.32>audio/voice/v024/val/v351.mp3")
    Valeria.c "Nonsense, sugar pie. You've dealt with that sort of thing for too long."
    $ voice("<volume 1.32>audio/voice/v024/val/v352.mp3")
    Valeria.c "Leave it to me this time."

    scene x115 with dissolve
    play sound "audio/sfx/tray.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v353.mp3")
    Valeria.c "I'll make sure he understands, loud and clear, that we're NOT that kind of establishment."

    scene x116 with dissolve
    play sound "audio/sfx/heels2.ogg"
    n "Marching out of the kitchen, [Valeria.c] fixes her glare on [Pedro.c] from across the diner."
    n "Her expression makes her feelings unmistakable. Irritation, contempt, and the silent promise that his little show is about to end."
    stop sound fadeout 2.0
    scene x117 with dissolve
    play sound "audio/sfx/cupdrop.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v354.mp3")
    Valeria.c "One latte, with milk on the side..."
    $ voice("<volume 1.32>audio/voice/v024/val/v355.mp3")
    Valeria.c "Sir."

    scene x118 with dissolve
    Pedro.c "About time."
    Pedro.c "I'm pretty sure I asked for the new girl."
    Pedro.c "Is there a problem?"
    Pedro.c "Interesting."
    Pedro.c "Well?"
    Pedro.c "It doesn't matter... pour the milk. The customer is always right, isn't he?"
    Pedro.c "And make it quick, my latte's getting cold."

    scene x119 with dissolve
    play sound "audio/sfx/pouring.ogg"
    n "Grinding her teeth, she grabs the milk and begins to pour it into the latte."
    n "The heat of her anger rises, settling heavy in her chest."
    $ voice("<volume 1.32>audio/voice/v024/val/v356.mp3")
    Valeria.tc "Just hold it together, [Valeria.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v357.mp3")
    Valeria.tc "He's gone the moment he finishes that drink."
    $ voice("<volume 1.32>audio/voice/v024/val/v358.mp3")
    Valeria.tc "Two minutes. Just two."

    scene x120 with dissolve
    Pedro.c "Perfect."
    Pedro.c "Just the type of service I expect."
    Pedro.c "Quiet and completely submissive."
    Pedro.c "Like a good girl."

    scene x121 with dissolve
    play sound "audio/sfx/slurp1.ogg"
    n "Slurp..."

    scene x122 with vpunch
    play sound "audio/sfx/burst.ogg"
    n "FTSCH!"

    scene x123 with dissolve
    play sound "audio/sfx/valeria_gasp.ogg"
    n "Shocked, [Valeria.c] simply stares as [Pedro.c] chokes and spits his latte all over the table."

    scene x124 with dissolve
    Pedro.c "What kind of establishment is this?!"
    Pedro.c "Are you trying to fucking kill me?!?"

    scene x124a with dissolve
    Pedro.c "I have half a mind to report you and shut this whole greasy spoon down!"
    Pedro.c "I happen to know the owner of this establishment."
    Pedro.c "And I'm sure he'd be real interested to hear you're trying to poison your customers!"

    scene x125 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v359.mp3")
    Valeria.c "I'm so sorry, sir!"
    $ voice("<volume 1.32>audio/voice/v024/val/v360.mp3")
    Valeria.c "May I? Please?"

    scene x126 with dissolve
    play sound "audio/sfx/chmok2.ogg"
    n "She snatches the milk container, dips a finger in, and gives it a quick taste."
    n "The sourness hits immediately, sharp, rancid, unmistakably spoiled."
    $ voice("<volume 1.32>audio/voice/v024/val/v361.mp3")
    Valeria.tc "Oh, for the love of God, this is completely rotten!"

    scene x127 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v362.mp3")
    Valeria.c "My deepest apologies, sir."
    $ voice("<volume 1.32>audio/voice/v024/val/v363.mp3")
    Valeria.c "This is absolutely unacceptable."
    $ voice("<volume 1.32>audio/voice/v024/val/v364.mp3")
    Valeria.c "Let me get you a fresh cup, on the house, of course."
    stop music fadeout 2.0
    scene x128 with dissolve
    play music "audio/music/funk_edit.ogg" fadein 2.0
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v365.mp3")
    Valeria.tc "Unbelievable."
    $ voice("<volume 1.32>audio/voice/v024/val/v366.mp3")
    Valeria.tc "Right when things were finally settling down."
    $ voice("<volume 1.32>audio/voice/v024/val/v367.mp3")
    Valeria.tc "How does milk go bad this fast? It shouldn't even be possible."
    $ voice("<volume 1.32>audio/voice/v024/val/v368.mp3")
    Valeria.tc "I keep telling [Evan.c] and [Zoey.c] to rotate the stock. This is {i}exactly{/i} why."

    scene x129 with hpunch
    n "She lifts the container to check the label and her stomach sinks."
    $ voice("<volume 1.32>audio/voice/v024/val/v369.mp3")
    Valeria.c "Expired!?"
    $ voice("<volume 1.32>audio/voice/v024/val/v370.mp3")
    Valeria.c "Five. Months. Ago!"

    scene x130 with vpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v371.mp3")
    Valeria.c "[Evan.c]!!!"
    $ voice("<volume 1.32>audio/voice/v024/val/v372.mp3")
    Valeria.c "Get back here now!!!"

    scene x131 with dissolve
    Evan.c "What's going on sweetums?"
    Evan.c "Everything okay? The whole place can hear you."
    $ voice("<volume 1.32>audio/voice/v024/val/v373.mp3")
    Valeria.c "'Okay'? No, [Evan.c], nothing is okay!"

    scene x132 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v374.mp3")
    Valeria.c "This milk is expired!"
    $ voice("<volume 1.32>audio/voice/v024/val/v375.mp3")
    Valeria.c "Five. Months. Old!"
    $ voice("<volume 1.32>audio/voice/v024/val/v376.mp3")
    Valeria.c "Five, Evan! That's not milk anymore, that's a war crime!"

    scene x133 with dissolve
    Evan.c "Honey, just take a breath."
    Evan.c "You know money's been tight."
    Evan.c "I made a deal with that nice man in the ripped clothes."
    Evan.c "Five cartons for a dollar."
    Evan.c "A dollar! It was a steal!"

    scene x134 with vpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v377.mp3")
    Valeria.c "A STEAL BECAUSE IT BELONGED IN A BIOHAZARD BIN!"
    $ voice("<volume 1.32>audio/voice/v024/val/v378.mp3")
    Valeria.c "Are you out of your mind?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v379.mp3")
    Valeria.c "Are you telling me we don't have a single drop of fresh milk left now?"
    $ voice("<volume 1.32>audio/voice/v024/val/v380.mp3")
    Valeria.c "Do you want us to get reported? Shut down?! Because that's where this is heading!"

    scene x135 with dissolve
    Evan.c "C'mon, don't be mad, hun."
    Evan.c "He wouldn't report us."
    Evan.c "He, uh... he seemed like a good guy."

    scene x136 with vpunch
    play sound "audio/sfx/damage.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v381.mp3")
    Valeria.c "OUT NOW!"

    scene x137 with vpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v382.mp3")
    Valeria.c "Go get us fresh milk REAL milk!"
    $ voice("<volume 1.32>audio/voice/v024/val/v383.mp3")
    Valeria.c "And do NOT come back without it!"
    $ voice("<volume 1.32>audio/voice/v024/val/v384.mp3")
    Valeria.c "If you return empty-handed, I swear, I'll churn you into butter myself!"

    scene x138 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v385.mp3")
    Valeria.tc "Every day with that man is a new crisis..."
    $ voice("<volume 1.32>audio/voice/v024/val/v386.mp3")
    Valeria.tc "What did I do in my past life to deserve this?"
    $ voice("<volume 1.32>audio/voice/v024/val/v387.mp3")
    Valeria.tc "Was I a warlord? A tax collector??"

    scene x139 with dissolve
    Mariana.c "Miss [Valeria.c]...?"
    Mariana.c "Is everything okay?"
    Mariana.c "I heard the yelling, the… screaming, the threats—"
    Mariana.c "And… um… I think I have a solution."
    $ voice("<volume 1.32>audio/voice/v024/val/v388.mp3")
    Valeria.c "Oh sweetheart, sorry you had to witness all that."
    $ voice("<volume 1.32>audio/voice/v024/val/v389.mp3")
    Valeria.c "My patience snapped in half like a breadstick."
    $ voice("<volume 1.32>audio/voice/v024/val/v390.mp3")
    Valeria.c "Alright, tell me. What's your idea?"

    scene x140 with dissolve
    Mariana.c "Well... back at the club, they called me 'Mommy Milkers' not only because of their... size."
    Mariana.c "But also because…"
    Mariana.c "It's a little embarrassing but..."
    Mariana.c "They're always full of milk."

    scene x141 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v391.mp3")
    Valeria.c "...Always full of milk?"
    $ voice("<volume 1.32>audio/voice/v024/val/v392.mp3")
    Valeria.c "You mean, full as in, full full?"
    $ voice("<volume 1.32>audio/voice/v024/val/v393.mp3")
    Valeria.c "Are you suggesting what I think you're suggesting?"
    Mariana.c "Sí... yes."
    Mariana.c "We can use my milk."
    Mariana.c "I can produce more than enough for that pendejo [Pedro.c] out there."
    Mariana.c "I know it sounds ridiculous but... maybe? Maybe it works?"

    scene x143choice with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v394.mp3")
    Valeria.c "Thanks for the offer, honey-bun."
    $ voice("<volume 1.32>audio/voice/v024/val/v395.mp3")
    Valeria.c "Just let me think about this for a minute."
    $ voice("<volume 1.32>audio/voice/v024/val/v396.mp3")
    Valeria.tc "[Evan.c] should be back soon with the milk, but at the same time, lately I can't trust him with anything."
    $ voice("<volume 1.32>audio/voice/v024/val/v397.mp3")
    Valeria.tc "[Mariana.c]'s idea might just work, but if anyone catches wind that we're using breast milk, we'll be shut down for sure."
    $ voice("<volume 1.32>audio/voice/v024/val/v398.mp3")
    Valeria.tc "Oh [Valeria.short_name], what are you going to do?"

    call v04_2 from _call_v04_2

    call screen transition_screen(_("15 MINUTES LATER...")) with dissolve
    scene x145 with dissolve
    n "After tidying the restaurant and flipping the sign to 'Closed,' [Valeria.c] leads [Mariana.c] back to the storage room."
    $ voice("<volume 1.32>audio/voice/v024/val/v526.mp3")
    Valeria.c "Phew! Long day, wasn't it, pumpkin?"
    $ voice("<volume 1.32>audio/voice/v024/val/v527.mp3")
    Valeria.c "You did just wonderful out there today."
    $ voice("<volume 1.32>audio/voice/v024/val/v528.mp3")
    Valeria.c "You can stay here until you get your feet under you again."

    scene x146 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v529.mp3")
    Valeria.c "I know it's not much. Just a storage room... but it's warm and dry."
    $ voice("<volume 1.32>audio/voice/v024/val/v530.mp3")
    Valeria.c "And, most importantly, you'll be safe here."
    Mariana.c "It's perfect, Miss [Valeria.short_name]."
    Mariana.c "Gracias. You are too kind to me."

    scene x147 with dissolve
    play sound "audio/sfx/grab1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v531.mp3")
    Valeria.c "Oh, pumpkin, it's nothing."
    $ voice("<volume 1.32>audio/voice/v024/val/v532.mp3")
    Valeria.c "It's the least I can do."
    $ voice("<volume 1.32>audio/voice/v024/val/v533.mp3")
    Valeria.c "Here are some clean blankets and a nice, fluffy pillow."

    scene x148 with dissolve
    play sound "audio/sfx/hug1.ogg"
    Mariana.c "Oh, Miss [Valeria.short_name]!"
    Mariana.c "Eres un ángel!"

    scene x149 with dissolve
    Mariana.c "Gracias, gracias, gracias!"
    Mariana.c "I will pay back your kindness one day..."
    Mariana.c "Prometo."

    scene x150choice with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v534.mp3")
    Valeria.tc "Oh my..."
    $ voice("<volume 1.32>audio/voice/v024/val/v535.mp3")
    Valeria.tc "[Mariana.c], you poor sweet girl."
    $ voice("<volume 1.32>audio/voice/v024/val/v536.mp3")
    Valeria.tc "All alone in this city... all she needs is someone to help."
    $ voice("<volume 1.32>audio/voice/v024/val/v537.mp3")
    Valeria.tc "I know all too well how she feels."
    $ voice("<volume 1.32>audio/voice/v024/val/v538.mp3")
    Valeria.tc "I can't let her sleep on the storage room floor."
    $ voice("<volume 1.32>audio/voice/v024/val/v539.mp3")
    Valeria.tc "[Evan.c]'s going to be pissed, but fuck him. I'll deal with that later."

    scene x151mar1 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v540.mp3")
    Valeria.c "Hey, you know what?"
    $ voice("<volume 1.32>audio/voice/v024/val/v541.mp3")
    Valeria.c "Let's get out of here."
    $ voice("<volume 1.32>audio/voice/v024/val/v542.mp3")
    Valeria.c "I can't have you sleeping on a cold floor."
    $ voice("<volume 1.32>audio/voice/v024/val/v543.mp3")
    Valeria.c "How about coming to my place? You can stay with us as long as you need."

    scene x151mar2 with dissolve
    Mariana.c "I... I can really go with you, Miss [Valeria.short_name]? To your home?"

    scene x151mar3 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v544.mp3")
    Valeria.c "Of course you can, sweetie."
    $ voice("<volume 1.32>audio/voice/v024/val/v545.mp3")
    Valeria.c "We have an empty room no one uses, and you're more than welcome to make it your own."
    $ voice("<volume 1.32>audio/voice/v024/val/v546.mp3")
    Valeria.c "And I'm sure [Zoey.c] would love having someone closer to her age around."

    scene x151mar4 with dissolve
    play sound "audio/sfx/hug2.ogg"
    Mariana.c "(quietly sobbing) Thank you so much, Miss [Valeria.short_name]..."
    $ voice("<volume 1.32>audio/voice/v024/val/v547.mp3")
    Valeria.c "There, there, pumpkin. It's alright."
    $ voice("<volume 1.32>audio/voice/v024/val/v548.mp3")
    Valeria.c "Come on now. Time to go home, sweetie-pie."

    call screen transition_screen(_("VALERIA'S APARTMENT / EARLY EVENING")) with dissolve
    scene x151mar5 with dissolve
    play audio "audio/sfx/footsteps4.ogg"
    play sound "audio/sfx/door4.ogg"
    n "Locking up for the night, both girls head up to [Valeria.c]'s apartment."
    $ voice("<volume 1.32>audio/voice/v024/val/v549.mp3")
    Valeria.c "Right this way, sweetie."
    $ voice("<volume 1.32>audio/voice/v024/val/v550.mp3")
    Valeria.c "I think both [Zoey.c] and [Evan.c] should still be awake."
    $ voice("<volume 1.32>audio/voice/v024/val/v551.mp3")
    Valeria.c "They'll be so happy to see you!"
    stop sound fadeout 2.0
    scene x151mar6 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v552.mp3")
    Valeria.c "Welcome to our little slice of paradise."
    $ voice("<volume 1.32>audio/voice/v024/val/v553.mp3")
    Valeria.c "It's not much, but we call it home!"

    scene x151mar7 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v554.mp3")
    Valeria.c "Hi everyone! We're home!"
    $ voice("<volume 1.32>audio/voice/v024/val/v555.mp3")
    Valeria.c "I'm sure you guys remember [Mariana.c]?"
    $ voice("<volume 1.32>audio/voice/v024/val/v556.mp3")
    Valeria.c "She's going to be staying with us for a little while. Just until she gets her feet on the ground."
    $ voice("<volume 1.32>audio/voice/v024/val/v557.mp3")
    Valeria.c "I told her she can take the spare room."

    scene x151mar8 with dissolve
    $ voice("audio/voice/v024/zoey/z1097.mp3")
    Zoey.c "Hey girl! Nice to see you again!"
    $ voice("audio/voice/v024/zoey/z1098.mp3")
    Zoey.c "Come here, sit with us! Seriously, get over here."
    $ voice("audio/voice/v024/zoey/z1099.mp3")
    Zoey.c "We're just about to start a movie... shove over dad!"

    scene x151mar9 with hpunch
    Evan.c "Uh... [Valeria.c]? We need to talk. Now. Privately."

    scene x151mar10 with dissolve
    n "Both leave the living room, [Evan.c]'s normally goofy grin replaced by a look of pure confusion."
    $ voice("audio/voice/v024/zoey/z1100.mp3")
    Zoey.c "That's weird... whatever."
    $ voice("audio/voice/v024/zoey/z1101.mp3")
    Zoey.c "You like nachos?"
    $ voice("audio/voice/v024/zoey/z1102.mp3")
    Zoey.c "Well, not exactly nachos, more like chips and salsa."
    $ voice("audio/voice/v024/zoey/z1103.mp3")
    Zoey.c "Still delicious. Dig in!"

    scene x151mar11 with hpunch
    play sound "audio/sfx/vjuh2.ogg"
    Evan.c "[Valeria.short_name], what's going on? Why is she here? It's getting a bit late don't you think?"
    Evan.c "Like jeepers creepers... it's almost bedtime and now we have to host a guest?"
    Evan.c "I know I was super busy today, but I would've found some time for us to talk about it."
    Evan.c "I really don't like the idea of a complete stranger staying with us."
    Evan.c "What if she's a burglar? Or in a gang? Maybe she plays with matches."
    Evan.c "Oh my god [Valeria.short_name]..."
    Evan.c "(whispering) What if she's a murderer???"

    scene x151mar12 with vpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v558.mp3")
    Valeria.c "I'll have you know that girl in there is an absolute angel!"
    $ voice("<volume 1.32>audio/voice/v024/val/v559.mp3")
    Valeria.c "We have an entire extra room, [Evan.c]."
    $ voice("<volume 1.32>audio/voice/v024/val/v560.mp3")
    Valeria.c "She has nowhere to go and I am NOT going to kick her out on the street to fend for herself."
    $ voice("<volume 1.32>audio/voice/v024/val/v561.mp3")
    Valeria.c "She's staying."
    $ voice("<volume 1.32>audio/voice/v024/val/v562.mp3")
    Valeria.c "If you don't like it, then maybe YOU should be the one to leave!"

    scene x151mar13 with dissolve
    $ voice("audio/voice/v024/zoey/z1104.mp3")
    Zoey.c "... so this group of kids discover a treasure map in their attic and the whole movie is about them racing against the bad guys to find it."
    $ voice("audio/voice/v024/zoey/z1105.mp3")
    Zoey.c "TOTALLY one of my all-time favorites!"

    scene x151mar14 with vpunch
    Evan.c "Leave?"
    Evan.c "If I leave, who'll protect you guys from... (whispering) her?"
    Evan.c "I know you have a big heart honey-bunch, but I really think you should change your mind."
    $ voice("<volume 1.32>audio/voice/v024/val/v562a.mp3")
    Valeria.c "I'm NOT changing my mind [Evan.c] and you're simply being foolish."
    $ voice("<volume 1.32>audio/voice/v024/val/v562b.mp3")
    Valeria.c "Look at her... she's innocent and simply down on her luck. We don't need to be protected from her!"
    Evan.c "If you say so honey. I can't stay here tonight though... I'll never be able to sleep."
    Evan.c "And you KNOW how cranky I can be without a solid ten hours of shut-eye."

    scene x151mar15 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v563.mp3")
    Valeria.c "(sighing) Oh [Evan.c]... you're right. That's probably a good idea."
    $ voice("<volume 1.32>audio/voice/v024/val/v564.mp3")
    Valeria.c "Why don't you stay in the storage room at work tonight."
    $ voice("<volume 1.32>audio/voice/v024/val/v565.mp3")
    Valeria.c "We'll do our best to... defend ourselves from that murdering thief in the living room."

    scene x151mar16 with dissolve
    n "Breathing a sigh of relief, [Evan.c] quickly grabs his toothbrush and makes his way out of the apartment."
    Evan.c "See you tomorrow [Zoey.c]. I've got to head back to the restaurant for the night and keep an eye out for... raccoons."
    Evan.c "They've been tearing up the garbage, and I need... to protect the... bags..."
    n "With that, [Evan.c] rushes out the door, meekly closing it behind him."
    n "[Valeria.c] slowly shakes her head, amazed that after all these years, her husband still manages to be more and more of an imbecile each day."
    $ voice("<volume 1.32>audio/voice/v024/val/v566.mp3")
    Valeria.tc "That man is going to drive me insane."
    $ voice("<volume 1.32>audio/voice/v024/val/v567.mp3")
    Valeria.tc "Always has to be HIS way... never anyone else's."
    $ voice("<volume 1.32>audio/voice/v024/val/v568.mp3")
    Valeria.tc "Whatever. I can't let the girls see me upset."

    scene x151mar17 with dissolve
    n "Peeking her head around the door, she sees [Mariana.c] and [Zoey.c] laughing together, already acting like sisters."
    $ voice("<volume 1.32>audio/voice/v024/val/v569.mp3")
    Valeria.tc "Yeah..."
    $ voice("<volume 1.32>audio/voice/v024/val/v570.mp3")
    Valeria.tc "I obviously made the right decision."
    $ voice("<volume 1.32>audio/voice/v024/val/v571.mp3")
    Valeria.c "[Mariana.c]?"
    $ voice("<volume 1.32>audio/voice/v024/val/v572.mp3")
    Valeria.c "Do you have a quick second?"

    scene x151mar18 with dissolve
    Mariana.c "Sí, Miss [Valeria.last_name]."
    Mariana.c "Of course."
    $ voice("<volume 1.32>audio/voice/v024/val/v573.mp3")
    Valeria.c "Only be a second, sweetie. I just want to show you your new room!"

    scene x151mar19 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v574.mp3")
    Valeria.c "Ta-da!"
    $ voice("<volume 1.32>audio/voice/v024/val/v575.mp3")
    Valeria.c "What do you think, pumpkin?"
    $ voice("<volume 1.32>audio/voice/v024/val/v576.mp3")
    Valeria.c "It's all yours now, sweetie-pie. Fresh blankets, clean pillows… and a door you can close whenever you want. Privacy and peace."
    Mariana.c "Gracias, Miss [Valeria.short_name]..."
    Mariana.c "I... finally have a place to rest my head."
    Mariana.c "It feels like a dream."

    scene x151mar21 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ voice("audio/voice/v024/zoey/z1106.mp3")
    Zoey.c "You can't rest your head all alone."
    $ voice("audio/voice/v024/zoey/z1107.mp3")
    Zoey.c "This is Ted.E.Bear — he insisted on staying with you tonight!"
    $ voice("audio/voice/v024/zoey/z1108.mp3")
    Zoey.c "You two kinda have the same energy. Soft and adorable."
    $ voice("audio/voice/v024/zoey/z1109.mp3")
    Zoey.c "He's all yours!"

    scene x151mar22 with dissolve
    Mariana.c "Ay... well, how could I say no to such a cute face?"
    Mariana.c "Gracias Miss [Zoey.short_name]. Truly."
    Mariana.c "I shall love and care for him with all my heart."
    Mariana.c "Hehe… he already feels like a friend."

    scene x151mar23 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v577.mp3")
    Valeria.c "Alright pumpkin."
    $ voice("<volume 1.32>audio/voice/v024/val/v578.mp3")
    Valeria.c "We're going to turn in soon, but take your time settling in."
    $ voice("<volume 1.32>audio/voice/v024/val/v579.mp3")
    Valeria.c "Make yourself comfortable, sugar."
    $ voice("<volume 1.32>audio/voice/v024/val/v580.mp3")
    Valeria.c "This is your home now too… at least for as long as you need it."
    $ voice("<volume 1.32>audio/voice/v024/val/v581.mp3")
    Valeria.c "You're safe here."
    $ voice("audio/voice/v024/zoey/z1110.mp3")
    Zoey.c "Night-night, [Mariana.c]! Sleep tight!"
    $ voice("audio/voice/v024/zoey/z1111.mp3")
    Zoey.c "If you need anything, ANYTHING, my room's right next door."
    $ voice("<volume 1.32>audio/voice/v024/val/v582.mp3")
    Valeria.c "Sweet dreams."
    $ voice("audio/voice/v024/zoey/z1112.mp3")
    Zoey.c "See you in the morning [Mariana.c]."

    scene x151mar24 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v583.mp3")
    Valeria.tc "I can't believe he just stormed out..."
    $ voice("<volume 1.32>audio/voice/v024/val/v584.mp3")
    Valeria.tc "In front of the girls, too."
    $ voice("<volume 1.32>audio/voice/v024/val/v585.mp3")
    Valeria.tc "It's always the same... the second I try to help someone, he treats it like a personal attack."

    scene x151mar25 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v586.mp3")
    Valeria.tc "I try so hard to do the right thing."
    $ voice("<volume 1.32>audio/voice/v024/val/v587.mp3")
    Valeria.tc "To make this house warm... kind... full of love."
    $ voice("<volume 1.32>audio/voice/v024/val/v588.mp3")
    Valeria.tc "And somehow he manages to fight me every step of the way."
    $ voice("<volume 1.32>audio/voice/v024/val/v589.mp3")
    Valeria.tc "Like compassion is some kind of weakness."

    scene x151mar26 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v590.mp3")
    Valeria.tc "Is it really so wrong to help someone alone and scared?"
    $ voice("<volume 1.32>audio/voice/v024/val/v591.mp3")
    Valeria.tc "Someone who reminds me so much of myself at her age..."
    $ voice("<volume 1.32>audio/voice/v024/val/v591a.mp3")
    Valeria.tc "Ugh... what a day."
    $ voice("<volume 1.32>audio/voice/v024/val/v592.mp3")
    Valeria.tc "I just need to breathe. And stay strong."

    scene x151mar27 with dissolve
    play sound "audio/sfx/drawer.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v593.mp3")
    Valeria.tc "Only one surefire way to clear the cobwebs..."
    $ voice("<volume 1.32>audio/voice/v024/val/v594.mp3")
    Valeria.tc "Something to calm the storm inside."
    n "Her fingers hover over the drawer, instinctively reaching for the red toy resting where it always does."

    scene x151mar28 with dissolve
    n "But something inside her stalls… a quiet tug, a pull toward something older. Something deeper."
    n "Her gaze drifts to the dusty Walkman lying beside it, untouched for a long time, yet impossibly familiar."

    scene x151mar29 with dissolve
    play sound "audio/sfx/grab3.ogg"
    n "Before she even realizes it, her hand bypasses the toy and closes around the worn cassette player."
    n "Its weight is different. Heavier. Warmer. A piece of her she had long abandoned."

    $ Valeria.add_item("valwalkman")

    scene x151mar30 with dissolve
    play sound "audio/sfx/tape1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v595.mp3")
    Valeria.tc "...Hello, old friend."
    $ voice("<volume 1.32>audio/voice/v024/val/v596.mp3")
    Valeria.tc "I didn't realize how much I missed you."

    scene x151mar31 with dissolve
    play sound "audio/sfx/tape2.ogg"
    play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
    n "She slips the headphones over her ears, the cushions cracked but comforting."
    n "A soft click of the PLAY button echoes like a heartbeat, and suddenly the room dissolves around her."
    n "Music floods her senses. Warm, imperfect, and painfully beautiful."

    scene x151mar32 with dissolve
    n "She sinks back into the pillows as the melody wraps around her, a gentle embrace from another lifetime."
    n "Memories she'd locked away drift to the surface, laughter, neon lights, streets that felt endless, and dreams she once swore she'd conquer."

    scene x151mar33 with dissolve
    play sound "audio/sfx/paper.ogg"
    n "Her breath catches as she lifts an old photograph from the drawer."
    n "The songs carry her, peeling back the weight of years, brushing away the dust settled over her heart."
    n "The young woman staring back at her radiates with fire, hope, defiant joy and a strength she thought she'd lost."
    n "[Valeria.c] feels it returning... slow and steady. Unstoppable."

    $ Valeria.add_item("valphoto1")

    # Old Val / New Val — 80s transition
    call screen transition_screen(_("22 YEARS AGO")) with dissolve

    scene vf1 with dissolve
    $ Valeria80s.unlock_profile()
    n "The highway stretches forever under a brutal summer sun. Heat shimmers off the asphalt like it's breathing."
    $ voice("<volume 1.32>audio/voice/v024/val/v597.mp3")
    Valeria80s.tc "That burger was supposed to help. Something to keep me grounded."
    $ voice("<volume 1.32>audio/voice/v024/val/v598.mp3")
    Valeria80s.tc "God... I really thought chewing on something would fix the hole in my chest."

    scene vf2 with dissolve
    n "Tears glisten in her eyes, making the red Walkman sparkle like a distant star caught in sunlight."
    $ voice("<volume 1.32>audio/voice/v024/val/v599.mp3")
    Valeria80s.tc "Dad's mixtape..."
    $ voice("<volume 1.32>audio/voice/v024/val/v600.mp3")
    Valeria80s.tc "You always made these silly little playlists, thinking they'd brighten my day."
    $ voice("<volume 1.32>audio/voice/v024/val/v601.mp3")
    Valeria80s.tc "And somehow... they always did."

    scene vf3 with dissolve
    n "With every mile she puts behind her, the past slips farther away in the rearview."
    n "Her tears fall like quiet goodbyes, carried off by the wind."
    $ voice("<volume 1.32>audio/voice/v024/val/v602.mp3")
    Valeria80s.tc "My face must look pathetic right now... but whatever."
    $ voice("<volume 1.32>audio/voice/v024/val/v603.mp3")
    Valeria80s.tc "Why can't I stop shaking? Why won't my chest just... loosen up for one second?"

    scene vf4 with dissolve
    $ Valeria80s.add_item("valletter2")
    n "She picks up the envelope closest to her. The handwriting is unmistakable. Dad's messy scrawl."
    n "The paper's worn soft at the edges, creased from being opened and closed a hundred times."
    n "It's gone thin where her thumbs always land. One wrong move and it'll tear apart."
    n "Pressing her fingertips to the paper feels stupidly close to holding his hand again."
    $ voice("<volume 1.32>audio/voice/v024/val/v604.mp3")
    Valeria80s.tc "I shouldn't open it again. I really shouldn't..."
    $ voice("<volume 1.32>audio/voice/v024/val/v605.mp3")
    Valeria80s.tc "But my fingers won't listen."

    scene vf5 with dissolve
    play sound "audio/sfx/paper3.ogg"
    n "She opens it anyway. Of course she does."
    n "The ink is blurred in places where tears soaked in and dried out. She knows every line, every comma."
    n "It didn't change ten minutes ago. It's not gonna change now. But she reads it anyway."
    $ voice("<volume 1.32>audio/voice/v024/val/v606.mp3")
    Valeria80s.tc "Just... let it go, [Valeria80s.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v607.mp3")
    Valeria80s.tc "Stop torturing yourself."

    scene vf6 with dissolve
    n "Every word hits harder than the last. She's read this letter so many times the paper's practically memorized her fingerprints."
    n "But every time, she wishes the ending would be different. It never is."
    $ voice("<volume 1.32>audio/voice/v024/val/v608.mp3")
    Valeria80s.tc "Dad..."
    n "Her lungs catch in a silent choke, breath faltering as the weight of those words hits her from the first syllable."
    $ voice("<volume 1.32>audio/voice/v024/val/v609.mp3")
    Valeria80s.tc "I love you."
    $ voice("<volume 1.32>audio/voice/v024/val/v610.mp3")
    Valeria80s.tc "I miss you so much it physically hurts."

    scene vf7 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v611.mp3")
    Valeria80s.tc "God."
    $ voice("<volume 1.32>audio/voice/v024/val/v612.mp3")
    Valeria80s.tc "I can't stop crying. I can't... I can't even pull myself together."
    n "She buries her face in her hands, shoulders shaking, trying to hold back a storm that's already breaking loose."
    scene vf8 with dissolve
    $ Valeria80s.add_item("valletter1")
    $ voice("<volume 1.32>audio/voice/v024/val/v613.mp3")
    Valeria80s.tc "No, no... focus, [Valeria80s.short_name]. Breathe. You can do this."
    n "She folds Dad's letter with trembling hands and sets it aside like it's made of glass."
    n "Next to it sits another envelope. This one's different. Clean, white, and way too official-looking."
    $ voice("<volume 1.32>audio/voice/v024/val/v614.mp3")
    Valeria80s.tc "And then there's you."

    scene vf9 with dissolve
    play sound "audio/sfx/paper.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v615.mp3")
    Valeria80s.tc "(With a small chuckle) {i}'Boner City'{/i} - talk about the southwest."
    $ voice("<volume 1.32>audio/voice/v024/val/v616.mp3")
    Valeria80s.tc "And estate matters...? Estate? Dad, what the hell were you mixed up in...?"

    scene vf10 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v617.mp3")
    Valeria80s.tc "Boner City... Dad's final request."
    $ voice("<volume 1.32>audio/voice/v024/val/v618.mp3")
    Valeria80s.tc "And maybe my last chance to feel close to him again."
    scene vf11 with dissolve
    play sound "audio/sfx/cassette1.ogg"
    $ voice("udio/voice/v024/val/v619.mp3")
    Valeria80s.tc "Alright. Deep breath, [Valeria80s.short_name]."
    scene vf12 with dissolve
    play sound "audio/sfx/cassette3.ogg"
    n "She pops open the case and lifts the tape. It's worn soft at the edges from being held a thousand times."
    $ voice("<volume 1.32>audio/voice/v024/val/v620.mp3")
    Valeria80s.tc "Okay. New rule: breathe first."
    $ voice("<volume 1.32>audio/voice/v024/val/v621.mp3")
    Valeria80s.tc "Then press play."
    $ voice("<volume 1.32>audio/voice/v024/val/v622.mp3")
    Valeria80s.tc "Time to flip the script."

    scene vf13 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v623.mp3")
    Valeria80s.tc "Dad always said music could fix anything. Let's put that to the test."
    menu:
        "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 Right Here, Right Now":
            play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 Through the Fire":
            play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 Velvet Static":
            play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."
        "🎵 Nightdrive":
            play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            n "One final click, and the music is ready to pull her back from the edge."

    play sound "audio/sfx/cassette2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v624.mp3")
    Valeria80s.tc "Okay... here we go."

    scene vf14 with dissolve
    play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/gaspedal.ogg" 
    n "Her foot hits the gas. Dust kicks up behind her like the road is exhaling."
    n "If she drives fast enough, maybe the ache won't catch up."
    stop sound fadeout 2.0
    scene vf15 with dissolve
    play sound "audio/sfx/drift.ogg" 
    n "Tires scream against the scorched earth, the car lurching forward on pure stubbornness and adrenaline."
    n "She's not running. She's burning, refusing to be snuffed out."
    stop sound fadeout 2.0
    scene vf16 with dissolve
    n "One hand on the wheel, a French fry in the other, she almost looks alive again, a spark flickering in the ashes."
    
    $ voice("<volume 1.32>audio/voice/v024/val/v625.mp3")
    Valeria80s.tc "Yeah, yeah, I know. {i}Both hands on the wheel, Pumpkin.{/i}"
    $ voice("<volume 1.32>audio/voice/v024/val/v626.mp3")
    Valeria80s.tc "Sorry, Daddy. But eating while driving is a survival skill out here."

    scene vf17 with dissolve
    n "She catches her reflection in the side mirror: mascara streaked, eyes puffy, hair a disaster."
    n "But there's still a stubborn spark behind all that mess. She's not done yet."
    $ voice("<volume 1.32>audio/voice/v024/val/v627.mp3")
    Valeria80s.tc "Wow... I look like a raccoon who lost a fight."
    $ voice("<volume 1.32>audio/voice/v024/val/v628.mp3")
    Valeria80s.tc "Hot mess express, population: me."

    scene vf18 with dissolve
    play sound "audio/sfx/slurp2.ogg"
    n "She slurps soda through a straw, bubbles crackling in the silence."
    $ voice("<volume 1.32>audio/voice/v024/val/v629.mp3")
    Valeria80s.tc "At least the drink's good. Small mercies."
    stop sound fadeout 2.0
    scene vf19 with dissolve
    play sound "audio/sfx/enginefail.ogg"
    n "From outside, the car looks like it's having a nervous breakdown. Smoke sputters from the hood, the engine coughing and wheezing."
    $ voice("<volume 1.32>audio/voice/v024/val/v630.mp3")
    Valeria80s.tc "Oh no. No, no, no. Don't you dare die on me now!"
    stop sound channel "background" fadeout 2.0
    scene vf20 with vpunch
    play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
    n "The car shudders, coughs one last time, and dies. Complete silence. Just the desert wind laughing at her."
    $ voice("<volume 1.32>audio/voice/v024/val/v631.mp3")
    Valeria80s.tc "You've GOT to be kidding me."
    $ voice("<volume 1.32>audio/voice/v024/val/v632.mp3")
    Valeria80s.tc "Seriously?! NOW?! In the middle of NOWHERE?!"
    
    stop sound fadeout 2.0
    scene vf21 with dissolve
    play sound "audio/sfx/door9.ogg"    
    $ voice("<volume 1.32>audio/voice/v024/val/v633.mp3")
    Valeria80s.tc "Oh, fantastic. Just fucking fantastic. Like this day wasn't already fucking my ass."
    n "She steps out, slamming the door with all the rage of a wildfire boxed in way too long."

    scene vf22 with dissolve
    play sound "audio/sfx/steam.ogg" fadein 2.0
    $ voice("<volume 1.32>audio/voice/v024/val/v634.mp3")
    Valeria80s.tc "This day wasn't already bad enough, huh? Had to add 'stranded in the desert' to the list!"
    n "A wave of smoke rolls out from under the hood, thick and bitter, curling up like one last insult." 
    $ voice("<volume 1.32>audio/voice/v024/val/v635.mp3")
    Valeria80s.tc "Look at you. Smoking like you just ran a damn marathon."
    n "She stares at the busted engine like if she glares hard enough, it'll start working again."
    $ voice("<volume 1.32>audio/voice/v024/val/v636.mp3")
    Valeria80s.tc "You couldn't wait five more miles? Ten? Just long enough to find a gas station?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v637.mp3")
    Valeria80s.tc "Go ahead, explode. Do me a favor."
    stop sound fadeout 2.0
    scene vf23 with dissolve
    play sound "audio/sfx/search1.ogg"
    $ intro_apply_stats(money=[(Valeria80s, 5000)])
    $ intro_add_items_summary(Valeria80s, ["valbag1", "valbag2", "valflashlight"])
    n "She grabs everything from the passenger seat. Letters, Walkman, her bag, the leftover fries."
    $ voice("<volume 1.32>audio/voice/v024/val/v638.mp3")
    Valeria80s.tc "You know what? I'm DONE. Fuck this car."
    n "She slings everything into her arms like a woman on the edge, fueled by pure spite and stubbornness."
    $ voice("<volume 1.32>audio/voice/v024/val/v639.mp3")
    Valeria80s.tc "I'm walking. Fuck it, I'll walk all the way across the goddamn state if I have to."
    stop sound fadeout 2.0
    scene vf24 with dissolve
    play sound "audio/sfx/tape1.ogg"
    stop sound channel "background" fadeout 2.0
    $ Valeria80s.add_item("valwalkman")
    $ voice("<volume 1.32>audio/voice/v024/val/v640.mp3")
    Valeria80s.tc "At least my music doesn't betray me."
    n "The tape clicks into place, and the beat rolls out like a lifeline. Her mood shifts, just enough to keep moving."
    $ voice("<volume 1.32>audio/voice/v024/val/v641.mp3")
    Valeria80s.tc "Alright. Music on. Attitude adjusted. Let's do this."
    scene vf25 with dissolve
    play sound "audio/sfx/footsteps7.ogg" loop
    play audio "audio/sfx/tape2.ogg"
    n "Lifting her bags, she feels a strange, sudden strength, like the right song is already rewiring her mood."
    $ voice("<volume 1.32>audio/voice/v024/val/v642.mp3")
    Valeria80s.tc "Alright... enough bad vibes. Dad wouldn't want me sulking like an idiot."
    n "She taps the play button on her Walkman, a tiny click that feels like a reset."
    $ voice("<volume 1.32>audio/voice/v024/val/v643.mp3")
    Valeria80s.tc "Bye, you rusty piece of shit. Rot in the sun."

    scene vf26 with dissolve
    n "The dusty road stretches ahead, quiet and endless, like the world forgot to add people to this part of it."
    n "Just dust, sun, and one stubborn girl refusing to quit."

    scene vf27 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v644.mp3")
    Valeria80s.tc "Okay... this actually isn't so bad."
    $ voice("<volume 1.32>audio/voice/v024/val/v645.mp3")
    Valeria80s.tc "Fresh air. Good music. The start of something new, maybe."
    $ voice("<volume 1.32>audio/voice/v024/val/v646.mp3")
    Valeria80s.tc "Or the start of heatstroke. Either way, I'm moving forward."

    stop sound fadeout 2.0
    scene vf28 with dissolve
    n "She stares down the long stretch of road ahead, a dull gray line slicing through the world."
    $ voice("<volume 1.32>audio/voice/v024/val/v647.mp3")
    Valeria80s.tc "Of course. Figures."
    n "She shifts her bag on her shoulder and lets out a long, tired sigh."
    $ voice("<volume 1.32>audio/voice/v024/val/v648.mp3")
    Valeria80s.tc "Alright. One foot in front of the other, [Valeria80s.short_name]. You got this."

    scene vf29 with dissolve
    play sound "audio/sfx/footsteps3.ogg" loop
    n "After what feels like hours of walking through endless heat and nothing."
    n "Not even a sad little cactus waving hello."
    n "Then luck finally tosses her a bone."
    $ voice("<volume 1.32>audio/voice/v024/val/v649.mp3")
    Valeria80s.tc "Wait... is that a tree?"
    $ voice("<volume 1.32>audio/voice/v024/val/v650.mp3")
    Valeria80s.tc "Oh my God. A TREE! An actual tree!"
    $ voice("<volume 1.32>audio/voice/v024/val/v651.mp3")
    Valeria80s.tc "Finally! Something that isn't dirt, rocks, or my own suffering!"
    
    stop sound fadeout 2.0
    scene vf30 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v652.mp3")
    Valeria80s.tc "Okay, no. My feet are staging a rebellion."
    n "She flops down into the shade without even checking the ground first."
    $ voice("<volume 1.32>audio/voice/v024/val/v653.mp3")
    Valeria80s.tc "If something bites me, that's future [Valeria80s.short_name]'s problem. Present [Valeria80s.short_name] is DONE."

    scene vf31 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "She peels off her jacket, the fabric's practically glued to her skin from the heat."
    $ voice("<volume 1.32>audio/voice/v024/val/v654.mp3")
    Valeria80s.tc "This jacket is literally trying to kill me."
    n "Sweet relief washes over her as the trapped heat finally escapes."
    
    $ voice("<volume 1.32>audio/voice/v024/val/v655.mp3")
    Valeria80s.tc "Why was I walking around like a portable oven?"

    scene vf32 with dissolve
    play sound "audio/sfx/lid1.ogg"
    n "She digs through her bag and pulls out a water bottle. Her face lights up like Christmas morning."
    $ voice("<volume 1.32>audio/voice/v024/val/v656.mp3")
    Valeria80s.tc "Water. Sweet, beautiful, merciful water."
    $ voice("<volume 1.32>audio/voice/v024/val/v657.mp3")
    Valeria80s.tc "Come to mama, you gorgeous liquid miracle."

    scene vf33 with dissolve
    play sound "audio/sfx/gulp3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v658.mp3")
    Valeria80s.tc "Oh my God. YES. That's what I'm talking about."
    $ voice("<volume 1.32>audio/voice/v024/val/v659.mp3")
    Valeria80s.tc "Cold water, sore throat, dying mood. Two out of three fixed."
    stop sound fadeout 2.0
    scene vf34 with dissolve
    play sound "audio/sfx/clothtouch.ogg"
    n "She spreads her jacket on the ground, giving it a couple of pats."
    $ voice("<volume 1.32>audio/voice/v024/val/v660.mp3")
    Valeria80s.tc "There we go. Five-star desert resort. Very exclusive."
    $ voice("<volume 1.32>audio/voice/v024/val/v661.mp3")
    Valeria80s.tc "Sorry, Dad... I know you raised me better than this. But here we are."
    n "Her pink bag becomes a pillow. The Walkman gets placed carefully within reach."

    stop sound fadeout 2.0
    scene vf35 with dissolve
    n "She rests her head on the pink bag, staring up at the endless sky. Music still playing softly in her ears."
    $ voice("<volume 1.32>audio/voice/v024/val/v662.mp3")
    Valeria80s.tc "Okay... this isn't terrible."
    $ voice("<volume 1.32>audio/voice/v024/val/v663.mp3")
    Valeria80s.tc "I can finally breathe again."
    $ voice("<volume 1.32>audio/voice/v024/val/v664.mp3")
    Valeria80s.tc "Maybe the universe doesn't completely hate me."

    scene vf36 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v665.mp3")
    Valeria80s.tc "Just a quick nap... five minutes, tops."
    $ voice("<volume 1.32>audio/voice/v024/val/v666.mp3")
    Valeria80s.tc "Then I'll get back on the road."
    n "Her eyes flutter closed. Five minutes turns into something much, much longer."
    call screen transition_screen(_("6 HOURS LATER...")) with dissolve
    call screen transition_screen(_("THE QUIET CHILL OF A DESERT NIGHT BEGINS TO SET IN, \nALMOST AS IF TIME HAS FROZEN.")) with dissolve

    scene vf37 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    n "Night has fallen. The brutal heat is gone, replaced by an eerie chill that makes her shiver."
    n "[Valeria80s.c] is still curled beneath the tree, completely oblivious to the hours that slipped away."
    n "So much for five minutes."

    scene vf38 with dissolve
    n "A tiny spider skitters across the ground, making its way toward her feet."
    n "Silent. Determined. Creepy as hell."

    scene vf39 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v667.mp3")
    Valeria80s.tc "... Huh?"
    n "Her eyelids flutter open, catching a tiny blur of movement just inches from her face." 
    $ voice("<volume 1.32>audio/voice/v024/val/v668.mp3")
    Valeria80s.tc "Oh. Hey there, little guy. Wasn't expecting to wake up with company." 

    scene vf40 with dissolve
    n "She scoots back, putting some distance between herself and her eight-legged visitor."
    $ voice("<volume 1.32>audio/voice/v024/val/v669.mp3")
    Valeria80s.tc "Ugh... my back is killing me."
    n "She stretches, her spine popping, then looks up at the sky... and freezes."
    $ voice("<volume 1.32>audio/voice/v024/val/v670.mp3")
    Valeria80s.tc "Wait. It's... dark?! How long was I out?!"

    scene vf41 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v671.mp3")
    Valeria80s.tc "Oh my God. I slept the whole day?!"
    n "Before she can process that, something catches her eye."
    $ voice("<volume 1.32>audio/voice/v024/val/v672.mp3")
    Valeria80s.tc "What the— is that a FIREBALL?!"
    n "Her eyes snap wide. The sky is on fire."

    scene vf42 with dissolve
    n "A massive fireball tears across the sky, getting closer and closer."
    n "It looks like a satellite. Or a plane. Or the universe's way of saying 'fuck you in particular.'"
    
    scene vf43 with dissolve
    play sound "audio/sfx/impact.ogg"
    n "It slams into the ground in the distance. A massive explosion lights up the night."

    scene vf44 with dissolve
    play sound "audio/sfx/flashlight1.ogg"
    n "Heart pounding, she fumbles for her flashlight and starts heading toward the crash site."
    n "It's pitch dark, and honestly? She's terrified. But curiosity wins."
    $ voice("<volume 1.32>audio/voice/v024/val/v673.mp3")
    Valeria80s.tc "What the hell was that...?"

    scene vf45 with dissolve
    play sound "audio/sfx/fire.ogg" loop
    n "The wreck crackles in the dark, flames dancing across twisted metal like it's the world's worst campfire."
    $ voice("<volume 1.32>audio/voice/v024/val/v674.mp3")
    Valeria80s.tc "Okay... breathe. Just breathe. Don't panic. Don't get yourself roasted. Not tonight."

    scene vf46 with dissolve
    n "She stares at the wreck, trying to make sense of it. Nothing but charred metal and smoke."
    $ voice("<volume 1.32>audio/voice/v024/val/v675.mp3")
    Valeria80s.tc "Jesus... it's really, really hot."

    scene vf47 with dissolve
    n "She turns around and decides to leave. Clearly, the universe is sending her a message."
    $ voice("<volume 1.32>audio/voice/v024/val/v676.mp3")
    Valeria80s.tc "Yeah, nope. I'm out."
    $ voice("<volume 1.32>audio/voice/v024/val/v677.mp3")
    Valeria80s.tc "Before the universe decides to throw part two at me."
    $ voice("<volume 1.32>audio/voice/v024/val/v678.mp3")
    Valeria80s.tc "Falling satellite? Check. What's next, alien invasion? Zombie apocalypse?"
    $ voice("<volume 1.32>audio/voice/v024/val/v679.mp3")
    Valeria80s.tc "I'm not sticking around to find out."
    stop sound fadeout 2.0
    scene vf48 with dissolve
    play sound "audio/sfx/footsteps7.ogg" loop
    n "Walking back, the air feels... wrong. Heavy. Like something's watching her."
    $ voice("<volume 1.32>audio/voice/v024/val/v680.mp3")
    Valeria80s.tc "Nope. Don't like this. Don't like this at all."
    $ voice("<volume 1.32>audio/voice/v024/val/v681.mp3")
    Valeria80s.tc "Just keep walking, [Valeria80s.short_name]. Don't look back."
    
    stop sound fadeout 2.0
    scene vf49 with dissolve
    play sound "audio/sfx/search1.ogg"
    n "She grabs all her stuff in a hurry. Time to get the hell out of dodge."
    $ voice("<volume 1.32>audio/voice/v024/val/v682.mp3")
    Valeria80s.tc "Bag, Walkman, everything. Let's GO."
    
    stop sound fadeout 2.0
    scene vf50 with dissolve
    play sound "audio/sfx/footsteps7.ogg" loop
    $ voice("<volume 1.32>audio/voice/v024/val/v683.mp3")
    Valeria80s.tc "Okay. That's enough weird shit for one night."
    n "She walks away quickly, refusing to look back at the burning wreck."
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf51 with dissolve
    play sound "audio/sfx/rain2.ogg" channel "background" loop fadein 1.0
    n "Out of nowhere, raindrops start to fall. Soft at first, then harder. Colder."
    $ voice("<volume 1.32>audio/voice/v024/val/v684.mp3")
    Valeria80s.tc "Wait... is that... RAIN?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v685.mp3")
    Valeria80s.tc "In the DESERT?! Are you KIDDING me right now?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v686.mp3")
    Valeria80s.tc "What is this, some kind of cosmic prank?!"
    
    scene vf52 with dissolve
    n "She scrambles back to the tree, lifting her bag over her head like a sad little umbrella."
    $ voice("<volume 1.32>audio/voice/v024/val/v687.mp3")
    Valeria80s.tc "Perfect. Just perfect."
    n "She lifts her bag over her head, a makeshift shield against the world."
    $ voice("<volume 1.32>audio/voice/v024/val/v688.mp3")
    Valeria80s.tc "Designer couture: one sad girl, one backpack, and a whole lot of bad luck."
    scene vf53 with dissolve
    n "The rain keeps coming, steady and merciless, but exhaustion hits harder than anything else."
    $ voice("<volume 1.32>audio/voice/v024/val/v689.mp3")
    Valeria80s.tc "You know what? Fuck it."
    $ voice("<volume 1.32>audio/voice/v024/val/v690.mp3")
    Valeria80s.tc "I'm too tired to care anymore."
    n "She gives up and lies down, letting the rain hit her face. At this point, what's one more disaster?"
    
    stop sound channel "background" fadeout 2.0
    scene vf54 with dissolve
    play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
    n "Warm morning sunlight spills across her skin, golden and gentle, pulling her back to the land of the living."
    n "She hears something approaching in the distance."
    $ voice("<volume 1.32>audio/voice/v024/val/v691.mp3")
    Valeria80s.tc "...Ugh. Morning already?"
    $ voice("<volume 1.32>audio/voice/v024/val/v692.mp3")
    Valeria80s.tc "Didn't die of hypothermia. That's something, I guess."

    scene vf55 with dissolve
    n "She grabs her bag and rushes toward the road. A car's coming. She can hear the engine."
    $ voice("<volume 1.32>audio/voice/v024/val/v693.mp3")
    Valeria80s.tc "Alright, mystery driver... please don't be a serial killer."
    $ voice("<volume 1.32>audio/voice/v024/val/v694.mp3")
    Valeria80s.tc "And please, please give me a ride. I am NOT walking fifty miles in yesterday's mascara."

    scene vf56 with dissolve
    play sound "audio/sfx/driving.ogg"
    n "The car approaches. The driver spots her... and a nasty grin spreads across his stupid face."

    n "He looks like the kind of guy who peaked in high school and never got over it."
    Driver.c "Well, well, well... what do we have here? Time for some fun!"

    scene vf57 with dissolve
    play sound "audio/sfx/carpuddle.ogg"
    n "The car barrels straight through a puddle, sending a freezing wall of water straight at her."
    $ voice("<volume 1.32>audio/voice/v024/val/v695.mp3")
    Valeria80s.c "ARE YOU KIDDING ME?!"

    scene vf58 with dissolve
    play sound "audio/sfx/fall2.ogg"
    n "She stumbles, soaked and furious, mud splattering up her legs."
    $ voice("<volume 1.32>audio/voice/v024/val/v696.mp3")
    Valeria80s.c "ARE YOU SERIOUS?! YOU FUCKING ASSHOLE! COME BACK HERE AND—"
    $ voice("<volume 1.32>audio/voice/v024/val/v697.mp3")
    Valeria80s.c "—UGH!!"
    stop sound fadeout 2.0
    scene vf59 with dissolve
    play sound "audio/sfx/driving.ogg"
    play audio "audio/sfx/gulp2.ogg"
    n "The asshole finishes his beer, laughing like he just won the lottery."
    Driver.c "YEEEEE HAW!!!"
    Driver.c "LOOKED LIKE YOU NEEDED TO COOL DOWN!! HAHAHA!"
    n "He chugs the last of his beer with a satisfied laugh."

    scene vf60 with dissolve
    play sound "audio/sfx/drop7.ogg"
    n "He tosses the empty can out the window and speeds off, leaving nothing but dust."
    $ voice("<volume 1.32>audio/voice/v024/val/v698.mp3")
    Valeria80s.tc "Did he just... throw his trash at me too?"
    $ voice("<volume 1.32>audio/voice/v024/val/v699.mp3")
    Valeria80s.tc "Un-fucking-believable."
    
    scene vf61 with dissolve
    n "She stands up, mud dripping everywhere, and raises her middle finger as high as it'll go."
    $ voice("<volume 1.32>audio/voice/v024/val/v700.mp3")
    Valeria80s.c "HOPE YOU CRASH INTO A CACTUS, YOU FUCKING PRICK!"
    $ voice("<volume 1.32>audio/voice/v024/val/v701.mp3")
    Valeria80s.c "SIT ON IT AND ROTATE!"
    $ voice("<volume 1.32>audio/voice/v024/val/v702.mp3")
    Valeria80s.tc "God, I hate this state already."

    scene vf62 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v703.mp3")
    Valeria80s.tc "Okay... okay, just breathe. Options. Think, [Valeria80s.short_name]... what now?"
    $ voice("<volume 1.32>audio/voice/v024/val/v704.mp3")
    Valeria80s.tc "Walk till my feet fall off? Wait for another car and pray it's not another asshole?"
    $ voice("<volume 1.32>audio/voice/v024/val/v705.mp3")
    Valeria80s.tc "Call for help with what—telepathy?"
    $ voice("<volume 1.32>audio/voice/v024/val/v706.mp3")
    Valeria80s.tc "Dad would know what to do. He'd crack a joke, make me feel better, then fix everything."
    $ voice("<volume 1.32>audio/voice/v024/val/v707.mp3")
    Valeria80s.tc "...Miss you, Dad."

    scene vf63 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v708.mp3")
    Valeria80s.tc "Alright. Whatever happens next, I'm doing it with music."
    play sound "audio/sfx/tape1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v709.mp3")
    Valeria80s.tc "If I'm going to spiral, at least let it have a killer soundtrack."
    stop sound channel "background" fadeout 2.0
    menu:
        "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 Right Here, Right Now":
            play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 Through the Fire":
            play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 Velvet Static":
            play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
        "🎵 Nightdrive":
            play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
    scene vf64 with dissolve
    n "She presses play, letting familiar notes slip into her ears, steadying her heartbeat."
    $ voice("<volume 1.32>audio/voice/v024/val/v710.mp3")
    Valeria80s.tc "... Okay. Here we go. This helps."
    $ voice("<volume 1.32>audio/voice/v024/val/v711.mp3")
    Valeria80s.tc "Screw that guy. Screw the puddle. Screw the whole damn road."
    $ voice("<volume 1.32>audio/voice/v024/val/v712.mp3")
    Valeria80s.tc "Deep breath, [Valeria80s.c]. Let it go. Just keep moving."

    scene vf65 with dissolve
    play sound "audio/sfx/footsteps2.ogg"
    n "After walking for what feels like forever, she finally spots something on the horizon."

    n "A gas station. Old, rusty, and looking like it's been abandoned since the 70s. But it's something."
    $ voice("<volume 1.32>audio/voice/v024/val/v713.mp3")
    Valeria80s.tc "Oh thank God. Civilization!"
    $ voice("<volume 1.32>audio/voice/v024/val/v714.mp3")
    Valeria80s.tc "...Okay, 'civilization' is a strong word. But I'll take it."
    
    stop sound fadeout 2.0
    scene vf66 with dissolve
    n "A beat-up old Beetle sits alone in the parking lot, sun-bleached and out of place."
    $ voice("<volume 1.32>audio/voice/v024/val/v715.mp3")
    Valeria80s.tc "...Uh. Okay. Who the hell drives something like that out here?"
    $ voice("<volume 1.32>audio/voice/v024/val/v716.mp3")
    Valeria80s.tc "Looks like it's been parked since the dinosaurs."

    scene vf67 with dissolve
    n "She leans closer, music still in her ears, peering through the dusty window."
    $ voice("<volume 1.32>audio/voice/v024/val/v717.mp3")
    Valeria80s.tc "Nothing inside... just trash, newspapers... is that a sock?"
    $ voice("<volume 1.32>audio/voice/v024/val/v718.mp3")
    Valeria80s.tc "Exactly the kind of car that screams 'murder' in a horror movie."

    scene vf68 with dissolve
    n "Her eyes drift around the gas station: peeling paint, flickering lights, sagging roof."
    $ voice("<volume 1.32>audio/voice/v024/val/v719.mp3")
    Valeria80s.tc "This place looks like it's one sneeze away from collapsing."

    scene vf69 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "Despite everything, she pushes the door open. The smell of old chips and desperation hits her first."

    $ voice("<volume 1.32>audio/voice/v024/val/v720.mp3")
    Valeria80s.tc "Whatever. I need water and maybe something to eat."
    $ voice("<volume 1.32>audio/voice/v024/val/v721.mp3")
    Valeria80s.tc "If this place has rats, they better not charge extra."

    scene vf70 with dissolve
    n "She steps inside, looking around at the dusty shelves and flickering lights."
    $ voice("<volume 1.32>audio/voice/v024/val/v722.mp3")
    Valeria80s.c "Hello? Anybody here?"
    $ voice("<volume 1.32>audio/voice/v024/val/v723.mp3")
    Valeria80s.c "I'm not trying to rob you! I just need water!"
    n "Nothing. Just the hum of an old refrigerator struggling to stay alive."
    $ voice("<volume 1.32>audio/voice/v024/val/v724.mp3")
    Valeria80s.tc "Great. Talking to myself. Totally normal."
    
    scene vf71 with dissolve
    n "No answer. Not even a creak. Just dust floating in the sunlight."
    $ voice("<volume 1.32>audio/voice/v024/val/v725.mp3")
    Valeria80s.tc "Okay... either they're dead in the back, or they left ages ago."
    $ voice("<volume 1.32>audio/voice/v024/val/v726.mp3")
    Valeria80s.tc "I guess I could just... shop and leave money on the counter?"
    $ voice("<volume 1.32>audio/voice/v024/val/v727.mp3")
    Valeria80s.tc "Not like this dump has security cameras."

    scene vf72 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v728.mp3")
    Valeria80s.tc "Wait... are those bracelets? And sunglasses?"
    $ voice("<volume 1.32>audio/voice/v024/val/v729.mp3")
    Valeria80s.tc "In THIS dump? They look way too nice for this place."

    scene vf73 with dissolve
    n "She tries on the sunglasses. The fit is perfect. Her mood instantly improves."
    $ voice("<volume 1.32>audio/voice/v024/val/v730.mp3")
    Valeria80s.tc "Oh damn. These are actually cute."
    $ voice("<volume 1.32>audio/voice/v024/val/v731.mp3")
    Valeria80s.tc "Look at me. Desert survivor, fashion icon."
    $ voice("<volume 1.32>audio/voice/v024/val/v732.mp3")
    Valeria80s.tc "Yeah. I'm totally keeping these."

    scene vf74 with dissolve
    n "Music still in her ears, she strolls between the dusty shelves."
    $ voice("<volume 1.32>audio/voice/v024/val/v733.mp3")
    Valeria80s.tc "Okay... what do we have here?"
    $ voice("<volume 1.32>audio/voice/v024/val/v734.mp3")
    Valeria80s.tc "Cereal's overpriced... chips are probably stale... hm."
    $ voice("<volume 1.32>audio/voice/v024/val/v735.mp3")
    Valeria80s.tc "Whatever. I'm in a good mood. Let's see what survives my standards."

    scene vf75 with dissolve
    play sound "audio/sfx/cereal.ogg"
    n "She picks up a box of cereal and a bag of cheese snacks."
    $ voice("<volume 1.32>audio/voice/v024/val/v736.mp3")
    Valeria80s.tc "This'll do. Breakfast of champions... and broke girls."
    $ voice("<volume 1.32>audio/voice/v024/val/v737.mp3")
    Valeria80s.tc "Dad would totally judge my choices... then steal half my chips anyway."

    scene vf75choice with hpunch
    play sound "audio/sfx/cereal.ogg"
    n "She's still picking through the shelves when the side door squeaks open... then slams shut."
    $ voice("<volume 1.32>audio/voice/v024/val/v738.mp3")
    Valeria80s.tc "What was that? Someone else is here?"
    n "For a beat, she hesitates. Stay put and face whoever walked in, or hide first and figure out what she's dealing with."
    
    call v04_3 from _call_v04_3

    scene vf165 with dissolve
    play sound "audio/sfx/keys1.ogg"
    n "She slides into the driver's seat, jamming the key into the ignition."
    n "Bracelets on. Ready to roll."
    $ voice("<volume 1.32>audio/voice/v024/val/v866.mp3")
    Valeria80s.tc "Okay, Petunia or whatever your name is... don't fail me now."

    scene vf166 with hpunch
    play sound "audio/sfx/guncock2.ogg"
    Buck.c "STOP RIGHT THERE YOU THIEVIN' BITCH!!"
    play sound "audio/sfx/driving4.ogg"
    n "The engine sputters... coughs... then roars to life."
    $ voice("<volume 1.32>audio/voice/v024/val/v866a.mp3")
    Valeria80s.tc "YES! She lives! Let's GO!"

    scene vf167 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v867.mp3")
    Valeria80s.c "EAT ME YOU PIECE OF SHIT!!"
    n "She slams the gas and sticks her hand out the window, middle finger high and proud."

    scene vf168 with dissolve
    play sound "audio/sfx/guncock2.ogg"
    Buck.c "Ain't no one steal from ol' [Buck.c] and get away with it!"

    scene vf169 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v868.mp3")
    Valeria80s.c "See you never, old man..."

    scene vf170 with dissolve
    play sound "audio/sfx/gunshot5.ogg"
    n "BANG! A shot rings out. The bullet clips the back of the Beetle."

    stop sound channel "background" fadeout 2.0
    scene vf171 with hpunch
    play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 2.0
    $ voice("<volume 1.32>audio/voice/v024/val/v869.mp3")
    Valeria80s.c "Jesus! He's insane!"
    $ voice("<volume 1.32>audio/voice/v024/val/v870.mp3")
    Valeria80s.c "He's actually trying to kill me!"
    $ voice("<volume 1.32>audio/voice/v024/val/v871.mp3")
    Valeria80s.c "Drive [Valeria80s.short_name], drive!"
    
    scene vf172 with dissolve
    n "She floors it. The old Beetle screams in protest but keeps moving."
    n "The gas station and its owner are soon just a memory in the rearview mirror."

    scene vf173 with dissolve
    play sound "audio/sfx/tape3.ogg"
    n "Finally safe. The gas station is gone. The crazy old man is gone."
    n "She pulls the cassette out of her Walkman, a real smile spreading across her face."
    $ voice("<volume 1.32>audio/voice/v024/val/v872.mp3")
    Valeria80s.tc "Holy shit. I actually did it."

    scene vf174 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    n "She kisses the cassette like it's a lucky charm."
    $ voice("<volume 1.32>audio/voice/v024/val/v873.mp3")
    Valeria80s.tc "[Valeria80s.c]: one. Crazy redneck assholes: zero."


    scene vf175 with dissolve
    n "The desert stretches endlessly ahead. The sun is setting, painting the sky orange and pink."
    n "For the first time today, she actually smiles. A real one."
    $ voice("<volume 1.32>audio/voice/v024/val/v874.mp3")
    Valeria80s.tc "What a fucking day."
    $ voice("<volume 1.32>audio/voice/v024/val/v875.mp3")
    Valeria80s.tc "Broken car. Sleeping in dirt. Satellite from space. Puddle asshole. Crazy redneck with a shotgun."
    $ voice("<volume 1.32>audio/voice/v024/val/v876.mp3")
    Valeria80s.tc "And here I am. Still going. Still breathing."
    $ voice("<volume 1.32>audio/voice/v024/val/v877.mp3")
    Valeria80s.tc "You know what, Dad? Maybe I am more like you than I thought."
    $ voice("<volume 1.32>audio/voice/v024/val/v878.mp3")
    Valeria80s.tc "Stubborn, reckless, and too dumb to quit."
    menu:
        "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
        "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
        "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
        "🎵 Right Here, Right Now":
            play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
        "🎵 Through the Fire":
            play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
        "🎵 Velvet Static":
            play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
        "🎵 Nightdrive":
            play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
    play sound "audio/sfx/cassette2.ogg"
    n "She cranks up the music and rolls down the window, letting the warm desert wind blow through her hair."
    $ voice("<volume 1.32>audio/voice/v024/val/v879.mp3")
    Valeria80s.tc "Boner City, here I come. God, that name is never gonna stop being funny."

    stop sound channel "background" fadeout 2.0
    scene vf176 with dissolve
    $ Celeste80s.unlock_profile()
    play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/motorcycle2.ogg" fadein 1.0
    
    n "Two hours pass since [Valeria80s.c]'s hasty departure from the gas station."
    n "The desert returns to its usual silence: cacti baking, dust settling, nothing moving."
    n "Until a low, guttural rumble cuts through the stillness."
    n "A leather-clad woman on a chopper rolls into the station like she owns the place."

    scene vf177 with dissolve
    n "The massive bike seems weightless under her control as she parks beside the pump."
    n "She dismounts with practiced ease and surveys the shithole before her."
    Celeste80s.c "...Charming."


    stop sound fadeout 2.0
    scene vf178 with dissolve
    n "[Evan.c] spots her from across the lot. His brain immediately short-circuits."
    Evan.tc "Holy shit... now THAT'S a woman. Time to work my magic."
    Evan.tc "Moustache? Check. Sideburns? Thick and manly. Hair? Perfect."
    Evan.tc "She doesn't stand a chance."
    n "Puffing out his chest, he swaggers toward her with all the confidence of a man who's never been rejected."
    n "Or more accurately, a man too stupid to recognize rejection."
    Evan.c "Hey there, beautiful... you got a map? 'Cause I keep getting lost in your eyes, baby-cakes."

    scene vf179 with hpunch
    n "Turning in the blink of an eye, she grabs his crotch in a vice-like grip."
    n "The immediate pressure and sharp pain lifting [Evan.c] onto his tiptoes."
    Celeste80s.c "Classy..."
    Celeste80s.c "Lost in my eyes were you? Strange, considering you've been staring at my ass since I rolled in here."

    scene vf180 with dissolve
    play sound "audio/sfx/choking1.ogg"
    n "Her left hand remains on his crotch. Her grip tightens as she grabs his throat, pinning him to the gas pump behind them."
    Celeste80s.c "What is it with you redneck shits?"
    Celeste80s.c "Must be the inbreeding, huh?"

    scene vf181 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    n "Squeezing with inhuman strength, [Evan.c] squeaks out a small whimper... tears form at the corners of his eyes."
    Celeste80s.c "There a problem hot-shot?"
    Celeste80s.c "I took you for a real man... don't like it rough?"
    Celeste80s.c "That's a real shame. We could've had some fun."

    scene vf182 with dissolve
    Celeste80s.c "(whispering) Listen, and listen well."
    Celeste80s.c "I've got some business to take care of inside."
    Celeste80s.c "When I come back out, I fully expect you to be nowhere in sight."
    n "She gives his now aching crotch a swift, abrupt tug..."
    Celeste80s.c "If you are... I will tear this little thing off and feed it to you."
    Celeste80s.c "We understand each other. Yes?"
    Evan.c "Y-y-yes ma'am... perfectly... crystal clear..."

    stop sound fadeout 2.0
    scene vf183 with dissolve
    n "She releases him. He crumples to the ground like a puppet with cut strings."
    Celeste80s.tc "Pathetic. At least he'll live. More than I can say for some."

    scene vf184 with dissolve
    n "Leaving [Evan.c] whimpering in the dust, she follows the sounds of cursing coming from around back."
    Celeste80s.tc "These fucking hicks. Same inbred bullshit, different trailer park."
    Celeste80s.tc "Let's see if the owner is any smarter than the welcoming committee."

    scene vf185 with dissolve
    play sound "audio/sfx/trash.ogg"
    n "She finds the old man wrestling with garbage bags, muttering to himself."
    Buck.c "Y'all get in there you sonnofabitch! Goddamn thievin' women..."
    Celeste80s.c "Afternoon, old-timer."
    Celeste80s.c "Spare a quick minute?"

    scene vf186 with dissolve
    n "[Buck.c] turns and freezes. The hair on his neck stands up as he takes in the woman before him."
    n "Something in his lizard brain screams danger. He ignores it."
    Buck.c "Well, smack my tits... what have we here?"
    Buck.c "Y'all look like one of them girls from them heavy metal videos."
    Buck.c "That was you rumbling in earlier? Desert got ya lost, missy?"
    Celeste80s.c "Not lost. Looking for someone."
    Celeste80s.c "Someone who came through here. Recently."

    scene vf187 with dissolve
    play sound "audio/sfx/revolvercock.ogg"
    n "Slowly pulling his revolver from the waistband of his pants, [Buck.c] calmly places the barrel between her ample bosom."
    Buck.c "Quite recently ya say? Been like a regular tourist attraction around here lately."
    Buck.c "Might be best if y'all give ol' [Buck.c] a bit more info... about yerself, that is."
    Buck.c "Life in the desert is as dangerous as playing with matches in a swimming pool full of gas."
    Buck.c "I'm sure yer gettin' what I'm sayin' 'bout?"

    scene vf188 with dissolve
    Celeste80s.c "[Buck.c] is it?"
    Celeste80s.c "I'll make this short and sweet for you."
    Celeste80s.c "First, I'm going to assume you've made a mistake pointing that iron between my tits."
    Celeste80s.c "And second, rest assured, you're looking at the most dangerous thing in this desert."
    Celeste80s.c "Unless you wish to find out why that is... I'd suggest you lower your weapon, old man."
    Celeste80s.c "Now... One. Last. Time."
    Celeste80s.c "I'm looking for someone."

    scene vf189 with dissolve
    play sound "audio/sfx/revolvercock.ogg"
    Buck.c "Ain't you just the toughest ol' armadillo shell."
    Buck.c "Hate to say it, slicker, but seems to me the most dangerous thing 'round here is pointed smack dab at yer head."
    Buck.c "Ol' [Buck.c]'s been 'round the chicken coop missy and it ain't too hard to tell when there's a wolf sniffin' fer blood."
    Buck.c "Ain't NO one been 'round here 'cept that idiot boy [Evan.c]."
    Buck.c "I'd suggest you carry 'dem fat ol' titties back to yer machine over there and make yer way wherever yer goin'."
    Buck.c "Real easy to vanish 'round these parts... if yer catching ma drift?"

    scene vf190 with vpunch
    play sound "audio/sfx/damage.ogg"
    n "With the speed of a rattlesnake, [Buck.c]'s wrist buckles as [Celeste80s.c] strikes the loaded gun from his hand."
    n "His confidence quickly gives way to panic as [Celeste80s.c] pushes forward with her assault."

    scene vf191 with vpunch
    play sound "audio/sfx/fall2.ogg"
    Celeste80s.c "Every single time [Buck.c]."
    Celeste80s.c "EVERY SINGLE FUCKING TIME!"
    Celeste80s.c "What is wrong with you and every other degenerate in this godforsaken hell-hole?"
    Celeste80s.c "Where's that renowned 'country hospitality' [Buck.c]?"
    Celeste80s.c "ANSWER ME!!!"

    scene vf192 with dissolve
    n "Knowing he's bitten off more than he can chew, [Buck.c] simply stares dumbfounded at the woman screaming at him."
    Celeste80s.c "All I wanted was a simple answer... and you decided to be a cowboy instead of helping."
    Celeste80s.c "What am I going to do with you [Buck.c]?"
    Celeste80s.c "Just... what... to... do?"

    scene vf193 with dissolve
    n "She pulls out a photograph and shoves it in his face."
    Celeste80s.c "Here's what's going to happen, [Buck.c]."
    Celeste80s.c "You're going to look at this photo. You're going to tell me exactly when this purple-haired little bitch came through."
    Celeste80s.c "And if you lie to me again..."
    Celeste80s.c "You're gonna find out firsthand how easy it is to 'vanish 'round these parts.'"
    Celeste80s.c "We have a deal?"

    scene vf194 with dissolve
    Buck.c "Sure... a plan. I might've seen someone lookin' a bit like that there tart. What's in it for me?"

    scene vf195 with dissolve
    Celeste80s.c "What's in it for you?"
    Celeste80s.c "How about your continued existence?"
    Celeste80s.c "I can end it right now. Just say the word, [Buck.c]."
    Celeste80s.c "Eternal darkness. No more pain. No more lonely nights with your hand and a skin mag."
    Celeste80s.c "Tempting, isn't it? Make your choice. Quickly."

    scene vf196 with dissolve
    Celeste80s.c "Tick tock, [Buck.c]."
    Buck.c "Fine!... fine..."
    Buck.c "Yeah, she was here not two hours ago."
    Buck.c "Robbed me blind, stole my sweet Petunia and took off east."
    Buck.c "Never did say 'zactly where she was motoring off to."
    Celeste80s.c "Petunia? A car I'm guessing? Got a make and color [Buck.c]?"
    Buck.c "It's an old Beetle... old bluish-colored Beetle. Spewing smoke out the back somethin' fierce too."
    Celeste80s.c "Beautiful [Buck.c]! Just beautiful! You get to live another day in your lovely little shit-pit."

    call v04_4 from _call_v04_4

    scene vf222 with vpunch
    play sound "audio/sfx/damage4.ogg"
    n "Without warning, [Celeste80s.c] plants her boot firmly on [Buck.c]'s chest, pinning him to the ground."
    Celeste80s.c "Now. Let's get one thing straight, [Buck.c]."
    Celeste80s.c "This little... encounter? It never happened."

    scene vf223 with dissolve
    n "She presses down harder, making him wheeze."
    Celeste80s.c "You don't talk about me. You don't describe me. You don't even THINK about me."
    Celeste80s.c "If I hear so much as a whisper that you've been running your mouth..."
    Celeste80s.c "I'll come back here and make you disappear. Slowly."
    Celeste80s.c "The desert's a big place, [Buck.c]. Lots of room for shallow graves."
    Buck.c "Y-yes ma'am! Not a peep! [Buck.c] ain't seen nothin'!"
    Celeste80s.c "Smart man. Maybe there's hope for you yet."

    scene vf224 with dissolve
    play sound "audio/sfx/footsteps2.ogg" loop
    n "[Celeste80s.c] turns and walks toward her motorcycle, not bothering to look back."
    n "The desert wind whips through her hair as she surveys the horizon."
    Celeste80s.tc "Two hours head start. Smoking car. Shouldn't be hard to catch up."
    Celeste80s.tc "Run all you want, little girl. You can't outrun me."
    Celeste80s.tc "Your father thought he could hide things from me too. Look how that turned out."
    stop sound fadeout 2.0
    scene vf225 with dissolve
    play sound "audio/sfx/motorcycle.ogg" fadein 1.0
    n "She mounts her chopper in one fluid motion."
    n "The engine roars to life, echoing across the empty desert."
    Celeste80s.tc "Boner City, was it? Cute name."
    Celeste80s.tc "Let's see what daddy left behind for his precious little pumpkin."
    n "With a spray of dust, she tears off down the road, a predator on the hunt."
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf226 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/enginefail.ogg" loop
    $ voice("<volume 1.32>audio/voice/v024/val/v879a.mp3")
    Valeria80s.tc "NO. No—don't you {i}dare{/i}, you goddamn piece of shit car!"
    n "Hours blur into each other. Mile after endless mile of desert road disappears behind her."
    n "The sun bakes everything crispy, then slowly surrenders to a bone-chilling desert night."
    n "And then... Petunia starts coughing. Sputtering. Making sounds no car should ever make."

    stop sound fadeout 2.0
    scene vf227 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v879b.mp3")
    Valeria80s.tc "You have got to be kidding me."
    play sound "audio/sfx/enginefail.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v879c.mp3")
    Valeria80s.tc "Come ON, Petunia. We had a deal."
    $ voice("<volume 1.32>audio/voice/v024/val/v879d.mp3")
    Valeria80s.tc "I stole you fair and square. You get me to Boner City. That was the arrangement."
    n "As if personally offended, the old Beetle gives one final dramatic shudder... and dies."
    $ voice("<volume 1.32>audio/voice/v024/val/v879e.mp3")
    Valeria80s.tc "...You dramatic bitch."

    scene vf228 with dissolve
    play sound "audio/sfx/door8.ogg"
    n "She slams the door open and stares at the smoking hood."
    $ voice("<volume 1.32>audio/voice/v024/val/v879f.mp3")
    Valeria80s.c "ARE YOU KIDDING ME RIGHT NOW?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v879g.mp3")
    Valeria80s.tc "Middle of nowhere. Middle of the night. Not a soul in sight."
    $ voice("<volume 1.32>audio/voice/v024/val/v879h.mp3")
    Valeria80s.tc "This is how horror movies start, [Valeria80s.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v879i.mp3")
    Valeria80s.tc "You're gonna be the girl who dies in the first five minutes because she trusted a car named after a flower."

    scene vf229 with dissolve
    play sound "audio/sfx/search1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v879j.mp3")
    Valeria80s.tc "Okay, deep breath. No point standing here having a spiritual breakdown in the headlights."
    $ voice("<volume 1.32>audio/voice/v024/val/v879k.mp3")
    Valeria80s.tc "Keep moving, [Valeria80s.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v879l.mp3")
    Valeria80s.tc "Life throws lemons? Sure."
    $ voice("<volume 1.32>audio/voice/v024/val/v879m.mp3")
    Valeria80s.tc "At this rate, I'm gonna open a lemonade stand and sell existential crises by the cup."

    scene vf230 with dissolve
    n "With her bags packed and Walkman in place, she starts walking. Again."
    play sound "audio/sfx/footsteps7.ogg" loop
    $ voice("<volume 1.32>audio/voice/v024/val/v880.mp3")
    Valeria80s.tc "Would be nice if life stopped launching lemons at me for, like, five minutes."
    n "With her bags packed and Walkman in place, she surveys her surroundings."
    n "But Nope. Just endless sand and the world's worst sense of humor."
    $ voice("<volume 1.32>audio/voice/v024/val/v881.mp3")
    Valeria80s.tc "Figures."
    
    scene vf231 with dissolve
    n "Moonlight paints the desert silver. Her footsteps are the only sound for miles."
    n "The loneliness hits different at night. Heavier. Colder."
    $ voice("<volume 1.32>audio/voice/v024/val/v882.mp3")
    Valeria80s.tc "Is it too much to ask for ONE thing to go right?"
    $ voice("<volume 1.32>audio/voice/v024/val/v883.mp3")
    Valeria80s.tc "Just one. I'm not greedy."
    $ voice("<volume 1.32>audio/voice/v024/val/v884.mp3")
    Valeria80s.tc "A ride. A phone. A magic portal. Literally anything."

    stop sound fadeout 2.0
    scene vf233 with dissolve
    play sound "audio/sfx/flashlight1.ogg"
    n "Eventually, [Valeria80s.c]'s legs file for divorce and she finally stops, somewhere in the middle of nowhere, in the dark."
    n "The flashlight beam sweeps across nothing. Sand. Rocks. More sand."
    $ voice("<volume 1.32>audio/voice/v024/val/v885.mp3")
    Valeria80s.tc "Surprise, surprise. Desert. More desert. Absolutely nothing."
    $ voice("<volume 1.32>audio/voice/v024/val/v886.mp3")
    Valeria80s.tc "...wait. What was that sound?"
    n "She freezes. Listens. Nothing. Just wind. Probably."
    $ voice("<volume 1.32>audio/voice/v024/val/v887.mp3")
    Valeria80s.tc "Okay, [Valeria80s.short_name]. You need a fire. Now."

    scene vf234 with dissolve
    play sound "audio/sfx/stick1.ogg"
    n "She crouches down, legs shaking, and starts gathering sticks with hands that barely want to cooperate."
    n "Every few seconds, she glances over her shoulder. Something feels wrong."
    $ voice("<volume 1.32>audio/voice/v024/val/v888.mp3")
    Valeria80s.tc "Why do I feel like I'm being watched?"
    $ voice("<volume 1.32>audio/voice/v024/val/v889.mp3")
    Valeria80s.tc "Probably just paranoia. Definitely just paranoia."
    $ voice("<volume 1.32>audio/voice/v024/val/v890.mp3")
    Valeria80s.tc "...but just in case, let's make a big fire."

    scene vf235 with dissolve
    play sound "audio/sfx/stick2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v891.mp3")
    Valeria80s.tc "Alright, that's enough sticks to build a fortress. Or at least keep the monsters away."
    $ voice("<volume 1.32>audio/voice/v024/val/v892.mp3")
    Valeria80s.tc "If anything gets through this, it deserves the meal."
    $ voice("<volume 1.32>audio/voice/v024/val/v893.mp3")
    Valeria80s.tc "...still. Can't shake the feeling something's out there."

    scene vf236 with dissolve
    play sound "audio/sfx/matches1.ogg"
    n "She strikes the match. Once. Twice. Third time's the charm."
    $ voice("<volume 1.32>audio/voice/v024/val/v894.mp3")
    Valeria80s.tc "Please work. Please please please."
    n "Flame catches. The sticks crackle. Light blooms in the darkness."
    $ voice("<volume 1.32>audio/voice/v024/val/v895.mp3")
    Valeria80s.tc "YES. Thank you, universe. Finally."

    scene vf237 with dissolve
    play sound "audio/sfx/campfire.ogg" loop
    n "The fire grows, pushing back the shadows. Warmth seeps into her frozen bones."
    $ voice("<volume 1.32>audio/voice/v024/val/v896.mp3")
    Valeria80s.tc "God, I'm tired."
    
    scene vf238 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v897.mp3")
    Valeria80s.tc "How did everything go so wrong?"
    $ voice("<volume 1.32>audio/voice/v024/val/v898.mp3")
    Valeria80s.tc "A few weeks ago, I had a life. Dad. Friends. Actual food that wasn't dusty gas station garbage."
    $ voice("<volume 1.32>audio/voice/v024/val/v899.mp3")
    Valeria80s.tc "Now look at me. Sleeping in the dirt. Again."
    $ voice("<volume 1.32>audio/voice/v024/val/v900.mp3")
    Valeria80s.tc "Desert fashion, huh? Guess I'm ready for the end of the world."
    $ voice("<volume 1.32>audio/voice/v024/val/v901.mp3")
    Valeria80s.tc "I'd trade my entire makeup bag for a hot shower right now. Maybe even my shoes."

    scene vf239 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v902.mp3")
    Valeria80s.tc "Alright, [Valeria80s.short_name], enough moping."
    $ voice("<volume 1.32>audio/voice/v024/val/v903.mp3")
    Valeria80s.tc "You're tough. You've got this."
    $ voice("<volume 1.32>audio/voice/v024/val/v904.mp3")
    Valeria80s.tc "Just think of something good. Or at least, something not terrible."
    $ voice("<volume 1.32>audio/voice/v024/val/v905.mp3")
    Valeria80s.tc "Like... hot showers. Or pancakes. Or literally anything that isn't sand."
    n "Her thoughts blur and fade as the fire crackles, and sleep finally pulls her under."
    stop sound fadeout 2.0
    scene vf240 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    n "A couple hours slip by. The fire crumbles to ash, and cold sneaks in, curling around her like a bad dream."
    n "But it's not the chill that wakes her. It's that prickly, hair-on-the-back-of-your-neck feeling. She's not alone."
    n "And then—a sound. Low. Guttural. Close."
    n "Too close."
    n "Her eyes snap open."
    scene vf241 with dissolve
    play sound "audio/sfx/wolf1.ogg" loop
    play audio "audio/sfx/flashlight1.ogg"
    n "[Valeria80s.c] jolts awake, heart pounding, and snatches her flashlight like it's a magic wand."
    $ voice("<volume 1.32>audio/voice/v024/val/v906.mp3")
    Valeria80s.tc "What the—"
    n "The beam cuts through the darkness and freezes on yellow eyes. Lots of them."
    n "Wolves. Circling. The fire is dead. She's completely surrounded."
    $ voice("<volume 1.32>audio/voice/v024/val/v907.mp3")
    Valeria80s.c "Oh fuck. Oh fuck oh fuck oh fuck."
    scene vf242 with dissolve
    n "The alpha steps forward: massive, hungry, close enough to smell."
    n "Its lips peel back. Teeth glint. A growl vibrates through her bones."
    $ voice("<volume 1.32>audio/voice/v024/val/v908.mp3")
    Valeria80s.c "Nice doggy. Good doggy. Please don't eat me."
    $ voice("<volume 1.32>audio/voice/v024/val/v909.mp3")
    Valeria80s.c "I taste terrible. I promise. All stress and bad decisions."
    stop sound fadeout 2.0
    scene vf243 with dissolve
    n "A scream rips out of her as she stumbles to her feet, heart pounding in her ears."
    n "She backs away, step by shaky step, eyes locked on the wolves as more shapes slip from the shadows, closing in."
    n "Adrenaline takes over, panic hits the gas, and her body bolts before her mind can catch up."
    n "Run. Just run."

    scene vf244 with vpunch
    play audio "audio/sfx/tackle.ogg"
    n "She runs blindly, fear and hunger and exhaustion tangling in her legs. The world narrows to breath, heartbeat, and the sound of paws behind her."
    n "A sharp pain shoots up her leg as she twists her ankle on a hidden stone, her body finally giving in."

    scene vf245 with dissolve
    n "She stumbles, arms flailing, fighting to stay upright. But the truth hits: if she falls, the wolves will make sure she never stands again."
    stop music fadeout 2.0
    scene vf246 with dissolve
    stop sound fadeout 2.0
    play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
    play audio "audio/sfx/fall2.ogg"
    n "Every stubborn promise, every 'keep going'—gone in a heartbeat. Her head hits rock, pain explodes, and the world vanishes in a rush of howls and darkness."
    n "Nothing but silence follows."

    scene vf247 with dissolve
    n "Miles away, a beat-up truck tears down the empty highway."
    n "Music blasts out the windows, loud enough to put on a concert for the cacti, the critters, and whatever poor ghost lives out here."

    stop sound channel "background" fadeout 2.0
    scene vf248 with dissolve
    play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 2.0
    $ Melody80s.unlock_profile()
    n "Behind the wheel: [Melody80s.c]. Exhausted from work. Singing like no one's listening."
    Melody80s.c "(singing) 🎵 Through the fire! Through the pain!🎵"
    Melody80s.c "(singing) 🎵 I'm the heartbeat in your veins! 🎵"
    Melody80s.c "(singing) YEAAAH!"

    scene vf249 with dissolve
    Melody80s.tc "God, I love this song. Demon Sound never misses."
    Melody80s.tc "Best part of this whole crappy day."
    Melody80s.tc "Late shift, cranky customers, and now this long-ass drive home."
    Melody80s.tc "At least the music's good."

    scene vf250 with dissolve
    play sound "audio/sfx/brake2.ogg"
    Melody80s.tc "Huh… that's weird."
    Melody80s.tc "Pretty sure that car wasn't here before."
    Melody80s.tc "Headlights on, engine off… classic horror movie setup."
    Melody80s.tc "Alright, Melody, time to play hero."

    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf251 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    Melody80s.c "Hello?"
    Melody80s.tc "Either someone panicked, or someone's having the worst night ever."

    scene vf252 with dissolve
    Melody80s.tc "Hope whoever owns this is okay."
    Melody80s.tc "Maybe they caught a ride back to town."
    Melody80s.tc "Wouldn't want anyone stranded out here. Especially after dark. Even I have my limits for adventure."

    scene vf253 with dissolve
    play sound "audio/sfx/driving4.ogg"
    Melody80s.tc "Alright. Back on the road. Eyes peeled."
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf254 with dissolve
    play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 2.0
    Melody80s.tc "This is so weird. Who even uses this road? There's nothing out here but sand, stars, and my questionable life choices..."

    scene vf255 with dissolve
    play sound "audio/sfx/brake2.ogg"
    Melody80s.c "OH MY GOD!!"

    stop sound channel "background" fadeout 2.0
    scene vf256 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/wolf1.ogg"
    play audio "audio/sfx/door8.ogg"
    n "Slamming the brakes, the bizarre scene playing out in front of her seems almost dreamlike."
    n "[Valeria80s.c]'s limp and bloodied body lies prone in the middle of the street as the wolves circle their prey."
    n "Snarls and growls echo across the landscape as they fight over their next meal."
    
    scene vf257 with dissolve
    play sound "audio/sfx/revolvercock.ogg"
    n "[Melody80s.c] snatches her gun from under the seat and hits the road at a dead run."
    n "Fear tries to catch her, but she doesn't let it. The barrel stays steady as she closes the distance."
    Melody80s.c "HEY!!!"
    Melody80s.c "GET OUTTA HERE, YOU MANGEY FLEA-BAGS!!!"

    scene vf258 with dissolve
    play sound "audio/sfx/gunshot2.ogg"
    n "She squeezes the trigger. A single shot shatters the night like thunder."
    n "The blast echoes across the desert. The wolves scatter, startled and fleeing from their stolen prize."
    stop sound fadeout 2.0
    scene vf259 with dissolve
    Melody80s.c "Hey! Hey, can you hear me?"
    Melody80s.c "Don't you dare be dead, okay?"
    n "[Melody80s.c] drops to her knees beside the body. Blood everywhere."

    scene vf260 with dissolve
    n "She checks for a pulse. Her hands are shaking."
    Melody80s.c "Come on, sweetheart. Give me something. Anything."
    Melody80s.tc "She's so cold. Too cold."
    Melody80s.tc "Those fucking wolves..."

    scene vf261 with dissolve
    n "Tears sting her eyes. She pulls the girl close, cradling her head."
    Melody80s.tc "I was too late. I was too fucking late."
    Melody80s.tc "Five minutes earlier and maybe..."
    Melody80s.c "I'm sorry. I'm so sorry, honey."
    n "Nobody should die alone in the dark. Nobody."

    scene vf262 with dissolve
    play sound "audio/sfx/breath.ogg"
    n "And then—a breath. Tiny. Barely there. But real."
    n "[Valeria80s.c]'s chest rises. Falls. Rises again."
    Melody80s.c "HOLY SHIT!"
    Melody80s.c "YOU'RE ALIVE! OH MY GOD, YOU'RE ALIVE!"
    n "[Melody80s.c]'s heart explodes with relief."

    scene vf263 with dissolve
    Melody80s.c "HEY! Stay with me! STAY WITH ME!"
    play sound "audio/sfx/breath.ogg"
    Melody80s.c "That's it! Keep breathing!"
    Melody80s.c "You're gonna be okay! I've got you!"
    n "She's laughing and crying at the same time."

    scene vf264 with dissolve
    Melody80s.c "Stay with me, okay?"
    Melody80s.c "You're safe now. I promise."
    Melody80s.c "Let's get you out of here. Up we go!"
    n "She scoops up the unconscious girl like she weighs nothing."

    scene vf265 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    Melody80s.c "Easy, now. I've got you."
    Melody80s.c "Don't move, I'll be right back."

    scene vf266 with dissolve
    play sound "audio/sfx/revolvercock.ogg"
    Melody80s.tc "Goddamn wolves…"
    Melody80s.tc "Nothing but scavengers."
    Melody80s.tc "Next time it won't be a warning shot."

    scene vf267 with dissolve
    play sound "audio/sfx/footsteps3.ogg" loop
    Melody80s.tc "Okay, let's see where you came from, mystery girl."
    n "She follows the drag marks through the sand. Gun ready. Eyes scanning."
    n "A small campsite appears. Dead fire. Scattered belongings. The scene of someone's worst night."
    Melody80s.tc "Jesus. You were out here all alone."

    stop sound fadeout 2.0
    scene vf268 with dissolve
    play sound "audio/sfx/grab3.ogg"
    n "Distant growls echo through the darkness. The wolves haven't gone far."
    Melody80s.tc "Move fast, [Melody80s.short_name]. Grab everything."
    n "Headphones in the sand. She snatches them up."

    scene vf269 with dissolve
    n "Pink bag. Bracelets. A jacket."
    Melody80s.tc "Okay, little fashionista. Let's get your stuff."
    Melody80s.tc "Sparkly bag... cute bracelets... cassette with hearts on it."
    Melody80s.tc "Girl after my own heart, honestly."
    
    scene vf270 with dissolve
    play sound "audio/sfx/tape1.ogg"
    n "She spots a Walkman in the sand. Picks it up. Peeks inside."
    n "Demon Sound."
    Melody80s.tc "No. Way."
    Melody80s.tc "Demon Sound?! This girl has TASTE!"
    Melody80s.tc "Okay, mystery girl. I officially like you."

    scene vf271 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    n "Arms full of belongings, she hurries back to the truck."
    Melody80s.tc "Whoever you are, mystery girl... you've got good taste."
    Melody80s.tc "Now let's get you somewhere safe."

    scene vf272 with dissolve
    n "Back at the truck. She gently adjusts [Valeria80s.c]'s head on the pink bag."
    Melody80s.c "Still with me, sweetheart?"
    Melody80s.c "Just rest those pretty eyes. I'm getting you out of here."
    Melody80s.c "You're gonna be okay. I won't let anything else happen to you."
    stop sound channel "background" fadeout 2.0
    scene vf273 with dissolve
    play sound "audio/sfx/driving4.ogg"
    Melody80s.tc "I really hope she's okay."
    n "She guns the engine and tears off into the night."
    stop sound fadeout 2.0
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/driving3.ogg" loop
    
    scene vf274 with dissolve
    Melody80s.tc "If I'd left work on time, I never would have found her."
    Melody80s.tc "Those wolves would've had a feast."
    Melody80s.tc "Vicious little monsters."
    Melody80s.tc "Guess being stuck doing overtime wasn't so bad after all."
    Melody80s.tc "Funny how the universe works sometimes."
    stop sound fadeout 2.0
    scene vf275 with dissolve
    play sound "audio/sfx/brake2.ogg"
    n "Finally. Home. The motel glows in the distance like a beacon."
    Melody80s.c "We made it, sweetheart. You're gonna be okay."
    
    scene vf276 with dissolve
    play sound "audio/sfx/door8.ogg"
    n "She scoops up [Valeria80s.c] again, cradling her like something precious."
    Melody80s.c "Alright then... up we go, princess!"
    Melody80s.c "Let's get you inside and figure out what the hell we're dealing with."

    scene vf277 with dissolve
    play sound "audio/sfx/footsteps5.ogg" loop
    n "The motel lights cast long shadows as she carries the unconscious girl toward her apartment."
    Melody80s.c "Good thing you're light. My arms are gonna hate me tomorrow."
    Melody80s.c "But you know what? Worth it."
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf278 with dissolve
    play sound "audio/sfx/door5.ogg"
    n "Warmth hits them like a hug. [Valeria80s.c] shivers in her arms, a good sign. Still fighting."
    Melody80s.c "Hey hey hey... you're safe now."
    Melody80s.c "No more desert. No more wolves. Just me and some questionable first aid skills."
    Melody80s.c "[Melody80s.short_name]'s got you."

    scene vf279 with dissolve
    play sound "audio/sfx/clothtouch.ogg"
    n "She lays [Valeria80s.c] on the couch, propping her head on a pillow."
    Melody80s.c "Alright… here we go."
    Melody80s.c "Much better than a purse, isn't it?"
    Melody80s.c "And DEFINITELY better than lying in the dirt..."

    scene vf280 with dissolve
    Melody80s.c "I've got SO many questions for you, mystery girl."
    Melody80s.c "But you can tell me everything when you're feeling fabulous again."
    Melody80s.c "First... let's make sure you don't die."
    Melody80s.c "Priorities."

    scene vf281 with dissolve
    play sound "audio/sfx/drag1.ogg"
    n "She digs out her first aid kit. Time to play doctor."
    Melody80s.c "Okay. Operation Save The Desert Princess is officially underway."
    Melody80s.c "Let's see what we're dealing with."

    scene vf282 with dissolve
    Melody80s.c "Step one: make sure you don't bleed out on my couch. That would be a real mood killer"

    scene vf283 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "She gently tilts [Valeria80s.c]'s head, examining the wounds."
    Melody80s.c "Okay... nasty cut on your head. That's the big one."
    Melody80s.c "Scrapes everywhere. Bruises. And..."
    n "She spots the bite marks."
    Melody80s.c "Teeth marks. Great. Wolves got a taste before I showed up."
    Melody80s.c "Lucky for you, they didn't get more than a nibble."
    Melody80s.c "Looks like gravity was your biggest enemy tonight."

    scene vf284 with dissolve
    play sound "audio/sfx/syringe.ogg"
    Melody80s.c "Nothing too extreme, thank goodness."
    Melody80s.c "But with all that desert dust, you're definitely getting a shot."

    scene vf285 with dissolve
    play sound "audio/sfx/syringe3.ogg"
    Melody80s.c "Wouldn't look too good, being saved from wolves, only to die from infection."
    Melody80s.c "Little shot of antibiotics and you'll be right as rain."

    scene vf286 with dissolve
    play sound "audio/sfx/syringe2.ogg"
    Melody80s.c "Not sure if you can hear me, but you might feel a tiny pinch."
    Melody80s.c "Aaaand... all done."
    Melody80s.c "You took it like a total rockstar."

    scene vf287 with dissolve
    Melody80s.c "Let's check out this cut."
    Melody80s.c "Not too deep, thank goodness."
    Melody80s.c "But wow, it's already turning all sorts of dramatic colors."
    Melody80s.c "You're gonna have one hell of a headache when you wake up."

    scene vf288 with dissolve
    Melody80s.c "Let's see what other surprises you brought back."
    Melody80s.c "A few little scrapes, some mystery bruises..."
    Melody80s.c "And teeth marks, yikes!"
    Melody80s.c "Guess those wolves weren't fans of your perfume. Or maybe you're just too sweet for their wild taste."

    scene vf289 with dissolve
    play sound "audio/sfx/waterbucket.ogg"
    Melody80s.c "Now that we've stopped you from bleeding all over my furniture, it's time to get you cleaned up."

    scene vf290 with dissolve
    play sound "audio/sfx/sponge.ogg"
    Melody80s.c "You are absolutely caked in dirt, girlie."
    Melody80s.c "What did you do, roll through every cactus in the desert?"
    stop sound fadeout 2.0
    scene vf291 with dissolve
    play sound "audio/sfx/sponge.ogg"
    n "Wiping away the dried blood and dirt, [Melody80s.c]'s breath catches as she finally sees the face underneath."
    Melody80s.c "There we go. All clean."
    Melody80s.c "Oh my..."
    Melody80s.c "Under all that desert disaster... you're absolutely gorgeous, aren't you?"
    Melody80s.tc "Down, [Melody80s.short_name]. She almost died. Not the time."
    stop sound fadeout 2.0
    scene vf292 with dissolve
    play sound "audio/sfx/sit.ogg"
    n "Butterflies flutter in her stomach as she lays [Valeria80s.c] back down."
    Melody80s.tc "Okay, okay. Focus. She needs help, not a crush. Stop drooling."
    Melody80s.c "Alright, mystery girl. Let's get you comfortable."

    scene vf293 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "She tucks [Valeria80s.c] in like she's something precious. Because right now, she is."
    Melody80s.c "There. All cozy."
    Melody80s.c "You just rest, okay? Doctor [Melody80s.short_name]'s got everything under control."
    Melody80s.c "...mostly."

    scene vf294 with dissolve
    n "She lingers for a moment, watching the rise and fall of [Valeria80s.c]'s chest."
    Melody80s.c "If you need anything, I'm right down the hall."
    Melody80s.c "Sweet dreams, mystery girl."
    n "She turns off the light. Pauses at the door."
    Melody80s.c "And hey... don't you dare run off on me."
    Melody80s.c "I didn't just fight wolves and play nurse for you to disappear."

    scene vf295 with dissolve
    n "The hours tick by in the small apartment."
    n "[Valeria80s.short_name]'s eyes slowly creep open."
    n "Warmth. Comfort. The distinct absence of whatever nightmare she just escaped."
    n "All good signs. But where the hell is she?"

    scene vf296 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "Bolting upright, the quick movement sends a sharp pain through her head."
    
    $ voice("<volume 1.32>audio/voice/v024/val/v910.mp3")
    Valeria80s.tc "Jesus!"
    n "Her eyes scan the unfamiliar room, brain scrambling to piece together the last twelve hours."
    $ voice("<volume 1.32>audio/voice/v024/val/v911.mp3")
    Valeria80s.tc "What. The. Actual. Fuck?"
    $ voice("<volume 1.32>audio/voice/v024/val/v912.mp3")
    Valeria80s.tc "Okay, [Valeria80s.short_name]. Think. You were in the desert. Walking. Then... nothing."
    $ voice("<volume 1.32>audio/voice/v024/val/v913.mp3")
    Valeria80s.tc "And now you're... in someone's living room?"
    $ voice("<volume 1.32>audio/voice/v024/val/v914.mp3")
    Valeria80s.tc "Either I got rescued or I'm about to star in a horror movie."

    scene vf297 with dissolve
    play sound "audio/sfx/lighton4.ogg"
    n "She flicks on the light and takes a cautious look around the room. Shadows shrink back, revealing an old arcade machine in the corner."
    $ voice("<volume 1.32>audio/voice/v024/val/v915.mp3")
    Valeria80s.tc "Okay... arcade game. That's a point in the 'not a serial killer' column."
    $ voice("<volume 1.32>audio/voice/v024/val/v916.mp3")
    Valeria80s.tc "Unless they use it to lure victims."
    $ voice("<volume 1.32>audio/voice/v024/val/v917.mp3")
    Valeria80s.tc "God, I watch too many movies."
    $ voice("<volume 1.32>audio/voice/v024/val/v918.mp3")
    Valeria80s.tc "Alright. Stealth mode engaged. Let's see who my mysterious savior is."

    scene vf298 with dissolve
    n "Creeping through the apartment like a very confused burglar, she slips into a little hallway."
    n "A soft, floral perfume drifts from an open door. Definitely a girl's place."
    n "She pauses in the doorway, heart pounding."
    $ voice("<volume 1.32>audio/voice/v024/val/v919.mp3")
    Valeria80s.tc "Okay. Moment of truth. Please don't be a creepy old lady with a knife collection."
    scene vf299 with dissolve
    play sound "audio/sfx/lighton4.ogg"
    n "She flicks on the light."
    $ voice("<volume 1.32>audio/voice/v024/val/v920.mp3")
    Valeria80s.c "HEY!"
    $ voice("<volume 1.32>audio/voice/v024/val/v921.mp3")
    Valeria80s.c "WAKEY WAKEY!"

    scene vf300 with hpunch
    Melody80s.c "OH. MY. GOD!!!!"
    Melody80s.c "YOU'RE AWAKE!"
    Melody80s.c "FINALLY! I was literally LOSING my MIND!"

    scene vf301 with vpunch
    play sound "audio/sfx/hug1.ogg"
    Melody80s.c "Oh my god oh my god oh my god..."
    Melody80s.c "Get over here RIGHT NOW!"
    n "Before [Valeria80s.short_name] can react, she's wrapped in a bear hug that could crush a small car."
    Melody80s.c "You would NOT believe how worried I was!"
    $ voice("<volume 1.32>audio/voice/v024/val/v922.mp3")
    Valeria80s.tc "Okay. Definitely not a serial killer. Serial killers don't hug this enthusiastically."

    scene vf302 with dissolve
    Melody80s.c "I can't believe you're up and walking around!"
    Melody80s.c "When I found you on the road, I thought you were TOAST."
    Melody80s.c "Like, actual toast. The burnt kind nobody wants."
    Melody80s.c "And the wolves... and all that blood... it was like a horror movie, but with better hair."
    Melody80s.c "Did I mention I was worried? Because I was WORRIED."
    $ voice("<volume 1.32>audio/voice/v024/val/v923.mp3")
    Valeria80s.c "Wait, hold on. On the ROAD? And... WOLVES?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v924.mp3")
    Valeria80s.c "I don't remember any wolves! Last thing I remember is walking... and then nothing!"

    scene vf303 with dissolve
    Melody80s.c "Oh my gosh, listen to me ramble. You probably think I'm nuts."
    Melody80s.c "I'm just... really, REALLY glad you're okay."
    Melody80s.c "Okay, quick version: driving home, saw your car on the side of the road. Super cute beetle, by the way."
    Melody80s.c "Little further up, there you were. Middle of the road. Wolves circling you like you were the main course at an all-you-can-eat buffet."
    Melody80s.c "So I did what any reasonable girl would do. Pulled out my gun and started blasting!"
    Melody80s.c "Scared those mangy fleabags right back to the hills."
    Melody80s.c "Then I scooped you up and brought you here."
    Melody80s.c "I'm [Melody80s.c], by the way. Sorry if I freaked you out."
    $ voice("<volume 1.32>audio/voice/v024/val/v925.mp3")
    Valeria80s.c "Wait... you have a GUN?"
    Melody80s.c "Sweetie, this is the desert. Everyone has a gun."

    scene vf304 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v926.mp3")
    Valeria80s.c "I... wow. Thank you, [Melody80s.c]. Seriously."
    $ voice("<volume 1.32>audio/voice/v024/val/v927.mp3")
    Valeria80s.c "I don't remember much after the car died. Just walking... and walking... and more walking."
    $ voice("<volume 1.32>audio/voice/v024/val/v928.mp3")
    Valeria80s.c "Then apparently becoming wolf appetizer."
    $ voice("<volume 1.32>audio/voice/v024/val/v929.mp3")
    Valeria80s.c "I'm [Valeria80s.short_name]. Well, [Valeria80s.c]. But friends call me [Valeria80s.short_name]."
    Melody80s.c "[Valeria80s.short_name]! I love it! My friends call me [Melody80s.short_name]."
    Melody80s.c "And we are definitely friends now. I mean, I did save you from becoming wolf dinner."
    Melody80s.c "That's like, instant best friend status."
    $ voice("<volume 1.32>audio/voice/v024/val/v930.mp3")
    Valeria80s.c "Haha, fair enough. Um... [Melody80s.short_name]? Any chance you could, uh..."
    $ voice("<volume 1.32>audio/voice/v024/val/v931.mp3")
    Valeria80s.c "Cover... {i}those{/i}... up?"

    scene vf305 with dissolve
    Melody80s.c "Hmm? Those?"
    n "She glances down at her very exposed chest."
    Melody80s.c "Oh! OH. {i}Those{/i}. Right. Sorry, I got a little... carried away."
    $ voice("<volume 1.32>audio/voice/v024/val/v932.mp3")
    Valeria80s.c "Excited?"
    Melody80s.c "...Very."
    Melody80s.tc "Play it cool, [Melody80s.short_name]. You're being weird."

    scene vf306 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v933.mp3")
    Valeria80s.c "Sorry, I'm just... processing. A lot."
    $ voice("<volume 1.32>audio/voice/v024/val/v934.mp3")
    Valeria80s.c "Last thing I remember is the car dying. Then walking until my legs gave out completely."
    $ voice("<volume 1.32>audio/voice/v024/val/v935.mp3")
    Valeria80s.c "Everything after that is just a big, sparkly blur."
    $ voice("<volume 1.32>audio/voice/v024/val/v936.mp3")
    Valeria80s.c "I wake up in a stranger's house, find out I was almost wolf chow, and somehow I'm still in one piece."

    scene vf307 with hpunch
    n "A surge of pain crashes through her skull. The room spins, colors swirling at the edges."
    $ voice("<volume 1.32>audio/voice/v024/val/v937.mp3")
    Valeria80s.c "Ugh, my head. Everything's spinning."

    scene vf308 with dissolve
    Melody80s.c "Come here, I've got you."
    Melody80s.c "Easy. You're safe here."
    Melody80s.c "Your brain took a pretty nasty knock. Give those scrambled eggs time to settle."
    Melody80s.c "My house is your house."
    Melody80s.c "Now lay your pretty butt back down in this bed."
    Melody80s.c "Way better than breaking your back on that old couch out there."

    scene vf309 with dissolve
    Melody80s.c "Alright, I'll be in the living room if you need anything, just yell. I've got superhero hearing."
    Melody80s.c "Try to get some rest, okay? I promise the couch isn't nearly as comfy as this bed, so you're getting the royal treatment."
    Melody80s.c "Need a bad joke or a midnight snack? I'm your girl."
    Melody80s.c "Rest easy. No wolves, no dust bunnies, just sweet dreams."
    scene vf310 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v938.mp3")
    Valeria80s.c "[Melody80s.short_name], I... I don't even know what to say."
    $ voice("<volume 1.32>audio/voice/v024/val/v939.mp3")
    Valeria80s.c "You literally saved my life. That's not something I can just..."
    Melody80s.c "Shhhh. None of that. You can thank me by not dying in my bed."
    $ voice("<volume 1.32>audio/voice/v024/val/v940.mp3")
    Valeria80s.c "Deal."
    $ voice("<volume 1.32>audio/voice/v024/val/v941.mp3")
    Valeria80s.c "And [Melody80s.short_name]? Thank you. Really. For everything."

    scene vf311 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Melody80s.c "You don't have to thank me. Saving pretty girls from wolves is literally my Tuesday."
    Melody80s.c "Try to rest now. I'll be right here."

    scene vf312 with dissolve
    Melody80s.c "Sweet dreams, pumpkin."
    Melody80s.tc "Pumpkin? Really, [Melody80s.short_name]?"
    Melody80s.tc "Whatever. She's cute. It fits. Shut up, brain."

    scene vf313 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    n "Before the door even clicks shut, [Valeria80s.c] is already sinking back into sleep."
    n "Warm. Safe. And for the first time in days, not afraid of what morning might bring."

    scene vf314 with dissolve
    n "Warm sun streams through the bedroom window, gently pulling [Valeria80s.short_name] up from deep sleep."
    n "Something delicious drifts through the apartment like a silent alarm clock, reminding her, brutally, how hungry she is."
    n "Relief washes over her as she blinks awake, the worst of last night's pain faded to a dull ache."
    $ voice("<volume 1.32>audio/voice/v024/val/v941h.mp3")
    Valeria80s.tc "Okay. Still alive. Still not eaten. And something smells AMAZING."

    scene vf315 with dissolve
    play sound "audio/sfx/dooropen.ogg"
    Melody80s.c "Gooood morniiiiing, sleeping beauty!"
    Melody80s.c "How's the head? Scale of one to 'hit by a truck'?"
    Melody80s.c "Take your time. Shake off those cobwebs."
    Melody80s.c "But when you're ready, there's food. {i}So{/i} much food. Come eat with me!"
    $ voice("<volume 1.32>audio/voice/v024/val/v941a.mp3")
    Valeria80s.c "Mmm... morning, gorgeous."
    $ voice("<volume 1.32>audio/voice/v024/val/v941b.mp3")
    Valeria80s.c "Head's at a solid 'got kicked by a mule' which is honestly an improvement."
    $ voice("<volume 1.32>audio/voice/v024/val/v941c.mp3")
    Valeria80s.c "Let me try to tame this hair and I'll be out in a sec."
    $ voice("<volume 1.32>audio/voice/v024/val/v941d.mp3")
    Valeria80s.c "And wow, you weren't kidding. I'm absolutely starving. That smell is pure torture!"

    stop sound fadeout 2.0
    scene vf316 with dissolve
    n "[Valeria80s.short_name] stretches on the bed, sunlight warming her face."
    n "The room's nothing fancy, but it feels like a five-star hotel after the desert."
    n "She runs a hand through her disaster hair, still half-convinced she's dreaming."
    $ voice("<volume 1.32>audio/voice/v024/val/v941e.mp3")
    Valeria80s.tc "Okay. Cute apartment. Cuter girl. Amazing smells. Either I died and this is heaven, or my luck finally turned around."

    scene vf317 with dissolve
    n "A few minutes pass while [Valeria80s.c] gathers her thoughts and tries to make sense of the new reality: alive, indoors, and somehow not in a wolf's stomach."
    n "[Melody80s.c] is at the stove, stirring something with the confidence of someone who knows exactly what they're doing."
    $ voice("<volume 1.32>audio/voice/v024/val/v941f.mp3")
    Valeria80s.c "Okay, that smells INSANE, [Melody80s.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v941g.mp3")
    Valeria80s.c "I might actually pass out again but from hunger this time."

    scene vf318 with dissolve
    Melody80s.c "Really? You think so?"
    Melody80s.c "I'm still deciding if it's perfect... or if I should throw myself into the desert for dishonoring my mother's recipe."
    Melody80s.c "Culinary excellence is a heavy burden, [Valeria80s.short_name]."

    scene vf319 with dissolve
    Melody80s.c "Here, taste test. Be honest."
    Melody80s.c "And I mean HONEST. Not 'oh it's fine' honest."
    Melody80s.c "I need 'this is the best thing I've ever tasted' or 'you've committed a crime against food' honest."

    scene vf320 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v942.mp3")
    Valeria80s.c "Okay, what IS it though? I've literally never smelled anything like this."
    Melody80s.c "Don't you worry your pretty face about what it is."
    Melody80s.c "A chef never spills her secrets."
    Melody80s.c "Just tell me if it makes you swoon."

    scene vf321 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v943.mp3")
    Valeria80s.c "Hehe, okay okay..."
    $ voice("<volume 1.32>audio/voice/v024/val/v944.mp3")
    Valeria80s.c "You're not secretly trying to poison me, right?"
    $ voice("<volume 1.32>audio/voice/v024/val/v945.mp3")
    Valeria80s.c "After the week I've had, I wouldn't even be surprised."
    Melody80s.c "Oh hush. None of that."
    Melody80s.c "Now open wide before I spoon-feed you like a stubborn toddler."


    scene vf322 with dissolve
    play sound "audio/sfx/lollipop.ogg"
    n "[Valeria80s.c] brings the warm sauce to her lips, tasting it carefully at first, then going back for more."
    n "Watching her, [Melody80s.c]'s heart gives a stupid little flutter she absolutely did not ask for."
    Melody80s.tc "Oh my... she's gorgeous."
    Melody80s.tc "Nope. Not the time, [Melody80s.short_name]."
    Melody80s.tc "Play it cool, Melody. Play it cool."

    scene vf323 with hpunch
    Valeria80s.c "I... I..." #NO VOICE
    $ voice("<volume 1.32>audio/voice/v024/val/v947.mp3")
    Valeria80s.c "Okay. Wow."
    $ voice("<volume 1.32>audio/voice/v024/val/v948.mp3")
    Valeria80s.c "That's amazing, [Melody80s.short_name]."
    $ voice("<volume 1.32>audio/voice/v024/val/v949.mp3")
    Valeria80s.c "I don't think I've ever tasted anything this good."

    scene vf324 with dissolve
    play sound "audio/sfx/mix2.ogg"
    Melody80s.c "You're not just saying that to butter me up?"
    $ voice("<volume 1.32>audio/voice/v024/val/v950.mp3")
    Valeria80s.c "I literally cannot lie right now. It's THAT good."
    Melody80s.c "Alriiiight... I accept your worship."
    Melody80s.c "Feel free to build a shrine in my honor."
    $ voice("<volume 1.32>audio/voice/v024/val/v951.mp3")
    Valeria80s.c "I might actually."

    scene vf325 with dissolve
    Melody80s.c "Alright! Let's eat!"
    Melody80s.c "All that work saving your cute butt last night made me hungry, too."
    Melody80s.c "Here you go…"

    scene vf326 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v952.mp3")
    Valeria80s.c "Cute butt? Heh... I'll take it."
    $ voice("<volume 1.32>audio/voice/v024/val/v953.mp3")
    Valeria80s.c "Seriously, I can't thank you enough for what you did."
    $ voice("<volume 1.32>audio/voice/v024/val/v954.mp3")
    Valeria80s.c "If it weren't for you, I'd probably be wolf chow."
    $ voice("<volume 1.32>audio/voice/v024/val/v955.mp3")
    Valeria80s.c "Which is a TERRIBLE way to go, by the way."

    scene vf327 with dissolve
    Melody80s.c "Oh, it was nothing."
    Melody80s.c "Okay, it wasn't nothing. I was TERRIFIED. But also running on adrenaline and spite."
    Melody80s.c "Honestly though? Feels like fate."
    Melody80s.c "We had a huge table show up late at the restaurant, so I was cooking until midnight."
    Melody80s.c "If I'd left on time, I'd have been home dreaming while you were out there becoming a wolf snack."

    scene vf328 with dissolve
    n "They settle onto the couch, an old TV flickering in the corner, the kind you have to smack to get a clear picture."
    Melody80s.c "So you see? Universe works in weird ways."
    Melody80s.c "Sometimes the shitty customers who won't leave are actually saving someone's life."
    Melody80s.c "...I'm still gonna hate them, but now I hate them SLIGHTLY less."

    scene vf329 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v956.mp3")
    Valeria80s.c "Wait, you're a chef? Like, an actual chef?"
    $ voice("<volume 1.32>audio/voice/v024/val/v957.mp3")
    Valeria80s.c "Why are you out here in the middle of nowhere instead of some fancy city restaurant?"
    $ voice("<volume 1.32>audio/voice/v024/val/v958.mp3")
    Valeria80s.c "This food is INSANELY good."

    scene vf330 with dissolve
    Melody80s.c "Well… that's a bit of a long story."
    Melody80s.c "But you've got a face that makes a girl want to spill her guts."
    Melody80s.c "When I was little, my mom had a really bad accident. Ended up paralyzed."
    Melody80s.c "My dad... he always needed someone to blame, and I was right there."
    Melody80s.c "Once he decided it was my fault, nothing could change his mind."
    Melody80s.c "Things got rough. Then they got worse."
    Melody80s.c "Every day was 'if it wasn't for you'—over and over like a broken record stuck on the worst song ever written."

    scene vf331 with dissolve
    play sound "audio/sfx/fork1.ogg"
    Melody80s.c "Years of that. The guilt. The blame. The... other stuff."
    n "She trails off, but her eyes say more than words could."
    Melody80s.c "Then Mom passed. Complications. That was... the worst day of my life."
    Melody80s.c "Still is, if I let myself think about it too long."

    scene vf332 with dissolve
    Melody80s.c "After she died, I just... crumbled."
    Melody80s.c "Felt useless. Worthless. Like I didn't deserve to take up space."
    Melody80s.c "And my dad? He blamed me for everything. Her paralysis, her death… even my damn shadow on the wall."
    n "[Valeria80s.short_name] sets down her fork, heart aching for this girl she just met."
    $ voice("<volume 1.32>audio/voice/v024/val/v959.mp3")
    Valeria80s.tc "God. And I thought MY life was a mess."

    scene vf333 with dissolve
    Melody80s.c "One morning I woke up and realized I had two options."
    Melody80s.c "Stay and keep being his punching bag… or leave and see if I could find something better."
    Melody80s.c "Nothing was keeping me there. Not anymore."
    Melody80s.c "So I packed up that morning, stuck my thumb out, and said 'anywhere west.'"
    Melody80s.c "Ended up here. Middle of the desert."
    Melody80s.c "And you know what?"
    Melody80s.c "It's quiet. And quiet doesn't hit you."

    scene vf334 with dissolve
    play sound "audio/sfx/hug1.ogg"
    n "Before she even knows what she's doing, [Valeria80s.short_name] is across the couch and pulling [Melody80s.c] into her arms."
    $ voice("<volume 1.32>audio/voice/v024/val/v960.mp3")
    Valeria80s.c "Oh, [Melody80s.short_name]. Come here, you."

    scene vf335 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v961.mp3")
    Valeria80s.c "You listen to me."
    $ voice("<volume 1.32>audio/voice/v024/val/v962.mp3")
    Valeria80s.c "You are NOT useless. You are NOT worthless."
    $ voice("<volume 1.32>audio/voice/v024/val/v963.mp3")
    Valeria80s.c "That man was wrong. About everything. Every single goddamn thing."

    scene vf336 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v964.mp3")
    Valeria80s.c "You're my hero, okay? MY hero."
    $ voice("<volume 1.32>audio/voice/v024/val/v964a.mp3")
    Valeria80s.c "You saved my life. Literally. With wolves and everything."
    $ voice("<volume 1.32>audio/voice/v024/val/v964b.mp3")
    Valeria80s.c "That's not something a worthless person does."
    $ voice("<volume 1.32>audio/voice/v024/val/v964c.mp3")
    Valeria80s.c "That's something a badass does."
    stop sound fadeout 2.0
    scene vf337 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    n "She plants a soft kiss on [Melody80s.c]'s cheek."
    $ voice("<volume 1.32>audio/voice/v024/val/v965.mp3")
    Valeria80s.c "Leaving was the bravest thing you could've done."
    $ voice("<volume 1.32>audio/voice/v024/val/v966.mp3")
    Valeria80s.c "And look at you now. Amazing cook. Amazing person. Amazing friend."
    $ voice("<volume 1.32>audio/voice/v024/val/v967.mp3")
    Valeria80s.c "I've known you for like twelve hours and I'd already fight someone for you."
    Melody80s.tc "Oh god. I'm gonna cry. Don't cry, [Melody80s.short_name]. Keep it together."

    scene vf338 with dissolve
    Melody80s.c "Thank you, [Valeria80s.short_name]. That might be the nicest thing anyone's ever said to me."
    n "A soft silence settles between them, warm and a little teary."
    Melody80s.c "ALRIGHT! Enough sad girl hours. We're done with that."
    Melody80s.c "You know what this apartment needs? Music. LOUD music."
    Melody80s.c "Can't have feelings if you're dancing too hard to think!"
    scene vf339 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v968.mp3")
    Valeria80s.c "Now THAT is a philosophy I can get behind."
    $ voice("<volume 1.32>audio/voice/v024/val/v969.mp3")
    Valeria80s.c "Hit me with your best shot!"

    scene vf340 with dissolve
    Melody80s.c "Any preferences? Actually, wait, don't tell me."
    Melody80s.c "I already know EXACTLY what we need."

    scene vf341 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ Valeria80s.add_item("valdisc")
    Melody80s.c "I've got JUST the thing!"

    scene vf342 with dissolve
    Melody80s.c "You're gonna TOTALLY love it!"
    menu:
        "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
        "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
        "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
        "🎵 Right Here, Right Now":
            play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
        "🎵 Through the Fire":
            play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
        "🎵 Velvet Static":
            play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
        "🎵 Nightdrive":
            play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0 
    play sound "audio/sfx/recordplayer.ogg"
    scene vf343 with dissolve
    n "The music explodes through the apartment and [Melody80s.c] is GONE."
    n "Hips swaying, arms up, moving like the beat was written specifically for her body."
    Melody80s.c "This is what I'm talking about!"
    Melody80s.c "Dancing makes EVERYTHING better!"

    scene vf344 with dissolve
    Melody80s.c "Get up here, you big goof!"
    Melody80s.c "You can't leave me dancing alone like some kind of weirdo!"
    Melody80s.c "Move that cute butt!"

    scene vf345 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v970.mp3")
    Valeria80s.c "Hahaha, you're absolutely INSANE!"
    $ voice("<volume 1.32>audio/voice/v024/val/v971.mp3")
    Valeria80s.c "I love it!"
    n "She joins in, breakfast fork still in hand because priorities."

    scene vf346 with dissolve
    n "The music swallows them whole. Nothing exists except the beat and their ridiculous, joyful flailing."
    n "[Valeria80s.c]'s fork becomes a microphone. The living room becomes her stage."
    Melody80s.c "Damn girl! You got moves!"
    Melody80s.c "Let's see it! Shake that booty!"

    scene vf347 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v972.mp3")
    Valeria80s.c "Look who's talking, Miss Hips-Don't-Lie!"
    $ voice("<volume 1.32>audio/voice/v024/val/v973.mp3")
    Valeria80s.c "Now quit dancing and open wide!"
    n "She shoves a forkful of pasta toward [Melody80s.c]'s face."

    scene vf348 with dissolve
    n "They dance and eat and laugh like they've been best friends for years instead of hours."
    n "The sad stuff stays outside, locked out by sheer force of joy."
    n "For a little while, nothing hurts. Nothing's scary. Nothing's broken."
    n "Just two girls, good music, and the kind of connection that feels like coming home."

    scene vf349 with dissolve
    Melody80s.c "Phew!"
    Melody80s.c "Oh my god! That was amazing!!"
    Melody80s.c "This band totally rocks!"
    Melody80s.c "Come on, I've got a surprise for you!"

    scene vf350 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v974.mp3")
    Valeria80s.c "With you? Where are we going...?"
    Melody80s.c "Ah ah ah... told you, it's a surprise!"
    Melody80s.c "Come on... move that cute caboose!"

    scene vf351 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v975.mp3")
    Valeria80s.c "Sooooo?"
    $ voice("<volume 1.32>audio/voice/v024/val/v976.mp3")
    Valeria80s.c "Don't leave me hangin'... where's this surprise of yours?"
    Melody80s.c "Patience, grasshopper! Just... one... second..."
    Melody80s.c "Aaaaand..."

    scene vf352 with dissolve
    play sound "audio/sfx/search1.ogg"
    Melody80s.c "VOILA!!"
    Melody80s.c "Welcome to [Melody80s.short_name]'s Boutique of Abandoned Fashion!"
    $ voice("<volume 1.32>audio/voice/v024/val/v977.mp3")
    Valeria80s.c "Oh. My. GOD."
    $ voice("<volume 1.32>audio/voice/v024/val/v978.mp3")
    Valeria80s.c "[Melody80s.short_name]! Where did all of this COME FROM?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v979.mp3")
    Valeria80s.c "This is like... a whole STORE!"
    stop sound fadeout 2.0
    scene vf353 with dissolve
    play sound "audio/sfx/search1.ogg"
    Melody80s.c "Guess I forgot to mention it earlier: I also work as a housekeeper at the motel a few miles down the road."
    Melody80s.c "People forget their stuff all the time."
    Melody80s.c "And trust me, I'm not just talking about clothes, either. Some of it is just... wow."
    stop sound fadeout 2.0
    scene vf354 with dissolve
    Melody80s.c "We hold onto everything for a week or two. Policy."
    Melody80s.c "But this is the middle of NOWHERE. Nobody drives an hour to get their forgotten shirt."
    Melody80s.c "So after two weeks... finder's keepers!"
    Melody80s.c "Welcome to my kingdom."

    scene vf355 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v980.mp3")
    Valeria80s.c "This is INCREDIBLE! I'm officially dying of jealousy!"
    $ voice("<volume 1.32>audio/voice/v024/val/v981.mp3")
    Valeria80s.c "My closet back home looks like a sad garage sale compared to this!"
    $ voice("<volume 1.32>audio/voice/v024/val/v982.mp3")
    Valeria80s.c "You've got like... actual nice things!"

    scene vf356 with dissolve
    Melody80s.c "Not ALL of it is cute, though. Fair warning."
    Melody80s.c "You would NOT believe the stuff people bring on vacation."
    Melody80s.c "Some of it is just... ew."
    scene vf357 with dissolve
    play sound "audio/sfx/eat4.ogg"
    Melody80s.c "Let's just say I've seen things that can't be unseen."
    stop sound fadeout 2.0
    scene vf358 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Melody80s.c "Okay, try on that blue one on the bed!"
    Melody80s.c "I've been dying to see someone rock it. I think it's gonna look AMAZING on you."

    scene vf359 with dissolve
    Melody80s.c "Hey... so what's YOUR story? What brought you all the way out here?"
    Melody80s.c "Because walking through the desert alone is either really brave or really crazy."
    Melody80s.c "And I've done both so I'm not judging."

    scene vf360 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v983.mp3")
    Valeria80s.c "Honestly? I was terrified the whole time."
    $ voice("<volume 1.32>audio/voice/v024/val/v984.mp3")
    Valeria80s.c "But I didn't have a choice. It's just me now."
    $ voice("<volume 1.32>audio/voice/v024/val/v985.mp3")
    Valeria80s.c "I'm heading to Boner City. Took a little detour courtesy of a broken car and some hungry wildlife."
    $ voice("<volume 1.32>audio/voice/v024/val/v986.mp3")
    Valeria80s.c "You know how it is. Life says 'here's your plan' and the universe says 'that's cute, watch this.'"

    scene vf361 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Melody80s.c "Boner City? What's in Boner City?"
    $ voice("<volume 1.32>audio/voice/v024/val/v987.mp3")
    Valeria80s.c "My dad's last request. He left me something there, apparently."
    Melody80s.c "Oh babe... I'm sorry. Were you two close?"

    scene vf362 with dissolve
    $ Valeria80s.add_item("valjacket2")
    $ voice("<volume 1.32>audio/voice/v024/val/v988.mp3")
    Valeria80s.c "Yeah. Really close. After my mom died, we were all each other had."
    $ voice("<volume 1.32>audio/voice/v024/val/v989.mp3")
    Valeria80s.c "He leaned on me more than I leaned on him, honestly."
    $ voice("<volume 1.32>audio/voice/v024/val/v990.mp3")
    Valeria80s.c "But we got through it. Together."
    $ voice("<volume 1.32>audio/voice/v024/val/v991.mp3")
    Valeria80s.c "Now I'm supposed to meet his lawyers about some inheritance or something."
    $ voice("<volume 1.32>audio/voice/v024/val/v992.mp3")
    Valeria80s.c "No idea what it is. Knowing Dad, it's either really important or really weird."

    scene vf363 with hpunch
    Melody80s.c "Inheritance?! Oooooh! Are you secretly a RICH GIRL?"
    Melody80s.c "Am I in the presence of royalty?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v993.mp3")
    Valeria80s.c "Haha! I WISH! If I was rich, dealing with that creepy old man at the gas station would've been SO much easier."

    scene vf364 with dissolve
    Melody80s.c "Creepy old man? Oh, you MUST be talking about [Buck.c]."
    n "[Melody80s.c] puts on her best redneck impression."
    Melody80s.c "Well now missy, y'all ain't from 'round here, is ya?"
    Melody80s.c "Ol' [Buck.c] gonna fix y'all up REAL nice. If yer catchin' ma drift."
    n "Both girls burst into laughter."
    $ voice("<volume 1.32>audio/voice/v024/val/v994.mp3")
    Valeria80s.c "Oh my GOD that's perfect! That's EXACTLY what he sounds like!"
    Melody80s.c "Don't mind him. He's harmless... mostly. Just... very much a product of this wasteland."

    scene vf365 with dissolve
    Melody80s.c "Okay, fashion emergency! Gimme that gorgeous leg of yours."

    scene vf366 with dissolve
    play sound "audio/sfx/belt.ogg"
    Melody80s.c "Voilà! Perfect."
    Melody80s.c "You're officially a heartbreaker now."

    scene vf367 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v995.mp3")
    Valeria80s.c "Well?"
    $ voice("<volume 1.32>audio/voice/v024/val/v996.mp3")
    Valeria80s.c "What do you think?"

    scene vf368 with dissolve
    Melody80s.c "Oh. My. GOD."
    Melody80s.c "You look absolutely delicious! Like, I could just eat you up!"

    Melody80s.c "Seriously, babe. You are stunning. This outfit was made for you."
    Melody80s.c "Okay, hold on. My turn. I need to get dressed before I faint from all this beauty."

    scene vf369 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v997.mp3")
    Valeria80s.c "No rush! I'm just over here, drooling over this food and your closet."
    $ voice("<volume 1.32>audio/voice/v024/val/v998.mp3")
    Valeria80s.c "Seriously, how do you have this many cute things in the middle of a desert?"
    $ voice("<volume 1.32>audio/voice/v024/val/v999.mp3")
    Valeria80s.c "This is witchcraft. Fashion witchcraft."

    scene vf370 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Melody80s.c "A girl's gotta be prepared for ANYTHING!"
    Melody80s.c "Desert heat, dance floor, surprise wolf attack, unexpected hot guest..."
    Melody80s.c "I've got a look for every occasion."

    scene vf371 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    Melody80s.c "And don't even get me started on my club outfits!"
    Melody80s.c "You should see me when the disco ball hits!"

    scene vf372 with dissolve
    play sound "audio/sfx/search1.ogg"
    Melody80s.c "And for those nights when I want to drive someone wild... well, I have a few secrets stashed away."

    scene vf373 with dissolve
    Melody80s.c "Tonight though? I'm thinking flirty, fun, and just a TOUCH of trouble."
    Melody80s.c "The perfect 'watch out, here we come' energy."

    scene vf374 with dissolve
    $ Valeria80s.add_item("valjacket1")
    play sound "audio/sfx/dressup.ogg"
    Melody80s.c "Almost ready... no peeking!"
    Melody80s.c "Okay, jacket's on... gloves are on..."

    scene vf375 with dissolve
    Melody80s.c "And... the finishing touch!"

    scene vf376 with dissolve
    Melody80s.c "Alright, get ready to have your mind blown. Turn around!"
    Melody80s.c "Well? Am I hot or am I hot?"

    scene vf377 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1000.mp3")
    Valeria80s.c "Oh my god, you're a total goddess! Those gloves, those glasses... I'm obsessed!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1001.mp3")
    Valeria80s.c "You look like you just stepped out of a music video."
    $ voice("<volume 1.32>audio/voice/v024/val/v1002.mp3")
    Valeria80s.c "I can't believe I get to hang out with you."

    scene vf378 with dissolve
    Melody80s.c "Badass is the word you're looking for. And now you're my partner in crime."
    Melody80s.c "Alright! Let's HIT THE ROAD!"
    Melody80s.c "Adventure's calling and we look TOO good to stay inside!"

    scene vf379 with dissolve
    play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
    $ voice("<volume 1.32>audio/voice/v024/val/v1003.mp3")
    Valeria80s.c "So where exactly are we heading, Miss Adventure?"
    Melody80s.c "Not far! Just my favorite spot when I need to unwind."
    Melody80s.c "Good drinks. Amazing food. Even better music."
    Melody80s.c "Perfect place for a couple of certified BAD BITCHES. Hehe!"

    scene vf380 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1004.mp3")
    Valeria80s.c "That sounds like EXACTLY what I need right now."
    $ voice("<volume 1.32>audio/voice/v024/val/v1005.mp3")
    Valeria80s.c "Oh! Let me check my bags real quick. Haven't looked since you saved my life."
    $ voice("<volume 1.32>audio/voice/v024/val/v1006.mp3")
    Valeria80s.c "You don't mind, right? Just wanna make sure everything survived."

    scene vf381 with dissolve
    Melody80s.c "Course not, babe! Take your time."
    Melody80s.c "Actually, we should probably bring your stuff inside."
    Melody80s.c "The desert looks empty, but things have a funny way of growing legs and walking off."

    scene vf382 with dissolve
    play sound "audio/sfx/grab3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1006a.mp3")
    Valeria80s.c "Good idea. Not like I have anything worth stealing, but still."
    Melody80s.c "Here are the keys. Toss them inside for me, yeah? I'll be in the truck."
    $ voice("<volume 1.32>audio/voice/v024/val/v1007.mp3")
    Valeria80s.tc "Okay... everything's here. Thank goodness for small miracles."
    $ voice("<volume 1.32>audio/voice/v024/val/v1008.mp3")
    Valeria80s.tc "Oh, right. These too."
    n "Zipping up her bags and dropping them by the apartment door, [Valeria80s.c] makes her way back to the truck."

    scene vf383 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1009.mp3")
    Valeria80s.tc "Official badass bitch."
    $ voice("<volume 1.32>audio/voice/v024/val/v1010.mp3")
    Valeria80s.tc "Alright. Time to hit the club."
    scene vf384 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1011.mp3")
    Valeria80s.c "Well? Hot or what?"
    Melody80s.c "Girl, in that outfit you could wear a garbage bag and still be smokin' hot!"
    Melody80s.c "Now buckle up, baby! It's GO TIME!"

    scene vf385 with dissolve
    Melody80s.c "Any requests?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1012.mp3")
    Valeria80s.c "Nope! Up to you, captain!"
    menu:
        "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 We're analog kids in a digital life 🎵"
            Melody80s.c "🎵 Cassette rewind 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 Running from ghosts made of smoke and rust. 🎵"
            Melody80s.c "🎵 Hope keeps burning in your bones tonight... 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
            play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 Every mile feels wrong 🎵"
            Melody80s.c "🎵 Without you here tonight 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 Right Here, Right Now":
            play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 No future, no past—just this spark 🎵"
            Melody80s.c "🎵 Right here, right now, light up the dark 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 Through the Fire":
            play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 Through the fire, through the pain, 🎵"
            Melody80s.c "🎵 I'm the heartbeat in your veins. 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 Velvet Static":
            play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 Neon shadows on her skin, flicker like the sins we're in... 🎵"
            Melody80s.c "🎵 City's sleeping, but I'm wide, driving blind through blood-red lights... 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."
        "🎵 Nightdrive":
            play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
            play sound "audio/sfx/cassette2.ogg"
            scene vf386 with dissolve
            play sound "audio/sfx/driving4.ogg"
            Melody80s.c "WOOOOO HOOOOOO!"
            Melody80s.c "AND WE'RE OFF!"
            Melody80s.c "Tonight is gonna be LEGENDARY, I can feel it!"
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf387 with dissolve
            play sound "audio/sfx/driving3.ogg" channel "background" loop fadein 1.0
            n "Desert blurs past the windows in shades of orange and purple."
            n "[Valeria80s.short_name] watches the landscape roll by, her chest feeling lighter than it has in days."
            n "After everything—the breakdown, the wolves, the near-death experience—maybe things really do happen for a reason."
            n "Maybe getting stranded in the desert was the universe's weird way of introducing her to exactly who she needed."
            $ voice("<volume 1.32>audio/voice/v024/val/v1013.mp3")
            Valeria80s.tc "I almost died like three times in the last forty-eight hours."
            $ voice("<volume 1.32>audio/voice/v024/val/v1014.mp3")
            Valeria80s.tc "And somehow I'm sitting here, with a really cool girl, heading to a bar."
            $ voice("<volume 1.32>audio/voice/v024/val/v1015.mp3")
            Valeria80s.tc "Life is WEIRD."

            scene vf388 with dissolve
            Melody80s.c "Hey... you awake over there?"
            Melody80s.c "You look like you're carrying the whole world on your shoulders."
            $ voice("<volume 1.32>audio/voice/v024/val/v1016.mp3")
            Valeria80s.c "Hmm? Me? Never."
            $ voice("<volume 1.32>audio/voice/v024/val/v1017.mp3")
            Valeria80s.c "I'm just taking it all in. Happy to be here... with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1018.mp3")
            Valeria80s.tc "Say something normal, [Valeria80s.short_name]. Don't be a weirdo."
            Melody80s.c "PERFECT! Me too babe!"
            Melody80s.c "OKAY! Help me hit this high note! Ready?!"
            scene vf389 with dissolve
            Valeria80s.c "🎵 Night drive — no turning back. 🎵"
            Melody80s.c "🎵 Or maybe I'm crazy and I'm off the track. 🎵"
            n "Miles slip by, the cab filled with music and terrible but enthusiastic singing."
            n "They trade stories between songs, little pieces of past and future stitched together like a quilt."
            n "Somewhere along the way, it stops feeling like hanging out with someone new."
            n "It starts feeling like hanging out with someone who's always been there."


    stop sound channel "background" fadeout 2.0
    scene vf390 with dissolve
    play sound "audio/sfx/night.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/brake2.ogg"
    Melody80s.c "PHEW! Finally here! My ass is TOTALLY numb!"
    Melody80s.c "I always forget how far this place is. Worth it though!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1018a.mp3")
    Valeria80s.c "Okay, wow. WOW."
    $ voice("<volume 1.32>audio/voice/v024/val/v1018b.mp3")
    Valeria80s.c "All the lights! All the PEOPLE! I did NOT expect this!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1018c.mp3")
    Valeria80s.c "What is this place? It's like a whole little city!"

    stop sound fadeout 2.0
    scene vf391 with dissolve
    play sound "audio/sfx/footsteps6.ogg"
    Melody80s.c "Right?! It's kind of amazing!"
    Melody80s.c "Restaurants, bars, shopping, even a casino if you're feeling lucky!"
    Melody80s.c "But OUR destination is that little hole-in-the-wall right over there."
    Melody80s.c "I can already TASTE the drinks. Let's GO!"
    call screen transition_screen(_("A COZY LITTLE BAR, TUCKED AWAY FROM THE WORLD...")) with dissolve

    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene vf392 with dissolve
    play sound "audio/sfx/footsteps4.ogg"
    play audio "audio/sfx/door3.ogg"
    Melody80s.c "I come here literally EVERY time I'm in town."
    Melody80s.c "You're gonna absolutely LOVE it."
    Melody80s.c "The bartender's a total sweetheart."

    stop sound fadeout 2.0
    scene vf393 with dissolve
    play sound "audio/sfx/footsteps4.ogg"
    Melody80s.c "Pro tip: flash a smile, show a little cleavage..."
    Melody80s.c "And we'll be drinking on the house tonight, girlie!"
    Melody80s.c "Just follow my lead."
    stop sound fadeout 2.0
    scene vf394 with dissolve
    Celeste80s.c "Good evening, ladies. Looking absolutely radiant tonight."
    Celeste80s.c "What can I get you?"
    Melody80s.c "Hey there! Is Jonah not working tonight? Haven't seen him in ages!"
    Celeste80s.c "No, not tonight. He called in earlier. Something about a... {i}sharp{/i} pain."
    Celeste80s.c "Very sudden. Very unfortunate."
    Melody80s.c "Aw, that sucks! Hope he's okay!"
    Melody80s.c "I'll have a vodka tonic, please!"
    Melody80s.c "Oh! And a basket of those amazing onion rings!"
    Melody80s.c "They go straight to my hips but I don't even CARE!"
    Celeste80s.c "Lovely. And what about you, blue eyes?"

    scene vf395 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1018d.mp3")
    Valeria80s.c "Same for me, please."
    $ voice("<volume 1.32>audio/voice/v024/val/v1018e.mp3")
    Valeria80s.c "Skip the rings though. Gotta maintain this figure somehow."

    scene vf396 with dissolve
    Celeste80s.c "Two vodka tonics. One basket of rings."
    Celeste80s.c "Coming right up."

    scene vf397 with dissolve
    Celeste80s.c "Tell you what, ladies..."
    Celeste80s.c "You both look like you're ready to have a VERY good time tonight."
    Celeste80s.c "How about I make those doubles? No extra charge."
    Celeste80s.c "And the next round's on the house. Sound good?"


    scene vf398 with dissolve
    Melody80s.c "Good?! That's AMAZING!"
    Melody80s.c "Hear that, [Valeria80s.short_name]? Freebies already!"
    Melody80s.c "Tonight's gonna be EPIC! I told you this place was the best!"
    Melody80s.c "We gotta pace ourselves though. Vodka always hits me like a truck."

    scene vf399 with dissolve
    play sound "audio/sfx/knife1.ogg" 
    Celeste80s.c "[Valeria80s.short_name], is it?"
    Celeste80s.c "Your friend has good advice. Things can get pretty... {i}dangerous{/i} around here."
    Celeste80s.c "Especially for a couple of pretty young things like yourselves."
    Celeste80s.c "Do be careful out there."

    scene vf400 with dissolve
    play sound "audio/sfx/cutting2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1018f.mp3")
    Valeria80s.c "Um. Yeah. We'll keep that in mind. Thanks for the... advice."
    $ voice("<volume 1.32>audio/voice/v024/val/v1019.mp3")
    Valeria80s.tc "Okay. THAT was weird. The way she said my name..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1020.mp3")
    Valeria80s.tc "And that knife thing. Way too much eye contact."
    $ voice("<volume 1.32>audio/voice/v024/val/v1021.mp3")
    Valeria80s.tc "Something is VERY off about this lady."

    call screen transition_screen(_("8 MINUTES EARLIER")) with dissolve

    play sound "audio/sfx/night.ogg" channel "background" loop fadein 2.0
    scene vf401 with dissolve
    play sound "audio/sfx/motorcycle2.ogg" 
    n "[Celeste80s.c] pulls into town just minutes after the girls exit the truck."
    n "She's been tracking her prey for days now. And her patience is running thin."
    Celeste80s.tc "Finally. Got you, you slippery little bitch."
    Celeste80s.tc "Soon I can leave this godforsaken desert and go back to civilization."
    Celeste80s.tc "Now... where are you headed?"

    scene vf401a with dissolve
    n "Jumping off the bike, [Celeste80s.c] quickly makes her way within earshot of the two giggling girls."
    Melody80s.c "...head over for a few drinks and a bite to eat..."
    Melody80s.c "But FIRST! I HAVE to show you this outfit in the shop across the street!"
    Melody80s.c "Like, O.M.G., it's SO cute! Just wait!"
    Melody80s.c "Just wait till you see it!"

    scene vf402 with dissolve
    play sound "audio/sfx/footsteps6.ogg"
    n "As the girls cross the street, [Celeste80s.c] scopes out their destination."
    Celeste80s.tc "A bar. How convenient."
    Celeste80s.tc "Enjoy your little shopping trip. I'll be waiting."

    scene vf403 with dissolve
    n "The girls' laughter fades as [Celeste80s.c] makes her way through the alley behind the bar."
    n "Crouching in the shadows, she waits."
    n "The back door slams open. A bartender struggles with an overloaded garbage bag."
    Bartender.c "Motherfuckin' heavy-ass..."
    Celeste80s.c "Perfect timing."

    scene vf404 with dissolve
    play sound "audio/sfx/knife1.ogg" 
    n "A steak knife glints in the alley debris. [Celeste80s.c]'s fingers wrap around it."
    n "That familiar coldness settles over her like an old friend."
    Celeste80s.tc "Almost too easy..."

    scene vf405 with dissolve
    Celeste80s.tc "Nothing personal, sweetness."
    Celeste80s.tc "Wrong place. Wrong time. Wrong night."
    
    call screen transition_screen(_("PRESENT")) with dissolve
    stop sound channel "background" fadeout 2.0
    scene vf407 with dissolve
    play sound "audio/sfx/glass2.ogg" 
    Celeste80s.c "Here we go, ladies."
    Celeste80s.c "Two double vodka tonics to kick your night off right!"

    scene vf408 with dissolve
    play sound "audio/sfx/cupdrop.ogg" 
    Celeste80s.c "And your rings... crispy and delicious."
    Celeste80s.c "Shouldn't drink on an empty stomach. Trust me."
    Celeste80s.c "That'll be sixteen bucks even."

    scene vf409a with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Melody80s.c "Sixteen bucks?"
    Melody80s.c "See? Told ya [Valeria80s.short_name]... this place is the BEST!"
    
    scene vf409b with dissolve
    play sound "audio/sfx/money4.ogg"
    Melody80s.c "Now where did I... ah!"
    Melody80s.c "Here we go! Emergency bar funds!"
    Melody80s.c "You wouldn't BELIEVE what I can fit in here."
    
    stop sound fadeout 2.0
    scene vf410 with dissolve
    play sound "audio/sfx/money1.ogg"
    Melody80s.c "Keep the change! And keep those drinks COMING!"
    Melody80s.c "We're celebrating tonight!"

    stop sound fadeout 2.0
    scene vf411 with dissolve
    n "As they find a cozy spot in the back, [Valeria80s.short_name] can't shake the weird feeling."  
    $ voice("<volume 1.32>audio/voice/v024/val/v1022.mp3")
    Valeria80s.c "[Melody80s.short_name]... did you pick up on that?"
    Melody80s.c "Hm? On what, babe?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1023.mp3")
    Valeria80s.c "On HER. The bartender."
    $ voice("<volume 1.32>audio/voice/v024/val/v1024.mp3")
    Valeria80s.c "She didn't seem a little... I don't know... OFF to you?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1025.mp3")
    Valeria80s.c "Like it was physically painful for her to smile?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1026.mp3")
    Valeria80s.c "And the way she said my name... like she already KNEW it."

    scene vf412 with dissolve
    Melody80s.c "Nah, babe. Don't overthink it."
    Melody80s.c "Most of the locals around here are like that. Trust me."
    Melody80s.c "You'd be a little weird too if you were stuck in the desert your whole life."
    Melody80s.c "Pretty sure the sun cooks their brains a little."
    Melody80s.c "...Including mine, probably."

    scene vf413 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1027.mp3")
    Valeria80s.c "Yeah... you're probably right. I'm just being paranoid."
    $ voice("<volume 1.32>audio/voice/v024/val/v1028.mp3")
    Valeria80s.c "SO! What's the story with this place?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1029.mp3")
    Valeria80s.c "Seems more like a hangout for old-timers and lifelong locals."
    $ voice("<volume 1.32>audio/voice/v024/val/v1030.mp3")
    Valeria80s.c "Not that I'm complaining. It's got character."

    scene vf414 with dissolve
    Melody80s.c "Oh, it's TOTALLY like that! Like, EXACTLY like that!"
    Melody80s.c "Not the fanciest spot in town, but it's got this charm I LOVE!"
    Melody80s.c "Plus! They've got a TON of games! Pool, darts, arcade..."
    Melody80s.c "And the food? Chef's kiss. Literally."
    Melody80s.c "Kinda checks all the boxes for me, you know?"

    scene vf415 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1031.mp3")
    Valeria80s.c "Yeah, I get it! It's got that cozy, hidden gem kind of vibe."
    $ voice("<volume 1.32>audio/voice/v024/val/v1032.mp3")
    Valeria80s.c "Plus, can't beat cheap drinks."
    $ voice("<volume 1.32>audio/voice/v024/val/v1033.mp3")
    Valeria80s.c "Thanks for dragging me out, [Melody80s.short_name]. I really needed this."
    $ voice("<volume 1.32>audio/voice/v024/val/v1034.mp3")
    Valeria80s.c "After the week I've had, getting drunk and eating fried food is basically doctor's orders."
    Melody80s.c "Told ya you'd love it!"

    scene vf416 with dissolve
    Melody80s.c "Now! What do you say we get the blood pumping?"
    Melody80s.c "How about we hit a couple arcade games?"
    Melody80s.c "Fair warning though... I'll try to go easy on you."
    Melody80s.c "But I make NO promises."

    scene vf417 with dissolve
    play sound "audio/sfx/lollipop.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1035.mp3")
    Valeria80s.c "Uh huh."
    $ voice("<volume 1.32>audio/voice/v024/val/v1036.mp3")
    Valeria80s.c "Sure you will."
    n "[Valeria80s.short_name] sucks on her lemon wedge, eyes narrowing."
    $ voice("<volume 1.32>audio/voice/v024/val/v1037.mp3")
    Valeria80s.tc "Oh, you have NO idea what you're getting yourself into, sweetheart."

    scene vf418 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    Melody80s.c "Don't give me that look, missy!"
    Melody80s.c "I'm being NICE! This is for your own good!"
    Melody80s.c "I am literally UNBEATABLE at pretty much everything in here."
    Melody80s.c "Especially air hockey. I don't think I've EVER lost."
    Melody80s.c "We should probably start with something easier so you don't cry in public."

    scene vf419 with hpunch
    $ voice("<volume 1.32>audio/voice/v024/val/v1038.mp3")
    Valeria80s.c "Oh, you are SO on!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1039.mp3")
    Valeria80s.c "I'm gonna wipe that smug little smile RIGHT off your cute face, missy!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1040.mp3")
    Valeria80s.c "Air hockey? BRING IT."

    scene vf420 with dissolve
    Melody80s.c "Oooooh!! I LOVE that fire, babe!"
    Melody80s.c "Tell you what... let's make this INTERESTING."
    Melody80s.c "A little wager to spice things up?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1041.mp3")
    Valeria80s.c "I'm listening. What do I get when I destroy you?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1042.mp3")
    Valeria80s.c "And think carefully, because your butt is about to meet my foot."

    scene vf421 with dissolve
    Melody80s.c "Promises, promises!"
    Melody80s.c "You don't scare me one bit, babe."
    Melody80s.c "Alright, let's see what we've got..."
    Melody80s.c "(scanning the bar) ... got it!"

    scene vf422 with dissolve
    play sound "audio/sfx/gulp3.ogg"
    Melody80s.c "The loser has to go on a date with Mr. Moustache over there."
    Evan80s.c "BUUURRRRPPPP"

    scene vf423 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1043.mp3")
    Valeria80s.c "Oh... god."
    $ voice("<volume 1.32>audio/voice/v024/val/v1044.mp3")
    Valeria80s.tc "Is that... is that the SAME guy who splashed me on the road?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1045.mp3")
    Valeria80s.tc "Of COURSE it is. The universe hates me."
    $ voice("<volume 1.32>audio/voice/v024/val/v1046.mp3")
    Valeria80s.c "You know what? FINE. Sucks to be you, [Melody80s.short_name]!"

    scene vf424 with dissolve
    Melody80s.c "Ha! Bold words!"
    Melody80s.c "And as the WINNER, I..."
    n "She continues scanning, searching for the prize."

    scene vf425 with dissolve
    Melody80s.c "...I will take THAT fine specimen of a man on a date!"
    Melody80s.c "Sound fair?"

    scene vf426 with dissolve
    Melody80s.c "Just no hard feelings when I absolutely DESTROY you, okay?"
    Melody80s.c "I warned you, babe. I am LITERALLY the best air hockey player in this entire desert."
    Melody80s.c "Maybe the whole state!"
    Melody80s.c "You actually don't stand a chance."

    scene vf427 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1047.mp3")
    Valeria80s.c "Pick. Up. Your. Paddle."
    $ voice("<volume 1.32>audio/voice/v024/val/v1048.mp3")
    Valeria80s.c "Less talking. More losing."
    $ voice("<volume 1.32>audio/voice/v024/val/v1049.mp3")
    Valeria80s.c "It's GO TIME, sweetheart!"

    scene vf428 with dissolve
    Melody80s.c "Just to make things fair, you can go first."
    Melody80s.c "I might even use my opposite hand... just to even things out!"

    scene vf429 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1050.mp3")
    Valeria80s.c "Girl, you do whatever you think's gonna help."
    $ voice("<volume 1.32>audio/voice/v024/val/v1051.mp3")
    Valeria80s.c "You might want to ask someone to join you though."
    $ voice("<volume 1.32>audio/voice/v024/val/v1052.mp3")
    Valeria80s.c "I think you're gonna need an extra hand." 

    scene vf430 with dissolve
    Melody80s.c "Ooooooh!! Look at her! My sweet, sweet [Valeria80s.short_name] getting all FEISTY!"
    Melody80s.c "Oh, I love this energy!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1053.mp3")
    Valeria80s.c "Nothing to do with feisty, babe. Did I forget to mention something earlier?"
    Melody80s.c "Oh? What's that?"

    scene vf431 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1054.mp3")
    Valeria80s.c "I always win."
    n "Her smile is absolutely predatory."

    scene vf432 with dissolve
    n "With a flick of her wrist, the puck fires off [Valeria80s.short_name]'s paddle."
    n "It ricochets off the side boards and slams into the back of [Melody80s.short_name]'s goal."
    play sound "audio/sfx/airhockey1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1055.mp3")
    Valeria80s.c "One zip."
    $ voice("<volume 1.32>audio/voice/v024/val/v1056.mp3")
    Valeria80s.c "What was that about being the best?"

    scene vf433 with dissolve
    play sound "audio/sfx/airhockey2.ogg"
    n "[Melody80s.short_name]'s initial shock quickly hardens into razor-sharp focus."
    n "What follows is a battle for the ages."
    n "Each rally seems endless. Neither girl giving an inch."
    n "This stopped being casual and friendly about thirty seconds ago."
    n "This is WAR."

    scene vf434 with dissolve
    play sound "audio/sfx/airhockey3.ogg"
    n "Minute after minute, the brutal pace continues."
    n "Both girls are sweating, panting, completely lost in the competition."
    Melody80s.c "Gettin'... tired yet, babe?"
    Melody80s.c "(panting) 'Cause I could do this... ALL NIGHT!"
    Melody80s.c "Just... warming up!"

    scene vf435 with dissolve
    play sound "audio/sfx/airhockey1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1057.mp3")
    Valeria80s.c "Tired? (panting) Not even CLOSE!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1058.mp3")
    Valeria80s.c "Still waiting for this... (panting) legendary player you keep... bragging about!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1059.mp3")
    Valeria80s.c "Thought you said you were... the BEST?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1060.mp3")
    Valeria80s.c "'Cause right now you're... looking pretty AVERAGE!"

    scene vf436 with dissolve
    play sound "audio/sfx/airhockey2.ogg"
    Melody80s.c "(panting) Didn't want to... hurt your feelings... is all!"
    Melody80s.c "Just... waiting for the... (panting) right moment to... FINISH YOU!"
    Melody80s.c "You're going DOWN, purple-hair!"

    scene vf437 with dissolve
    play sound "audio/sfx/airhockey3.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1061.mp3")
    Valeria80s.c "I was... (panting) thinking the... exact... same... thing!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1062.mp3")
    Valeria80s.c "Let's end this! (panting) Next point... WINS!"

    call v04_5 from _call_v04_5

    play sound "audio/sfx/night2.ogg" channel "background" loop fadein 2.0
    play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 1.0
    scene vf438valwin40yes45 with dissolve
    n "From a distance, [Celeste80s.c] watches the scene unfold, hidden in the shadows."
    Celeste80s.tc "Mmmmm... saucy little sluts."
    Celeste80s.tc "I'd love to show those tarts a thing or two."

    scene vf438valwin40yes46 with dissolve
    play sound "audio/sfx/dressup.ogg"
    n "[Valeria80s.c] and [Melody80s.c] get dressed, sharing soft laughter and playful glances."
    n "Somehow during the chaos, they've swapped outfits, with [Valeria80s.short_name] now sporting [Melody80s.short_name]'s pink jacket."
    $ voice("<volume 1.32>audio/voice/v024/val/v1271.mp3")
    Valeria80s.c "Okay, be honest. How do I look in pink?"
    Melody80s.c "Honestly? Like you stole it from someone with WAY better fashion sense."
    $ voice("<volume 1.32>audio/voice/v024/val/v1272.mp3")
    Valeria80s.c "Excuse me?! I'm ROCKING this!"
    Melody80s.c "Sure you are, babe. Sure you are."

    scene vf438valwin40yes47 with dissolve
    n "[Melody80s.c] pauses, a mischievous glint in her eye as she looks at [Valeria80s.c]."
    Melody80s.c "Sooooo... before we head back..."
    Melody80s.c "What if I told you this night doesn't HAVE to end just yet?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1273.mp3")
    Valeria80s.c "Oh? And what exactly is that devious little brain of yours cooking up?"
    Melody80s.c "Devious?! Me?! I am INSULTED!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1274.mp3")
    Valeria80s.c "Uh huh. Spill it, troublemaker."

    scene vf438valwin40yes48 with dissolve
    n "[Melody80s.c] gestures toward the old bikes parked nearby, grinning ear to ear."
    Melody80s.c "What do you say we 'borrow' those beauties over there..."
    Melody80s.c "And I give you the grand moonlit tour of this fine establishment of a town?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1275.mp3")
    Valeria80s.c "'Borrow?' [Melody80s.short_name], that's called STEALING."
    Melody80s.c "It's only stealing if we don't bring them back! Which we TOTALLY will!"
    Melody80s.c "Probably."
    $ voice("<volume 1.32>audio/voice/v024/val/v1276.mp3")
    Valeria80s.c "You're a terrible influence, you know that?"
    Melody80s.c "And yet here you are, still hanging out with me."
    $ voice("<volume 1.32>audio/voice/v024/val/v1277.mp3")
    Valeria80s.c "...Fine. Let's do it. But if we get arrested, I'm blaming you."
    Melody80s.c "Deal!"

    scene vf438valwin40yes49 with dissolve
    play sound "audio/sfx/bicycle.ogg"
    play audio "audio/sfx/bicyclehorn2.ogg"
    n "[Valeria80s.c] and [Melody80s.c] hop onto the bikes, their laughter echoing into the night."
    $ voice("<volume 1.32>audio/voice/v024/val/v1278.mp3")
    Valeria80s.c "Oh my god, this feels like being a kid again!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1279.mp3")
    Valeria80s.c "Okay tour guide, where to first?"
    Melody80s.c "Wherever the wind takes us, my dear!"
    Melody80s.c "Now pedal faster, slowpoke! Adventure awaits!"

    scene vf438valwin40yes50 with dissolve
    play sound "audio/sfx/bicycle3.ogg"
    play audio "audio/sfx/bicyclehorn3.ogg"
    n "The night air is cool and electric as they pedal side by side, the city lights flickering behind them."
    n "Hidden in the shadows nearby, [Celeste80s.c] watches the two girls pass by, completely unnoticed."
    Celeste80s.tc "Enjoy your little joyride while you can, lovebirds."
    n "[Valeria80s.c] glances over at [Melody80s.c], grinning, her hair wild in the wind."

    scene vf438valwin40yes51 with dissolve
    play sound "audio/sfx/bicycle2.ogg" loop
    Melody80s.c "Sooooo... ready for a race, [Valeria80s.short_name]?"
    Melody80s.c "Or are you chicken?"
    Melody80s.c "Bawk bawk bawk!"
    n "[Melody80s.c] grins, waggling her eyebrows, her hands poised on the handlebars."
    $ voice("<volume 1.32>audio/voice/v024/val/v1280.mp3")
    Valeria80s.c "Oh, you did NOT just cluck at me."
    $ voice("<volume 1.32>audio/voice/v024/val/v1281.mp3")
    Valeria80s.c "You're gonna regret that, missy!"
    Melody80s.c "Big talk from someone who's about to eat my dust!"

    scene vf438valwin40yes52 with dissolve
    play audio "audio/sfx/bicyclehorn2.ogg"
    Melody80s.c "SEE YA, SUCKER!"
    Melody80s.c "Catch me if you can!!"
    n "Without warning, [Melody80s.c] shoots ahead, pedaling furiously, her laughter echoing down the empty street."
    $ voice("<volume 1.32>audio/voice/v024/val/v1282.mp3")
    Valeria80s.c "Wha—YOU CHEATER!!"

    scene vf438valwin40yes53 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1283.mp3")
    Valeria80s.c "Oh my GOD! I can't believe you!!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1284.mp3")
    Valeria80s.c "Get back here!!"
    n "[Valeria80s.c] stands on her pedals, determined, and gives chase, the two weaving between pools of streetlight."

    scene vf438valwin40yes54 with dissolve
    play audio "audio/sfx/bicyclehorn3.ogg"
    n "Both girls race down the empty streets, wheels rattling, hair flying."
    n "[Valeria80s.c] surges ahead, glancing back with a wicked grin."
    $ voice("<volume 1.32>audio/voice/v024/val/v1285.mp3")
    Valeria80s.c "Ha! Who's the slowpoke NOW?!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1286.mp3")
    Valeria80s.c "I'm UNSTOPPABLE, baby!"

    scene vf438valwin40yes55 with dissolve
    play audio "audio/sfx/bicyclehorn2.ogg"
    Melody80s.c "Unstoppable?! HA! Don't make me laugh!"
    Melody80s.c "You're about to get SMOKED, purple-hair!"
    n "[Melody80s.c] pumps her legs harder, catching up and playfully bumping [Valeria80s.c]'s bike."
    $ voice("<volume 1.32>audio/voice/v024/val/v1287.mp3")
    Valeria80s.c "Hey! No contact! That's cheating!"
    Melody80s.c "All's fair in love and bike races, babe!"

    scene vf438valwin40yes56 with dissolve
    play sound "audio/sfx/bicycle4.ogg"
    play audio "audio/sfx/bicyclehorn3.ogg"
    n "The girls jostle back and forth, neither willing to give an inch."
    n "[Melody80s.c]'s smile widens as an idea pops into her head."
    Melody80s.c "Ahhhh!!!"
    stop sound fadeout 2.0

    scene vf438valwin40yes57 with dissolve
    play sound "audio/sfx/fall2.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1288.mp3")
    Valeria80s.c "[Melody80s.short_name]!!!"
    n "[Valeria80s.c] slams on her brakes, heart pounding, and leaps off her bike."

    scene vf438valwin40yes58 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1289.mp3")
    Valeria80s.c "[Melody80s.short_name]!!!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1290.mp3")
    Valeria80s.c "Oh my god! [Melody80s.short_name]!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1291.mp3")
    Valeria80s.c "Answer me! Are you okay?!?"
    n "[Melody80s.c] lies sprawled on the pavement, eyes squeezed shut, lips twitching."

    scene vf438valwin40yes59 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1292.mp3")
    Valeria80s.c "I'm sorry! I'm so sorry!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1293.mp3")
    Valeria80s.c "I just get so stupidly competitive sometimes!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1294.mp3")
    Valeria80s.c "I didn't mean to—"
    n "She kneels beside [Melody80s.c], voice trembling, hands hovering helplessly."

    scene vf438valwin40yes60 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1295.mp3")
    Valeria80s.c "...Please, babe. I'm begging you."
    $ voice("<volume 1.32>audio/voice/v024/val/v1296.mp3")
    Valeria80s.c "Just... say something. Anything!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1297.mp3")
    Valeria80s.tc "No no no no no. This can't be happening."
    n "[Melody80s.c] stays perfectly still, milking the moment for every last drop."

    scene vf438valwin40yes61 with hpunch
    n "Suddenly, [Melody80s.c]'s eyes flutter open and she bursts into a dramatic imitation of [Valeria80s.c]'s panicked voice."
    Melody80s.c "{i}(mocking){/i} Oh no! Please, [Melody80s.short_name]!"
    Melody80s.c "{i}(mocking){/i} Please wake up!"
    Melody80s.c "{i}(mocking){/i} Please don't die, [Melody80s.short_name]!"
    Melody80s.c "Hahahaha! What, you think I'm made of sugar?"
    Melody80s.c "Get over here, silly girl!"
    n "[Valeria80s.c] lets out a relieved laugh, then pounces, tickling [Melody80s.c] until she squeals."

    scene vf438valwin40yes62 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1298.mp3")
    Valeria80s.c "Why you sneaky little—"
    $ voice("<volume 1.32>audio/voice/v024/val/v1299.mp3")
    Valeria80s.c "I literally thought you were DEAD!"
    Melody80s.c "That's what you get for leaving me in your dust, 'Miss Unstoppable.'"
    $ voice("<volume 1.32>audio/voice/v024/val/v1300.mp3")
    Valeria80s.c "You called me a slowpoke!"
    Melody80s.c "And I'd do it again. Now come here, you speed demon."
    n "Before she can protest, [Melody80s.c] pulls her down into a deep, passionate kiss."

    scene vf438valwin40yes63 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    Melody80s.c "Mmm... love you, you competitive weirdo."
    $ voice("<volume 1.32>audio/voice/v024/val/v1301.mp3")
    Valeria80s.c "Love you too, you dramatic little actress."
    stop sound fadeout 2.0
    n "They collapse together, breathless and giddy, the stars twinkling above them."

    scene vf438valwin40yes64 with dissolve
    Melody80s.c "Now, get your fat butt off me and let's get outta here."
    Melody80s.c "I think I may have dented that bike. Hehe."
    scene vf438valwin40yes65 with dissolve
    play sound "audio/sfx/footsteps6.ogg"
    n "After returning the bikes to where they belong, hand in hand, they make their way down the barren street toward [Melody80s.c]'s truck."
    n "They share a look: pure joy, pure relief, pure love."
    n "For the first time, both know they're exactly where they belong."
    stop sound fadeout 2.0

    scene vf438valwin40yes66 with dissolve
    play audio "audio/sfx/door8.ogg"
    $ voice("<volume 1.32>audio/voice/v024/val/v1302.mp3")
    Valeria80s.c "Hey... [Melody80s.short_name]?"
    Melody80s.c "Hmm?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1303.mp3")
    Valeria80s.c "Thank you. For tonight. For all of it."
    $ voice("<volume 1.32>audio/voice/v024/val/v1304.mp3")
    Valeria80s.c "I haven't felt this alive in... god, I don't even know how long."

    scene vf438valwin40yes67 with dissolve
    Melody80s.c "Pfft. Don't thank me."
    Melody80s.c "This was the best night I've had in forever. And it's all because of you."
    scene vf438valwin40yes68 with dissolve
    Melody80s.c "Now! We've got a long drive ahead of us..."
    Melody80s.c "What do you say? My pick or yours?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1305.mp3")
    Valeria80s.c "Ooh, let me pick! Let me pick!"
    Melody80s.c "Alright, DJ [Valeria80s.short_name]. The floor is yours."
    n "[Valeria80s.c] flips through the cassette collection, eyes lighting up at each option."
    $ voice("<volume 1.32>audio/voice/v024/val/v1306.mp3")
    Valeria80s.c "Hmm... so many good ones..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1307.mp3")
    Valeria80s.tc "Okay, what's the vibe here? Something upbeat? Something romantic?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1308.mp3")
    Valeria80s.tc "Ugh, they're ALL so good. No pressure, just picking the perfect song for the perfect night..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1309.mp3")
    Valeria80s.c "Okay, okay, I got it!"
    menu:
            "🎵 Living Like It's the 80s({i}{color=5ED66B}Recommended{/color}{/i})":
                play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1310.mp3")
                Valeria80s.c "Oh, I LOVE this one!"
                $ voice("<volume 1.32>audio/voice/v024/val/v1311.mp3")
                Valeria80s.c "Come on, [Melody80s.short_name]! Sing with me!"
                Melody80s.c "You don't have to ask me twice!"
                Valeria80s.c "🎵 We're analog kids in a digital life 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Cassette rewind 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 You're a Wildfire ({i}{color=5ED66B}Recommended{/color}{/i})":
                play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1313.mp3")
                Valeria80s.c "Ooh, this one's PERFECT for tonight!"
                $ voice("<volume 1.32>audio/voice/v024/val/v1314.mp3")
                Valeria80s.c "You know the words, right? Sing with me!"
                Valeria80s.c "🎵 Running from ghosts made of smoke and rust. 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Hope keeps burning in your bones tonight... 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Still Alive ({i}{color=5ED66B}Recommended{/color}{/i})":
                play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1315.mp3")
                Valeria80s.c "Okay, this one. Definitely this one."
                $ voice("<volume 1.32>audio/voice/v024/val/v1316.mp3")
                Valeria80s.c "Come on, [Melody80s.short_name]! Duet time!"
                Melody80s.c "Oooh, romantic choice! I'm in!"
                Valeria80s.c "🎵 Every mile feels wrong 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Without you here tonight 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Signal in the Silence v3":
                play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1317.mp3")
                Valeria80s.c "This one. It just... feels right."
                $ voice("<volume 1.32>audio/voice/v024/val/v1318.mp3")
                Valeria80s.c "Join me?"
                Melody80s.c "Always."
                Valeria80s.c "🎵 Signal in the silence, 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Shining through the night. 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Right Here, Right Now":
                play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1319.mp3")
                Valeria80s.c "Oh, THIS is the one! Come ON!"
                $ voice("<volume 1.32>audio/voice/v024/val/v1320.mp3")
                Valeria80s.c "Don't leave me hanging, [Melody80s.short_name]!"
                Melody80s.c "Hanging? Girl, I was BORN for this!"
                Valeria80s.c "🎵 No future, no past—just this spark 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Right here, right now, light up the dark 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Through the Fire":
                play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1321.mp3")
                Valeria80s.c "This one's intense. I love it."
                $ voice("<volume 1.32>audio/voice/v024/val/v1322.mp3")
                Valeria80s.c "Ready to belt it out with me?"
                Melody80s.c "Try and stop me!"
                Valeria80s.c "🎵 Through the fire, through the pain, 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 I'm the heartbeat in your veins. 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Velvet Static":
                play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1323.mp3")
                Valeria80s.c "Ooh, moody. I like it."
                $ voice("<volume 1.32>audio/voice/v024/val/v1324.mp3")
                Valeria80s.c "Sing with me, babe. Set the vibe."
                Melody80s.c "Mmm, you know I can't resist a moody jam."
                Valeria80s.c "🎵 Neon shadows on her skin, flicker like the sins we're in... 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 City's sleeping, but I'm wide, driving blind through blood-red lights... 🎵"
                stop sound channel "background" fadeout 2.0
            "🎵 Nightdrive":
                play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
                play sound "audio/sfx/cassette2.ogg"
                scene vf438valwin40yes70 with dissolve
                $ voice("<volume 1.32>audio/voice/v024/val/v1325.mp3")
                Valeria80s.c "Nightdrive for a night drive. How fitting!"
                $ voice("<volume 1.32>audio/voice/v024/val/v1326.mp3")
                Valeria80s.c "Come on, you HAVE to sing this one with me!"
                Melody80s.c "Like I'd miss this? Hit it!"
                Valeria80s.c "🎵 Night drive — no turning back. 🎵"
                scene vf438valwin40yes71 with dissolve
                play sound "audio/sfx/driving4.ogg"
                Melody80s.c "🎵 Or maybe I'm crazy and I'm off the track. 🎵"
                stop sound channel "background" fadeout 2.0
    scene vf438valwin40yes72 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/brake2.ogg"
    n "Hours later, [Valeria80s.c] and [Melody80s.c] finally return home."
    n "Still singing along to the fading echoes in their heads, still laughing like they've got all the time in the world."
    n "The lonely desert road stretches endlessly behind them: dark, empty, and unforgiving."
    n "But neither of them notices the single headlight that's been trailing them from a distance."

    scene vf438valwin40yes73 with dissolve
    n "With no music to sing along to, they continue their little performance anyway."
    n "Jumping on [Melody80s.c]'s back, [Valeria80s.short_name] freestyles her own made-up lyrics."
    n "Their laughter seems to warm the cool desert air as they make their way inside."
    n "Two happy souls, completely unaware of the danger lurking in the shadows."
    stop music fadeout 2.0
    scene vf438valwin40yes74 with dissolve
    play music "audio/music/Demon Sound - Daughter of the Void.ogg" fadein 2.0 
    play sound "audio/sfx/motorcycle2.ogg" fadein 1.0
    n "The desert falls silent."
    n "From the darkness, a lone motorcycle emerges, rolling to a stop like a shark circling its prey."
    n "[Celeste80s.c] kills the engine. Her eyes lock onto the house where the girls just vanished."
    Celeste80s.tc "There you are."
    Celeste80s.tc "Finally."
    n "She doesn't move. Doesn't breathe. Just... watches."
    n "Patient as death itself."
    n "The house. The old motel. The endless, hungry desert."
    Celeste80s.tc "Tomorrow."
    Celeste80s.tc "Enjoy your last night of peace, little ones."

    scene vf438valwin40yes75 with dissolve
    n "[Celeste80s.c] carefully walks her motorcycle toward the motel."
    n "Slow. Silent. No need to wake any sleeping guests."
    n "Every step calculated. Every movement precise."

    scene vf438valwin40yes76 with dissolve
    play sound "audio/sfx/boots1.ogg" fadein 1.0
    Celeste80s.tc "Nice and quiet."
    Celeste80s.tc "Just the way I like it."

    scene vf438valwin40yes77 with dissolve
    play sound "audio/sfx/lockpick1.ogg"
    n "She chooses a room facing the house. Perfect sightlines."
    n "The lock surrenders without a fight, like it knows better than to resist."
    play sound "audio/sfx/lockpick2.ogg"
    n "...and she's in. Silent as the desert night itself."
    stop sound channel "background" fadeout 2.0

    scene vf438valwin40yes78 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    n "The door seals shut behind her. The darkness swallows everything."
    n "But darkness has never scared [Celeste80s.c]. She was born in it."
    n "She flicks the light switch. A dim, flickering bulb struggles to life."
    Celeste80s.tc "Jesus... five-star accommodations."
    Celeste80s.tc "Cockroaches, dust, and the faint smell of desperation."
    Celeste80s.tc "Home sweet home."

    scene vf438valwin40yes79 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "She shrugs off her leather jacket, letting it fall to the dusty floor."
    n "Beneath it, dark tattoos map a lifetime of violence across her skin."
    Celeste80s.tc "Whatever."
    Celeste80s.tc "I've slept in worse places."
    Celeste80s.tc "Much worse."

    scene vf438valwin40yes80 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    n "She catches her reflection in the cracked mirror. The face staring back has seen centuries."
    n "Empires risen and fallen. Wars fought and forgotten. Lovers turned to dust."
    Celeste80s.tc "By this time tomorrow, I'll finally have what I need."
    Celeste80s.tc "What WE need."

    scene vf438valwin40yes81 with dissolve
    n "Something flickers in her eyes. Gone before it can be named."
    Celeste80s.tc "No more fucking around with these country bumpkins."
    Celeste80s.tc "No more chasing down empty leads."

    scene vf438valwin40yes82 with dissolve
    play sound "audio/sfx/watersink2.ogg"
    n "She moves to the sink, twisting the rusty tap until cold water sputters out."
    n "The sting against her hands is almost welcome. Familiar."

    scene vf438valwin40yes83 with dissolve
    play sound "audio/sfx/splash.ogg"
    n "She splashes water on her face, washing away the grit and heat of the desert."
    n "In the mirror, a stranger stares back. Or maybe... the only person she's ever truly known."

    scene vf438valwin40yes84 with dissolve
    n "She dries her face with a threadbare towel and moves to the bed."
    n "The mattress groans under her weight."
    Celeste80s.tc "Patience, Celeste."
    Celeste80s.tc "You've waited this long."
    Celeste80s.tc "One more night won't kill you."

    scene vf438valwin40yes85 with dissolve
    play sound "audio/sfx/sit.ogg"
    n "She lowers herself onto the edge of the bed. Lets out a slow breath."
    n "For a moment, she just... sits. Staring at nothing."
    n "The silence of the desert presses in from all sides."
    Celeste80s.tc "Almost there."

    scene vf438valwin40yes86 with dissolve
    n "From a hidden pocket, she produces a small ring: an oval blue stone set in a thin, ancient band."
    n "It pulses faintly in her palm. Warm. Alive."

    scene vf438valwin40yes87 with dissolve
    n "She slides it onto her finger."
    n "The effect is immediate. Electric. Intoxicating."
    n "Exhaustion melts away like morning frost."
    n "Her mind sharpens. Her senses heighten. The weariness of centuries... gone."
    n "Power floods through her veins: dark, ancient, absolute."
    n "And with it... a presence."
    Celeste80s.tc "Dark mother..."

    scene vf438valwin40yes88 with dissolve
    play sound "audio/sfx/scary1.ogg" fadein 1.0
    n "The room grows cold. The shadows deepen."
    n "And then... a voice. Not heard. Felt."
    Calysta80s.c "My child..."
    n "Invisible fingers brush her cheek. Gentle. Possessive."
    Calysta80s.c "You seem tired."
    stop sound fadeout 2.0

    scene vf438valwin40yes89 with dissolve
    play sound "audio/sfx/scary2.ogg"
    n "[Celeste80s.c] closes her eyes. Surrenders to the presence."
    Calysta80s.c "Soon you can rest, my precious one."
    Calysta80s.c "You've done everything I've asked. And more."
    stop sound fadeout 2.0

    scene vf438valwin40yes90 with dissolve
    play sound "audio/sfx/scary4.ogg" fadeout 2.0
    Calysta80s.c "And for that..."
    n "The presence wraps around her like a mother's embrace: warm, suffocating, eternal."
    Calysta80s.c "...you will be rewarded beyond your darkest dreams."
    Calysta80s.c "One last thing left, you know what to do."

    scene vf438valwin40yes91 with dissolve
    Calysta80s.c "Now... rest."
    Calysta80s.c "Let the darkness cradle you."
    Calysta80s.c "We will be together soon."
    n "The presence fades. But the warmth lingers."
    n "[Celeste80s.c] lies back, a rare smile ghosting across her lips."
    n "Tomorrow, everything changes."
    stop sound fadeout 2.0
    stop music fadeout 2.0
    scene vf438valwin40yes92 with dissolve
    play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 2.0
    n "Back at [Melody80s.short_name]'s place, the girls drag an old couch outside."
    n "The desert night is too beautiful to waste indoors."
    n "[Valeria80s.c] holds a plate of strawberry shortcake, sneaking bites between stolen glances at [Melody80s.c]."
    Melody80s.c "So... did you have fun tonight?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1327.mp3")
    Valeria80s.c "Are you kidding? Tonight was AMAZING."
    Melody80s.c "Right?! Told you I know how to show a girl a good time."
    $ voice("<volume 1.32>audio/voice/v024/val/v1328.mp3")
    Valeria80s.c "Mmhmm. Very humble of you."

    scene vf438valwin40yes93 with dissolve
    play sound "audio/sfx/eatspoon.ogg"
    n "[Valeria80s.c] looks up at the endless sky, her fork pausing mid-bite."
    $ voice("<volume 1.32>audio/voice/v024/val/v1329.mp3")
    Valeria80s.c "Look at all those stars, [Melody80s.short_name]..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1330.mp3")
    Valeria80s.c "They're so bright out here. Like... thousands of little diamonds."
    Melody80s.c "Mmm... pretty romantic view, huh?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1331.mp3")
    Valeria80s.c "Not as pretty as you though."
    Melody80s.c "..."
    Melody80s.c "Oh, shut UP."
    n "Even in the darkness, [Valeria80s.c] can see [Melody80s.c]'s cheeks turning pink."

    scene vf438valwin40yes94 with dissolve
    Melody80s.c "But yeah... this is one of the perks of living in the middle of nowhere."
    Melody80s.c "No city lights. No noise. Just... this."
    Melody80s.c "Sometimes I lay out here for hours, just watching the sky spin."
    Melody80s.c "Especially when the TV signal goes out. Which is... often."
    $ voice("<volume 1.32>audio/voice/v024/val/v1332.mp3")
    Valeria80s.c "That sounds peaceful, actually."
    Melody80s.c "It is. But it's better with company."
    n "She softly caresses [Valeria80s.c]'s cheek."

    scene vf438valwin40yes95 with dissolve
    play sound "audio/sfx/eat.ogg"
    n "They share the dessert in comfortable silence, taking turns with lazy spoonfuls."
    $ voice("<volume 1.32>audio/voice/v024/val/v1333.mp3")
    Valeria80s.c "This view... it's so different from what I'm used to."
    $ voice("<volume 1.32>audio/voice/v024/val/v1334.mp3")
    Valeria80s.c "After my mom died, I ended up in these tiny apartments in the city."
    $ voice("<volume 1.32>audio/voice/v024/val/v1335.mp3")
    Valeria80s.c "No stars. No sky. Just... walls closing in."
    Melody80s.c "Well, you've got all the sky you want now."
    n "[Melody80s.c] gently squeezes her hand."
    Melody80s.c "And way better company than those boring walls."
    $ voice("<volume 1.32>audio/voice/v024/val/v1336.mp3")
    Valeria80s.c "The walls weren't THAT bad. At least they didn't steal my food."
    Melody80s.c "I'm not stealing! I'm... aggressively sharing."

    scene vf438valwin40yes96 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    n "[Melody80s.c]'s eyes suddenly light up. She reaches for something beside the couch."
    Melody80s.c "Oh! Wait wait wait—I have an idea!"
    n "She pulls out an old Polaroid camera, waving it triumphantly."
    Melody80s.c "We need to capture this! So when we're old and wrinkly, we can look back and remember tonight!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1337.mp3")
    Valeria80s.c "Old and wrinkly? Speak for yourself!"
    Melody80s.c "Oh please. You'll still be gorgeous at 80."

    scene vf438valwin40yes97 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1338.mp3")
    Valeria80s.c "...You really think so?"
    Melody80s.c "I know so."
    $ voice("<volume 1.32>audio/voice/v024/val/v1339.mp3")
    Valeria80s.c "Alright, that was actually smooth. You're forgiven."

    scene vf438valwin40yes98 with dissolve
    Melody80s.c "Alright, get close! Closer! CLOSER!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1340.mp3")
    Valeria80s.c "Any closer and I'll be sitting on your lap!"
    Melody80s.c "And the problem with that is...?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1341.mp3")
    Valeria80s.c "...You're impossible."
    Melody80s.c "Okay okay, ready? Say CHEESE!"
    play sound "audio/sfx/phoneflash2.ogg"
    with Fade(0.02, 0.02, 0.3, color="#ffffff")
    $ voice("<volume 1.32>audio/voice/v024/val/v1342.mp3")
    Valeria80s.c "CHEE—wait was that the flash?! I wasn't ready!"
    Melody80s.c "Too late! Immortalized forever!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1343.mp3")
    Valeria80s.c "Let me see! Do I look okay?!"

    scene vf438valwin40yes99 with dissolve
    play sound "audio/sfx/polaroid.ogg"
    n "The camera whirs, slowly pushing out the developing photo."
    Melody80s.c "Here it cooooomes..."
    Melody80s.c "The magic of modern technology!"

    scene vf438valwin40yes100 with dissolve
    play sound "audio/sfx/paper2.ogg"
    $ Valeria80s.add_item("valphoto1")
    n "[Melody80s.c] hands the photo to [Valeria80s.c], who holds it like something precious."
    n "Two faces frozen in perfect joy. Strawberry smiles and starlit eyes."
    n "A moment stolen from time itself."
    $ voice("<volume 1.32>audio/voice/v024/val/v1344.mp3")
    Valeria80s.c "..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1345.mp3")
    Valeria80s.c "I'm keeping this forever. You know that, right?"
    Melody80s.c "You better. I only have like three shots left on this thing."
    n "They laugh, but [Valeria80s.c]'s grip on the photo only tightens."
    n "Some moments are worth holding onto. This is one of them."

    #ENDS HERE
    
    call screen transition_screen(_("PRESENT DAY. [Valeria.c!u]'S BEDROOM.")) with dissolve
    scene x151mar34 with dissolve
    play sound "audio/sfx/door2.ogg"
    $ intro_add_items_summary(Valeria, ["valletter1", "valletter2", "valjacket1", "valjacket2", "valglasses", "valbracelets"])
    n "[Valeria.c] sits on her bed, headphones on, lost in the past."
    n "The old Polaroid rests in her hands, her thumb tracing the faded edges."
    n "She doesn't hear the door open. She doesn't hear the footsteps."
    n "Not until a small figure appears in her peripheral vision."
    Mariana.c "Miss [Valeria.short_name]?"
    Mariana.c "Can I stay—"

    scene x151mar35 with hpunch
    play sound "audio/sfx/valeria_gasp.ogg"
    Valeria.c "AH!" #NO VOICE
    n "[Valeria.c] nearly jumps out of her skin."
    $ voice("<volume 1.32>audio/voice/v024/val/v1347.mp3")
    Valeria.c "[Mariana.c]! You scared me half to death!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1348.mp3")
    Valeria.c "Turn around! I'm not decent!"

    scene x151mar36 with dissolve
    Mariana.c "¡Ay! Lo siento!"
    Mariana.c "I didn't mean to—I should have knocked!"
    Mariana.c "I'm so sorry!"

    scene x151mar37 with dissolve
    play sound "audio/sfx/dressup.ogg"
    n "Chuckling, she quickly grabs her bra off the floor and hastily covers her exposed chest."
    $ voice("<volume 1.32>audio/voice/v024/val/v1349.mp3")
    Valeria.c "Hehe it's okay dear."
    $ voice("<volume 1.32>audio/voice/v024/val/v1350.mp3")
    Valeria.c "You just surprised me is all!"
    $ voice("<volume 1.32>audio/voice/v024/val/v1351.mp3")
    Valeria.c "Now, what were you saying? Can you what?"

    scene x151mar34 with dissolve
    play sound "audio/sfx/sit.ogg"
    Mariana.c "I was hoping I could stay in here with you tonight?"
    Mariana.c "The radiator in my room... I think it's broken. It's freezing."
    $ voice("<volume 1.32>audio/voice/v024/val/v1352.mp3")
    Valeria.c "Of course, sugar. Come on, hop in."
    $ voice("<volume 1.32>audio/voice/v024/val/v1353.mp3")
    Valeria.c "I'll have [Evan.c] take a look at it tomorrow."

    scene x151mar38 with dissolve
    n "[Mariana.c] slowly climbs onto the bed, settling in beside [Valeria.c]."
    n "Her curious eyes never leave [Valeria.c]'s face as she gets comfortable."

    scene x151mar39 with dissolve
    n "[Mariana.c]'s eyes drift to the old photograph still clutched in [Valeria.c]'s hand."
    Mariana.c "¿Puedo ver?"
    Mariana.c "May I see?"

    scene x151mar40 with dissolve
    n "[Valeria.c] blinks, pulled back from wherever her mind had wandered."
    $ voice("<volume 1.32>audio/voice/v024/val/v1354.mp3")
    Valeria.c "Hmm? Oh... sorry, dear."
    $ voice("<volume 1.32>audio/voice/v024/val/v1355.mp3")
    Valeria.c "Just lost in old memories."
    Mariana.c "The picture. May I see it?"

    scene x151mar41 with dissolve
    play sound "audio/sfx/paper2.ogg"
    n "After a moment's hesitation, [Valeria.c] gently hands over the Polaroid."
    $ voice("<volume 1.32>audio/voice/v024/val/v1356.mp3")
    Valeria.c "Of course, pumpkin."
    $ voice("<volume 1.32>audio/voice/v024/val/v1357.mp3")
    Valeria.c "It's just me and a... well..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1358.mp3")
    Valeria.c "Someone very special."

    scene x151mar42 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1359.mp3")
    Valeria.c "That's me on the right. Young and foolish."
    $ voice("<volume 1.32>audio/voice/v024/val/v1360.mp3")
    Valeria.c "And the other girl... that's [Melody80s.c]."
    $ voice("<volume 1.32>audio/voice/v024/val/v1361.mp3")
    Valeria.c "She was my best friend."
    $ voice("<volume 1.32>audio/voice/v024/val/v1362.mp3")
    Valeria.tc "...And so much more."

    scene x151mar43 with dissolve
    n "[Mariana.c] studies the photo with curious eyes, then looks up at [Valeria.c]."
    Mariana.c "You loved her."
    $ voice("<volume 1.32>audio/voice/v024/val/v1363.mp3")
    Valeria.c "I... well..."
    Mariana.c "It's okay, Miss [Valeria.short_name]."
    Mariana.c "I can see it in your eyes."
    Mariana.c "You still love her."
    n "[Valeria.c] doesn't deny it. She can't."
    Mariana.c "Tell me about her?"

    scene x151mar44 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1364.mp3")
    Valeria.c "Tell you about her?"
    $ voice("<volume 1.32>audio/voice/v024/val/v1365.mp3")
    Valeria.c "Oh sweetie, I wouldn't even know where to start."
    $ voice("<volume 1.32>audio/voice/v024/val/v1366.mp3")
    Valeria.c "But... I tell you what..."
    n "She reaches for the worn tape player she’s kept for so many years."
    stop music fadeout 2.0

    scene x151mar45 with dissolve
    play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
    play sound "audio/sfx/cassette2.ogg"
    n "She gently places the headphones on [Mariana.c]'s ears, then presses play."
    $ voice("<volume 1.32>audio/voice/v024/val/v1367.mp3")
    Valeria.c "Have a listen."
    $ voice("<volume 1.32>audio/voice/v024/val/v1368.mp3")
    Valeria.c "When I was young, I was a complete music freak."
    $ voice("<volume 1.32>audio/voice/v024/val/v1369.mp3")
    Valeria.c "And thanks to her..."
    $ voice("<volume 1.32>audio/voice/v024/val/v1370.mp3")
    Valeria.c "Every song became a memory."
    $ voice("<volume 1.32>audio/voice/v024/val/v1371.mp3")
    Valeria.c "Some happy. Some sad."
    $ voice("<volume 1.32>audio/voice/v024/val/v1372.mp3")
    Valeria.c "But all of them... beautiful."

    scene x151mar46 with dissolve
    n "The retro sounds fill the room, washing over [Mariana.c] like a warm wave."
    n "The beat, the style, the lyrics: all so different from anything she's heard before."
    n "Her eyes go wide as she lets the music carry her away."

    scene x151mar47 with dissolve
    $ voice("<volume 1.32>audio/voice/v024/val/v1373.mp3")
    Valeria.c "Goodnight, pumpkin."
    n "Song after song plays as [Mariana.c] absorbs every note, every word."
    n "[Valeria.c]'s eyelids grow heavy, the weight of memories finally pulling her toward sleep."

    scene x151mar48 with dissolve
    n "But there would be no sleep for [Mariana.c] tonight."
    n "The music takes hold of her, pulling her into another place, another time..."
    n "A time when love was young, and the world felt infinite."

    $ renpy.notify(_("New Location Unlocked for Valeria80s: Desert Map"))

    $ on_scene_unlock()
    return

label vvid01:
    show vvid01
    play sound "videos/v24/valeria/animation sounds/vvid01.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid01 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid02:
    show vvid02
    play sound "videos/v24/valeria/animation sounds/vvid02.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid02 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid03:
    show vvid03
    play sound "videos/v24/valeria/animation sounds/vvid03.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid03 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid04:
    show vvid04
    play sound "videos/v24/valeria/animation sounds/vvid04.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid04 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid05:
    show vvid05
    play sound "videos/v24/valeria/animation sounds/vvid05.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid05 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid06:
    show vvid06
    play sound "videos/v24/valeria/animation sounds/vvid06.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid06 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid07:
    show vvid07
    play sound "videos/v24/valeria/animation sounds/vvid07.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid07 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid08:
    show vvid08
    play sound "videos/v24/valeria/animation sounds/vvid08.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid08 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid09:
    show vvid09
    play sound "videos/v24/valeria/animation sounds/vvid09.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid09 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid10:
    show vvid10
    play sound "videos/v24/valeria/animation sounds/vvid10.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid10 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid11:
    show vvid11
    play sound "videos/v24/valeria/animation sounds/vvid11.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid11 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid12:
    show vvid12
    play sound "videos/v24/valeria/animation sounds/vvid12.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid12 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid13:
    show vvid13
    play sound "videos/v24/valeria/animation sounds/vvid13.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid13 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid14:
    show vvid14
    play sound "videos/v24/valeria/animation sounds/vvid14.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid14 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid15:
    show vvid15
    play sound "videos/v24/valeria/animation sounds/vvid15.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid15 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid16:
    show vvid16
    play sound "videos/v24/valeria/animation sounds/vvid16.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid16 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid17:
    show vvid17
    play sound "videos/v24/valeria/animation sounds/vvid17.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid17 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid18:
    show vvid18
    play sound "videos/v24/valeria/animation sounds/vvid18.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid18 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid19:
    show vvid19
    play sound "videos/v24/valeria/animation sounds/vvid19.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid19 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid20:
    show vvid20
    play sound "videos/v24/valeria/animation sounds/vvid20.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid20 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid21:
    show vvid21
    play sound "videos/v24/valeria/animation sounds/vvid21.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid21 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid22:
    show vvid22
    play sound "videos/v24/valeria/animation sounds/vvid22.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid22 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid23:
    show vvid23
    play sound "videos/v24/valeria/animation sounds/vvid23.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid23 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid24:
    show vvid24
    play sound "videos/v24/valeria/animation sounds/vvid24.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid24 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid25:
    show vvid25
    play sound "videos/v24/valeria/animation sounds/vvid25.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid25 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid26:
    show vvid26
    play sound "videos/v24/valeria/animation sounds/vvid26.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid26 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid27:
    show vvid27
    play sound "videos/v24/valeria/animation sounds/vvid27.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid27 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid28:
    show vvid28
    play sound "videos/v24/valeria/animation sounds/vvid28.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid28 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid29:
    show vvid29
    play sound "videos/v24/valeria/animation sounds/vvid29.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid29 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid30:
    show vvid30
    play sound "videos/v24/valeria/animation sounds/vvid30.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid30 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid31:
    show vvid31
    play sound "videos/v24/valeria/animation sounds/vvid31.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid31 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid32:
    show vvid32
    play sound "videos/v24/valeria/animation sounds/vvid32.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid32 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid33:
    show vvid33
    play sound "videos/v24/valeria/animation sounds/vvid33.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid33 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid34:
    show vvid34
    play sound "videos/v24/valeria/animation sounds/vvid34.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid34 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid35:
    show vvid35
    play sound "videos/v24/valeria/animation sounds/vvid35.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid35 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid36:
    show vvid36
    play sound "videos/v24/valeria/animation sounds/vvid36.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid36 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid37:
    show vvid37
    play sound "videos/v24/valeria/animation sounds/vvid37.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid37 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid38:
    show vvid38
    play sound "videos/v24/valeria/animation sounds/vvid38.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid38 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid39:
    show vvid39
    play sound "videos/v24/valeria/animation sounds/vvid39.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid39 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid40:
    show vvid40
    play sound "videos/v24/valeria/animation sounds/vvid40.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid40 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid41:
    show vvid41
    play sound "videos/v24/valeria/animation sounds/vvid41.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid41 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid42:
    show vvid42
    play sound "videos/v24/valeria/animation sounds/vvid42.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid42 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid43:
    show vvid43
    play sound "videos/v24/valeria/animation sounds/vvid43.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid43 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid44:
    show vvid44
    play sound "videos/v24/valeria/animation sounds/vvid44.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid44 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid45:
    show vvid45
    play sound "videos/v24/valeria/animation sounds/vvid45.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid45 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid46:
    show vvid46
    play sound "videos/v24/valeria/animation sounds/vvid46.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid46 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid47:
    show vvid47
    play sound "videos/v24/valeria/animation sounds/vvid47.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid47 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid48:
    show vvid48
    play sound "videos/v24/valeria/animation sounds/vvid48.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid48 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid49:
    show vvid49
    play sound "videos/v24/valeria/animation sounds/vvid49.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid49 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid50:
    show vvid50
    play sound "videos/v24/valeria/animation sounds/vvid50.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid50 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid51:
    show vvid51
    play sound "videos/v24/valeria/animation sounds/vvid51.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid51 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid52:
    show vvid52
    play sound "videos/v24/valeria/animation sounds/vvid52.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid52 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid53:
    show vvid53
    play sound "videos/v24/valeria/animation sounds/vvid53.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid53 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid54:
    show vvid54
    play sound "videos/v24/valeria/animation sounds/vvid54.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid54 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid55:
    show vvid55
    play sound "videos/v24/valeria/animation sounds/vvid55.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid55 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid56:
    show vvid56
    play sound "videos/v24/valeria/animation sounds/vvid56.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid56 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid57:
    show vvid57
    play sound "videos/v24/valeria/animation sounds/vvid57.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid57 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid58:
    show vvid58
    play sound "videos/v24/valeria/animation sounds/vvid58.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid58 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid59:
    show vvid59
    play sound "videos/v24/valeria/animation sounds/vvid59.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid59 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid60:
    show vvid60
    play sound "videos/v24/valeria/animation sounds/vvid60.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid60 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid61:
    show vvid61
    play sound "videos/v24/valeria/animation sounds/vvid61.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid61 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid62:
    show vvid62
    play sound "videos/v24/valeria/animation sounds/vvid62.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid62 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label vvid63:
    show vvid63
    play sound "videos/v24/valeria/animation sounds/vvid63.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid63 with slow_dissolve
            stop sound fadeout 2.0
            return
    return
label vvid64:
    show vvid64
    play sound "videos/v24/valeria/animation sounds/vvid64.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid64 with slow_dissolve
            stop sound fadeout 2.0
            return
    return


label vvid65:
    show vvid65
    play sound "videos/v24/valeria/animation sounds/vvid65.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide vvid65 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label v04_1:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "[Mariana.c] pee ({color=e809ce}{i}+2 [Mariana.c]{/color}{/i})":
            $ play_music_if_different("audio/music/cowboy1.ogg")
            if not _in_replay:
                $ intro_apply_stats(rom=[(Mariana, CharacterType.VALERIA, 2)])
            scene x41sex16urinateboth1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v99.mp3")
            Valeria.c "Calm your donkeys, horses... WHATEVER it is you cowboys wrangle."
            $ voice("<volume 1.32>audio/voice/v024/val/v100.mp3")
            Valeria.c "I can handle this."
            $ voice("<volume 1.32>audio/voice/v024/val/v101.mp3")
            Valeria.c "I didn't raise a daughter for nothing. I've got a few tricks up my sleeve."

            scene x41sex16urinateboth2 with dissolve
            Mariana.c "Help... how?"
            Mariana.c "I'm not sure about this, Miss [Valeria.c]..."

            scene x41sex16urinateboth3 with dissolve
            Mariana.c "But if you think it'll work..."
            Mariana.c "I trust you."
            $ voice("<volume 1.32>audio/voice/v024/val/v102.mp3")
            Valeria.c "Good girl. It {i}will{/i} work."
            $ voice("<volume 1.32>audio/voice/v024/val/v103.mp3")
            Valeria.c "Come on, sugar. Follow me."
            n "With quiet determination, [Valeria.c] guides [Mariana.c] into the stall and shuts the door behind them."

            scene x41yes17urinateboth1 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            n "Entering the stall [Valeria.c] moves closer to [Mariana.c] and whispers."
            $ voice("<volume 1.32>audio/voice/v024/val/v104.mp3")
            Valeria.c "Keep your voice low..."
            $ voice("<volume 1.32>audio/voice/v024/val/v105.mp3")
            Valeria.c "Here's the plan."
            $ voice("<volume 1.32>audio/voice/v024/val/v106.mp3")
            Valeria.c "We can work together to get you to pee on that damn stick."
            $ voice("<volume 1.32>audio/voice/v024/val/v107.mp3")
            Valeria.c "Then we can get rid of that blockhead out there."
            

            scene x41yes17urinatehelp2 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v108.mp3")
            Valeria.c "Shhh… it's okay, honey."
            $ voice("<volume 1.32>audio/voice/v024/val/v109.mp3")
            Valeria.c "I know this feels uncomfortable, but I'm right here with you."
            $ voice("<volume 1.32>audio/voice/v024/val/v110.mp3")
            Valeria.c "May I take a closer look to help you out?"

            scene x41yes17urinatehelp3 with dissolve
            Mariana.c "Y-Yes..."
            Mariana.c "You may... look..."

            scene x41yes17urinatehelp4 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v111.mp3")
            Valeria.c "Good girl... just breathe."
            $ voice("<volume 1.32>audio/voice/v024/val/v112.mp3")
            Valeria.c "Now stay still. Let me see what's going on here."

            scene x41yes17urinatehelp5 with dissolve
            n "With gentle fingers, [Valeria.short_name] slips her hand under the waistband, lifting it slightly before slowly easing the thong down — soft, careful, almost protective."
            
            scene x41yes17urinatehelp6 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v113.mp3")
            Valeria.c "There we go... perfect."
            $ voice("<volume 1.32>audio/voice/v024/val/v114.mp3")
            Valeria.c "Relax for me, sugar. Everything's alright."
            $ voice("<volume 1.32>audio/voice/v024/val/v115.mp3")
            Valeria.c "I've seen plenty before. You're safe with me."

            scene x41yes17urinatehelp7 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v116.mp3")
            Valeria.c "Hmm... hold on."
            $ voice("<volume 1.32>audio/voice/v024/val/v117.mp3")
            Valeria.c "I think I see what's going on here."

            scene x41yes17urinatehelp8 with dissolve
            Mariana.c "W-Wait... is there something wrong with me?"
            $ voice("<volume 1.32>audio/voice/v024/val/v119.mp3")
            Valeria.c "Hey, no, sweetheart. Nothing like that."
            $ voice("<volume 1.32>audio/voice/v024/val/v120.mp3")
            Valeria.c "It's not a 'problem'."
            $ voice("<volume 1.32>audio/voice/v024/val/v121.mp3")
            Valeria.c "I can see why you're having trouble letting that pee flow."
            $ Valeria.unlock_kink(_("PUSSY PLAY"), notify=False)
            $ Mariana.unlock_kink(_("PUSSY PLAY"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Valeria.c.name, Mariana.c.name))

            scene x41yes17urinatehelp9 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v122.mp3")
            Valeria.c "Oh sweetheart... you're holding so much tension."
            $ voice("<volume 1.32>audio/voice/v024/val/v123.mp3")
            Valeria.c "You're so stressed your whole body feels tied up like a knotted ribbon."
            $ voice("<volume 1.32>audio/voice/v024/val/v124.mp3")
            Valeria.c "I can feel it just by how tight your lips are down here."
            $ voice("<volume 1.32>audio/voice/v024/val/v125.mp3")
            Valeria.c "Your pretty little suzy is clenched up like a fist..."
            $ voice("<volume 1.32>audio/voice/v024/val/v118.mp3")#126
            Valeria.c "No wonder you can't let anything out."
            
            call vvid09 from _call_vvid09
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp10 with dissolve
            play audio "audio/sfx/touch1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v127.mp3")
            Valeria.c "It's okay. Just breathe for me."
            play sound "audio/sfx/breath.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v128.mp3")
            Valeria.c "Don't worry about my fingers. Cold at first, warm in a second"
            $ voice("<volume 1.32>audio/voice/v024/val/v129.mp3")
            Valeria.c "This little trick helps loosen everything up."
            n "[Valeria.short_name] gently slides her fingertip along [Mariana.c]'s tense slit, tender and slow."
            n "[Mariana.c]'s whole body reacts, warming under the soft touch."
            
            call vvid08 from _call_vvid08
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp11 with dissolve
            play sound "audio/sfx/breath.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v130.mp3")
            Valeria.c "There you go, sugar..."
            $ voice("<volume 1.32>audio/voice/v024/val/v131.mp3")
            Valeria.c "Feeling a bit better? Starting to loosen up?"
            Mariana.c "Mmm... sí..."
            Mariana.c "I-I think it's... working."
            Mariana.c "Please... keep going..."
            
            scene x41yes17urinatehelp12 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v132.mp3")
            Valeria.c "Good girl... that's it."
            $ voice("<volume 1.32>audio/voice/v024/val/v133.mp3")
            Valeria.c "You're doing amazing, honey."
            $ voice("<volume 1.32>audio/voice/v024/val/v134.mp3")
            Valeria.c "Stay with me. Just focus on relaxing. We'll get you through this."

            scene x41yes17urinatehelp13 with dissolve
            play sound "audio/sfx/knock1.ogg"
            Don.c "What the hell's takin' so long in there?"
            Don.c "Y'all move slower than a donkey with three damn broken legs!"
            Don.c "Get that piss train rolling! I ain't got all day!"

            scene x41yes17urinatehelp14 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v134a.mp3")
            Valeria.c "Oh for fuck sakes, can you shut your mouth for ONE second?!"
            $ voice("<volume 1.32>audio/voice/v024/val/v135.mp3")
            Valeria.c "We're handling it! Quiet!"
            $ voice("<volume 1.32>audio/voice/v024/val/v136.mp3")
            Valeria.c "You clearly don't know a damn thing about a woman's body!"
            $ voice("<volume 1.32>audio/voice/v024/val/v137.mp3")
            Valeria.c "The more you pressure her, the worse it gets!"
            $ voice("<volume 1.32>audio/voice/v024/val/v138.mp3")
            Valeria.c "Now shut up and stay out of the way!"

            scene x41yes17urinatehelp15 with dissolve
            n "Increasing the pressure above [Mariana.c]'s clit, [Valeria.c] continues to slowly slide her finger back and forth."
            call vvid05 from _call_vvid05
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp16 with dissolve
            play sound "audio/sfx/touch1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v139.mp3")
            Valeria.c "Easy now, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v140.mp3")
            Valeria.c "I'm just going to slip my finger in… just a little, nice and slow."
            call vvid04 from _call_vvid04
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp17 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            $ voice("<volume 1.32>audio/voice/v024/val/v141.mp3")
            Valeria.c "Focus on how it feels, okay?"
            n "With slow, deliberate motions, the tip of [Valeria.c]'s finger slides in and out of [Mariana.c]'s soft, now-wet folds. Gentle, rhythmic, coaxing."
            call vvid03 from _call_vvid03
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp18 with dissolve
            play audio "audio/sfx/breath.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v142.mp3")
            Valeria.c "Mmm... do you feel anything starting to build?"
            Mariana.c "I… I can feel something… but…"
            Mariana.c "I don't think it's enough. I don't think it's going to happen."
            stop sound fadeout 2.0
            scene x41yes17urinatehelp19 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v143.mp3")
            Valeria.c "Hey, hey, don't count yourself out yet, pumpkin."
            $ voice("<volume 1.32>audio/voice/v024/val/v144.mp3")
            Valeria.c "You just need someone who knows what they're doing."
            n "[Valeria.short_name] takes the test from her trembling hands, giving her a warm, steady smile."

            scene x41yes17urinatehelp20 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v145.mp3")
            Valeria.c "I've got you. I promise this will work."

            scene x41yes17urinatehelp21 with dissolve
            play sound "audio/sfx/openlid2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v146.mp3")
            Valeria.c "There's one last trick… always worked like magic for me."
            $ voice("<volume 1.32>audio/voice/v024/val/v147.mp3")
            Valeria.c "Just keep breathing and let me handle the rest."

            scene x41yes17urinatehelp22 with dissolve
            play sound "audio/sfx/watery.ogg"
            n "Without a word, [Valeria.c] lowers the test and slowly nestles the tip between [Mariana.c]'s warm, swollen lips."
            $ voice("<volume 1.32>audio/voice/v024/val/v148.mp3")
            Valeria.c "There you go... nice and slow, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v149.mp3")
            Valeria.c "Let it glide... in and out... just like that."
            call vvid02 from _call_vvid02
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp23 with dissolve
            play sound "audio/sfx/fingering.ogg" loop
            $ voice("<volume 1.32>audio/voice/v024/val/v150.mp3")
            Valeria.c "(whispering) Don't overthink it."
            $ voice("<volume 1.32>audio/voice/v024/val/v151.mp3")
            Valeria.c "Just feel it moving... feel those little ridges brushing your walls."
            $ voice("<volume 1.32>audio/voice/v024/val/v152.mp3")
            Valeria.c "Let your body respond. Let your belly loosen."
            $ voice("<volume 1.32>audio/voice/v024/val/v153.mp3")
            Valeria.c "Nothing else matters right now, just you, me and the way it feels."
            call vvid01 from _call_vvid01
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17urinatehelp24 with dissolve
            play sound "audio/sfx/breath.ogg"
            Mariana.c "Ahhh... si... si..."
            Mariana.c "S-si... dame más… por favor…"
            $ voice("<volume 1.32>audio/voice/v024/val/v132.mp3")
            Valeria.c "Good girl... that's it."
            $ voice("<volume 1.32>audio/voice/v024/val/v155.mp3")
            Valeria.c "Let your body take over... let it out for me."

            scene x41yes17urinatehelp25 with dissolve
            play audio "audio/sfx/woman_moan14.ogg"
            play sound "audio/sfx/squirt1.ogg"
            Mariana.c "Ahhhh! ¡Siiiiii!"
            Mariana.c "¡Dios mío!"
            n "Unable to hold herself back any longer, [Mariana.c] climaxes hard, her voice trembling, her legs shaking."
            n "Warm, slick juices spill freely down her thighs, splashing onto the bathroom floor as her entire body shudders in release."
            stop sound fadeout 2.0
            scene x41yes17urinatehelp26 with dissolve
            play audio "audio/sfx/breath.ogg" 
            play sound "audio/sfx/piss.ogg"
            n "Still breathing a little heavier, [Valeria.c] slips the test out carefully, catching the last warm drops before they fall."
            $ voice("<volume 1.32>audio/voice/v024/val/v150a.mp3")
            Valeria.c "There we go, sweetheart..."
            $ voice("<volume 1.32>audio/voice/v024/val/v151a.mp3")
            Valeria.c "See? I told you we'd get through it. You did amazing."
            stop sound fadeout 2.0
            scene x41yes17urinatehelp27 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v152a.mp3")
            Valeria.c "Come on, let's get you decent again."
            $ voice("<volume 1.32>audio/voice/v024/val/v153a.mp3")
            Valeria.c "And then we can finally send that cowboy packing."
            $ voice("<volume 1.32>audio/voice/v024/val/v154a.mp3")
            Valeria.c "Deep breaths, honey. It's over."

            scene x41yes17urinatehelpbothend1 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            play audio "audio/sfx/vjuh2.ogg"
            n "With her clothes fixed and her breath steady, [Mariana.c] steps out of the stall, test in hand, posture strong, eyes burning with exhausted irritation."
            Mariana.c "Diablo..."
            Mariana.c "Your test. Just like you wanted."

            scene x41yes17urinatehelpbothend2 with dissolve
            Don.c "Hmmmm… let's have ourselves a little look-see."
            Don.c "..."
            Don.c "Well, now. Would you look at that."
            Don.c "No bun in the oven."
            Don.c "Seems today really is your lucky day, señorita."

            scene x41yes17urinatehelpbothend3 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v155a.mp3")
            Valeria.c "Luck had nothing to do with it."
            $ voice("<volume 1.32>audio/voice/v024/val/v156.mp3")
            Valeria.c "Now, unless you plan on humiliating her further, I think we're done here."
            $ voice("<volume 1.32>audio/voice/v024/val/v157.mp3")
            Valeria.c "She's been through more than enough for one day."
            $ voice("<volume 1.32>audio/voice/v024/val/v158.mp3")
            Valeria.c "And just so we're clear, she's staying with me now."
            $ voice("<volume 1.32>audio/voice/v024/val/v159.mp3")
            Valeria.c "She's not going anywhere with you."
            scene x41yes17urinatehelpbothend4 with dissolve
            Don.c "If I was a bad guy, I'd point to my badge, the law and all that, but… looks like the señorita's stayin' right where she is. Lucky girl."
            Don.c "Guess I just like you a bit too much, Ms. [Valeria.last_name]. Well ain't this a fine mess."
            Don.c "Bounty's gone, paperwork's a nightmare, and I ain't gettin' a damn dime outta this."

            scene x41yes17urinatehelpbothend5 with dissolve
            n "[Mariana.c] turns to [Valeria.c], eyes wide and shining. Not with fear this time, but with pure relief."
            Mariana.c "Ms. [Valeria.last_name]…"
            Mariana.c "Gracias… de verdad."
            Mariana.c "No puedo creer que... I get to stay."
            Mariana.c "Estoy tan feliz... so, so happy."

            scene x41yes17urinatehelpbothend6 with dissolve
            play audio "audio/sfx/hug1.ogg"
            Valeria.c "Oh, mi amor... ven aquí." #NO VOICE
            n "[Valeria.c] pulls her into a warm, motherly hug—tight, steady, protective—like she's welcoming family home."
            $ voice("<volume 1.32>audio/voice/v024/val/v161.mp3")
            Valeria.c "You're safe now. You hear me?"
            $ voice("<volume 1.32>audio/voice/v024/val/v162.mp3")
            Valeria.c "You're with us. And I'm not letting you go anywhere."
            $ voice("<volume 1.32>audio/voice/v024/val/v163.mp3")
            Valeria.c "From today on... you belong right here."
        "[Valeria.c] pee ({color=e809ce}{i}+1 [Mariana.c]{/color}{/i})":
            $ play_music_if_different("audio/music/cowboy1.ogg")
            if not _in_replay:
                $ intro_apply_stats(rom=[(Mariana, CharacterType.VALERIA, 1)])
            scene x41sex16urinateboth1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v99.mp3")
            Valeria.c "Calm your donkeys, horses... WHATEVER it is you cowboys wrangle."
            $ voice("<volume 1.32>audio/voice/v024/val/v100.mp3")
            Valeria.c "I can handle this."
            $ voice("<volume 1.32>audio/voice/v024/val/v101.mp3")
            Valeria.c "I didn't raise a daughter for nothing. I've got a few tricks up my sleeve."

            scene x41sex16urinateboth2 with dissolve
            Mariana.c "Help… how?"
            Mariana.c "I'm not sure about this, Miss [Valeria.c]…"

            scene x41sex16urinateboth3 with dissolve
            Mariana.c "But if you think it'll work…"
            Mariana.c "I trust you."
            $ voice("<volume 1.32>audio/voice/v024/val/v102.mp3")
            Valeria.c "Good girl. It {i}will{/i} work."
            $ voice("<volume 1.32>audio/voice/v024/val/v103.mp3")
            Valeria.c "Come on, sugar. Follow me."
            n "With quiet determination, [Valeria.c] guides [Mariana.c] into the stall and shuts the door behind them."

            scene x41yes17urinateval1 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            Mariana.c "Miss [Valeria.c]… it's useless."
            Mariana.c "Nothing's coming out. Not even a drop."
            play sound "audio/sfx/shush.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v169.mp3")
            Valeria.c "Shhh… hush now, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v170.mp3")
            Valeria.c "You've done enough. Let me take it from here."
            $ voice("<volume 1.32>audio/voice/v024/val/v171.mp3")
            Valeria.c "Hand it over."

            scene x41yes17urinateval2 with dissolve
            Mariana.c "…¿Si?"
            Mariana.c "Miss [Valeria.c]…"
            Mariana.c "You're an angel. Truly."

            scene x41yes17urinateval3 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v172.mp3")
            Valeria.c "Oh honey… don't turn me into a saint."
            $ voice("<volume 1.32>audio/voice/v024/val/v173.mp3")
            Valeria.c "I'm no angel. Just a woman doing what needs to be done."
            $ voice("<volume 1.32>audio/voice/v024/val/v174.mp3")
            Valeria.c "It's only a bit of pee. Nothing dramatic."
            $ voice("<volume 1.32>audio/voice/v024/val/v175.mp3")
            Valeria.c "And I know you'd have my back the same way if things were reversed."

            scene x41yes17urinateval4 with dissolve
            Mariana.c "No one has ever treated me like this."
            Mariana.c "I don't even know how to thank you, Miss [Valeria.short_name]..."

            scene x41yes17urinateval5 with dissolve
            play sound "audio/sfx/piss.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v176.mp3")
            Valeria.c "Shhh, none of that."
            $ voice("<volume 1.32>audio/voice/v024/val/v177.mp3")
            Valeria.c "You don't owe me a thing, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v178.mp3")
            Valeria.c "Good people deserve someone in their corner."
            $ voice("<volume 1.32>audio/voice/v024/val/v179.mp3")
            Valeria.c "And trust me... I can {i}feel{/i} when someone's good."
            $ voice("<volume 1.32>audio/voice/v024/val/v180.mp3")
            Valeria.c "Call it a mother's instinct... or just experience."
            stop sound fadeout 2.0
            scene x41yes17urinateval6 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v181.mp3")
            Valeria.c "There we go. All finished."
            Mariana.c "…Thank you, Ms. Swallows."

            scene x41yes17urinatehelpbothend1 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            play audio "audio/sfx/vjuh2.ogg"
            n "Leaving the stall with the test in hand, [Mariana.c] confidently approaches [Don.c] with fire burning in her eyes."
            Mariana.c "Diablo..."
            Mariana.c "Your test. Just like you asked."

            scene x41yes17urinatehelpbothend2 with dissolve
            Don.c "Hmmmm... let's have a little look-see shall we?"
            Don.c "Well, would you look at that."
            Don.c "No bun in the oven."
            Don.c "Seems like today is your lucky day senorita."

            scene x41yes17urinatehelpbothend3 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v182.mp3")
            Valeria.c "Luck has nothing to do with it."
            $ voice("<volume 1.32>audio/voice/v024/val/v156.mp3")
            Valeria.c "Now, unless you plan on humiliating her further, I think we're done here."
            $ voice("<volume 1.32>audio/voice/v024/val/v157.mp3")
            Valeria.c "She's been through more than enough for one day."

            scene x41yes17urinatehelpbothend4 with dissolve
            Don.c "Well ain't this a fine mess."
            Don.c "Bounty's gone, paperwork's a nightmare, and I ain't gettin' a damn dime outta this."
            Don.c "Guess the señorita's stayin' right where she is. Lucky girl."

            scene x41yes17urinatehelpbothend5 with dissolve
            n "[Mariana.c] turns to [Valeria.c], eyes wide and shining—not with fear this time but with pure relief."
            Mariana.c "Ms. [Valeria.last_name]…"
            Mariana.c "Gracias… de verdad."
            Mariana.c "No puedo creer que... I get to stay."
            Mariana.c "Estoy tan feliz... so, so happy."

            scene x41yes17urinatehelpbothend6 with dissolve
            Valeria.c "Oh, mi amor... come here." #NO VOICE
            n "[Valeria.c] pulls her into a warm, motherly hug—tight, steady, protective—like she's welcoming family home."
            $ voice("<volume 1.32>audio/voice/v024/val/v161.mp3")
            Valeria.c "You're safe now. You hear me?"
            $ voice("<volume 1.32>audio/voice/v024/val/v162.mp3")
            Valeria.c "You're with us. And I'm not letting you go anywhere."
            $ voice("<volume 1.32>audio/voice/v024/val/v163.mp3")
            Valeria.c "From today on... you belong right here."

        "Lap dance ({color=e809ce}{i}+1 [Don.c]{/color}{/i}, {color=8006d6}{i}+1 COR{/color}{/i})":
            $ play_music_if_different("audio/music/cowboy1.ogg")
            if not _in_replay:
                $ intro_apply_stats(cor=[(Valeria, 1)], rom=[(Don, CharacterType.VALERIA, 1)])
            scene x41yes17strip1 with dissolve
            n "Seeing [Don.c] gather his things and prepare to leave with [Mariana.c] in tow, she can't help but feel sorry for her."
            $ voice("<volume 1.32>audio/voice/v024/val/v189.mp3")
            Valeria.c "[Don.c]! Wait. How about this..."
            $ voice("<volume 1.32>audio/voice/v024/val/v190.mp3")
            Valeria.c "Maybe we can come up with something to forget all of this mess?"
            $ voice("<volume 1.32>audio/voice/v024/val/v192.mp3")
            Valeria.c "Perhaps a... lap dance will help change your mind and pretend this never happened?" 
            Mariana.c "Que?"
            Mariana.c "No, Ms. [Valeria.last_name]. Absolutely not. You don't need to do this..."
            Mariana.c "I'll do it. But after that, Soy libre."

            scene x41yes17strip2 with dissolve
            Don.c "You're right. No cowboy worth his saddle would turn down a deal like that."
            Don.c "Agreed."
            Don.c "Let's go senorita."

            scene x41yes17strip3 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            play audio "audio/sfx/vjuh2.ogg"
            Mariana.c "No funny business gringo. You got that?"
            Mariana.c "You can look, but no touching and that's final."
            Mariana.c "Deal?"

            scene x41yes17strip4 with hpunch
            Mariana.c "I said deal??"
            Don.c "Of course deal... I was just enjoying those curves of yours."
            Don.c "With that body of yours, you must be a very busy... dancer."

            scene x41yes17strip5 with dissolve
            Mariana.c "Ugh... enough talking."
            Mariana.c "Let's get this over with."
            Don.c "Of course."
            Don.c "Let's see what all the fuss is about."

            scene x41yes17strip6 with dissolve
            Don.c "Let's see if that ass matches those beautiful chest puppies."    
            Don.c "Turn around."    
            Don.c "Goddamn!"
            Don.c "What a sight for sore eyes."
            Don.c "I almost regret agreeing to set you free. I'd be tempted to keep this ass for myself."    

            scene x41yes17strip7 with dissolve
            Mariana.c "This ass will never be yours gringo."
            Mariana.c "Take a good look... burn it into your skull."
            Mariana.c "You won't be seeing it again."

            scene x41yes17strip8 with dissolve
            n "Determined to get whatever revenge she could, [Mariana.c] turns up the heat with [Don.c]."
            Mariana.c "You like my big juicy ass gringo?"
            Mariana.c "You'd love to stick your face between my thick ass cheeks, si?"

            scene x41yes17strip9 with dissolve
            play sound "audio/sfx/heels4.ogg"
            Mariana.c "Or maybe you'd like these long legs over your shoulders as you slide your hard, fat cock in my wet pussy?"
            Don.c "Oh you saucy banshee."
            Don.c "Quite the dirty mouth on you."

            scene x41yes17strip10 with vpunch
            play sound "audio/sfx/sit.ogg"
            Mariana.c "That's not the only dirty thing gringo."
            Mariana.c "How about this tight ass?"
            Mariana.c "Imagine it bouncing up and down... rearranging my insides."

            scene x41yes17strip11 with dissolve
            Mariana.c "HARD not to touch my tight, smooth body, si?"
            Mariana.c "It's something you can dream of while out scavenging in the desert, or whatever you cowboys do."
            Mariana.c "Hope you enjoyed."

            scene x41yes17strip12 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            Mariana.c "Time's up."
            Mariana.c "Now for you to keep your end of the bargain."
            Mariana.c "I'm free to go."

            scene x41yes17strip13 with hpunch
            play sound "audio/sfx/vjuh1.ogg"
            n "Turning her back to [Don.c], [Mariana.c] motions to leave the stall, only to have a strong hand reach up and grab her shoulder."
            Don.c "Not so fast senorita."
            Don.c "We're not quite finished here yet..."
            Don.c "I'm changing the terms of our deal."

            scene x41yes17strip14 with dissolve
            n "Waiting outside the stall [Valeria.c] suddenly hears a commotion outside the bathroom door."
            $ voice("<volume 1.32>audio/voice/v024/val/v191.mp3")
            Valeria.tc "What is going on out there?"

            scene x41yes17strip15 with dissolve
            play sound "audio/sfx/doornew.ogg"
            play audio "audio/sfx/dooropen.ogg"
            n "Not a second later, a cleaning cart bursts through the door."

            scene x41yes17strip16 with dissolve
            n "In a moment of panic, she has no choice but to hide in the stall behind her."
            n "Peeking out she sees [Evan.c] clumsily pushing the cleaning cart into the washroom."
            Evan.c "At least I found that extra frame... all's not lost."
            
            scene x41yes17strip17 with dissolve
            Evan.c "I can't believe the mess that horse made of my picture."
            Evan.c "All that work... I looked so good too (sigh)."

            scene x41yes17strip18 with dissolve
            play sound "audio/sfx/doorclose.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v193.mp3")
            Valeria.tc "Jesus! Of all the people that could walk in here!"
            $ voice("<volume 1.32>audio/voice/v024/val/v194.mp3")
            Valeria.tc "Leave it to [Evan.c] to always be in the wrong place at the wrong time!"
            $ voice("<volume 1.32>audio/voice/v024/val/v195.mp3")
            Valeria.tc "I'll just stay quiet and..."

            scene x41yes17strip19 with vpunch
            play sound "audio/sfx/valeria_gasp.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v196.mp3")
            Valeria.c "... (shocked whisper) [Mariana.c]? What the...?"

            scene x41yes17strip20 with dissolve
            n "Outside the stall [Evan.c] can be heard mumbling to himself. His footsteps echoing back and forth in the quiet washroom."
            Mariana.c "Ms. [Valeria.last_name]! I'm really sorry!"
            Mariana.c "He offered me good money. More money than I'll ever see."
            Mariana.c "I really need it right now... I'm totally broke."
            Mariana.c "I couldn't turn him down."

            scene x41yes17strip21 with dissolve
            
            Evan.c "There you go [Evan.c]."
            Evan.c "That horse just has no eye for beauty."
            Evan.c "... just hang you right here."

            scene x41yes17strip22 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v197.mp3")
            Valeria.c "Hush darling. We'll get this sorted out together."
            $ voice("<volume 1.32>audio/voice/v024/val/v198.mp3")
            Valeria.c "I've got you. Don't worry."
            $ voice("<volume 1.32>audio/voice/v024/val/v199.mp3")
            Valeria.c "Just focus on me."

            scene x41yes17strip23 with dissolve
            Evan.c "And besides..."
            Evan.c "Everyone knows the washroom has the most foot traffic."
            Evan.c "All my hard work will finally be noticed."
            Evan.c "I'm going to need a break after all this. Phew!"

            scene x41yes17strip24 with dissolve
            $ Mariana.unlock_kink(_("THIGH JOB"), notify=False)
            $ Don.unlock_kink(_("THIGH JOB"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Mariana.c.name, Don.c.name))
            play sound "audio/sfx/touch1.ogg"
            Don.c "Ahhh... there it is senorita."
            Don.c "You feel that hard dick against your pussy?"

            scene x41yes17strip25 with dissolve
            Don.c "I'd ask if you like it, but I can already feel how much you're loving it."
            Don.c "You're dripping all over it."

            scene x41yes17strip26 with dissolve
            play sound "audio/sfx/plap.ogg" loop
            play audio "audio/sfx/insert.ogg"
            Don.c "Almost there senorita."
            Don.c "Just a few more strokes and you'll get your reward."
            Mariana.c "Ah..."
            stop sound fadeout 2.0
            call vvid64 from _call_vvid64
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x41yes17strip27 with dissolve
            play sound "audio/sfx/plap.ogg" loop
            Don.c "I must thank you Miss. [Valeria.last_name]."
            Don.c "This hot pussy is fantastic, but having you in front of me... Almost makes me feel like I'm doing it with you instead of this spicy Latina."
            Don.c "Maybe I see a bit of jealousy in those beautiful blue eyes?"

            scene x41yes17strip28 with dissolve
            Don.c "Couldn't resist eh?"
            Don.c "I knew from the first time we met... you couldn't wait to get ol' [Don.c] to yourself."

            scene x41yes17strip29 with dissolve
            n "Wordlessly, [Valeria.c] opens her eyes and stares through [Don.c]."
            n "Her anger knowing no bounds as she fully understands the type of man she's dealing with."
            n "Knowing she can't leave [Mariana.c] alone with him, she continues her embrace, allowing [Don.c] to continue his onslaught of [Mariana.c]'s thighs."
        
            scene x41yes17strip31 with dissolve
            play sound "audio/sfx/plapwallfar.ogg" loop
            Evan.tc "This is it, it's perfect."
            Evan.c "Excuse me sir?"
            Evan.c "Everything okay? Sounds like a party in there."

            scene x41yes17strip32 with dissolve
            play sound "audio/sfx/plap.ogg" loop
            Don.c "All good compadre!"
            Don.c "Just trying to clean out the ol' pipes!"
            Don.c "You know how it is after a long day on the road!"

            scene x41yes17strip33 with dissolve
            play sound "audio/sfx/plapwallfar.ogg" loop
            Evan.c "Yes! Of course!"
            Evan.c "Apologies for the interruption."
            Evan.c "Just trying to finish up a couple important additions to the restaurant."
            
            scene x41yes17strip34 with dissolve
            play sound "audio/sfx/plap.ogg" loop
            Don.c "Oh fuck yeah... er... yeah, no worries."
            Don.c "I can imagine you're a busy man!"
            Don.c "Fuck that's so good..."

            scene x41yes17strip35 with dissolve
            play sound "audio/sfx/plapwallfar.ogg" loop
            Evan.c "Um, well thanks. It does look good, I must say."
            Evan.c "And you're right. I can't believe how busy I've been lately."
            Evan.c "Of course it's even worse now... my wife has vanished somewhere and left me to do everything alone!"
            Don.c "Well... ahhhh... keep up the good work!"
            Don.c "Maybe give a fella a bit of privacy now? We can continue our chat in a few minutes."
            Evan.c "Oh my! Of course! Look at me, always getting carried away... I'll just wait outside the door."
            Evan.c "Yell out if you need anything."
            Don.c "Ahhh... I think I'm good."
            Don.c "Don't worry if you hear me yell... I'm just a bit backed up here."
            Evan.c "Sure thing! Talk soon!"
            stop sound fadeout 2.0
            scene x41yes17strip36 with vpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v200.mp3")
            Valeria.c "Enough [Don.c]!"
            $ voice("<volume 1.32>audio/voice/v024/val/v201.mp3")
            Valeria.c "You're making this worse and worse by the minute."
            $ voice("<volume 1.32>audio/voice/v024/val/v202.mp3")
            Valeria.c "We're done here... both of us."
            $ voice("<volume 1.32>audio/voice/v024/val/v203.mp3")
            Valeria.c "The deal is done. She did what you asked and it's time to leave."

            scene x41yes17strip37 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            Don.c "You absolutely sure about that blondie?"

            scene x41yes17strip38 with dissolve
            Don.c "Not gonna lie... our tiny dancer here could probably use some help dealing with ol' [Don.c] junior."
            Don.c "Little [Don.c] is a tough cowboy to please."
            Mariana.c "Miss [Valeria.short_name], it's ok. You don't have to."
            Mariana.c "I did what he asked. We can just leave."

            scene x41yes17strip38choice with dissolve
            n "Looking at the wad of bills in his hand, [Valeria.c] can't help but think how the money could help both of them."
            menu:
                "Don't Accept ({color=e60712}{i}-1 COR{/i}{/color}, {color=e60712}{i}-1 [Don.c]{/color}{/i})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, -1)], rom=[(Don, CharacterType.VALERIA, -1)])
                    scene x41yes17strip38dontaccept1 with vpunch
                    $ voice("<volume 1.32>audio/voice/v024/val/v204.mp3")
                    Valeria.c "I know exactly what you're hinting at... and I have to say, I'm disgusted, [Don.c]."
                    $ voice("<volume 1.32>audio/voice/v024/val/v205.mp3")
                    Valeria.c "Whatever game you {i}thought{/i} you were playing? It ends right here."
                    $ voice("<volume 1.32>audio/voice/v024/val/v206.mp3")
                    Valeria.c "I'm a married woman, and I don't sell myself for a cowboy's pocket change."
                    $ voice("<volume 1.32>audio/voice/v024/val/v207.mp3")
                    Valeria.c "If you have even a single shred of dignity left, you'll go out there and keep my thick-headed husband busy for a few minutes."
                    $ voice("<volume 1.32>audio/voice/v024/val/v208.mp3")
                    Valeria.c "Let us walk out of here with at least a little pride intact."
                    $ voice("<volume 1.32>audio/voice/v024/val/v209.mp3")
                    Valeria.c "It's the bare minimum you can do after all this."

                    scene x41yes17strip39accept23 with dissolve
                    play sound "audio/sfx/scrub1.ogg"
                    Evan.c "Ahhh, nothing more satisfying than the pristine shine of white porcelain."
                    Evan.c "You've done it again, [Evan.c]…"
                    Evan.c "Clean enough to eat off of!"

                    scene x41yes17strip39accept24 with vpunch
                    play sound "audio/sfx/glass_shatter2.ogg"
                    play audio "audio/sfx/door2.ogg"
                    n "The stall door cracks open just enough for [Don.c] to squeeze through."
                    n "As he pushes it carelessly, [Evan.c]'s picture slips from the frame and crashes to the floor."

                    scene x41yes17strip39accept25 with dissolve
                    play sound "audio/sfx/glasswalk.ogg"
                    n "Spotting the perfect chance to irritate the oblivious janitor, [Don.c] grinds his heel through the shards."
                    n "The sickening crunch finally snaps [Evan.c] out of his cleaning trance."

                    scene x41yes17strip39accept26 with hpunch
                    Evan.c "Ahhhh! No! No, no, no!"
                    Evan.c "Not again!"
                    Evan.c "You really should watch where you're wal—"


                    scene x41yes17strip39accept27 with dissolve
                    Don.c "[Evan.c], right?"
                    Evan.c "Huh? Oh... yeah. That's me."
                    Don.c "[Evan.c]… that's a fine name. Y'know, it reminds me of a cowboy I used to ride with. He went by [Evan.c] too."
                    Evan.c "Went? What do you mean {i}went{/i}? Something happen to him?"
                    Don.c "You could say that."
                    Don.c "Now c'mon, lend me your ear for a minute."
                    n "He turns [Evan.c] slightly away from the stall as he begins his tale."

                    scene x41yes17strip39accept28 with dissolve
                    Don.c "We'd been ridin' the trail for a few days, lookin' for a gypsy camp folks swore was somewhere near our grounds."
                    Don.c "Word was they were a band of, how do I put this nicely, {i}extremely{/i} well-endowed gypsy women. You catch my drift?"
                    Evan.c "Crystal clear, sir. I'm all ears."
                    Don.c "Good man... so we kept ridin' for days, until one evenin' we {i}finally{/i} saw it."
                    Evan.c "Saw what?"
                    Don.c "The unmistakable silhouette of a whole group of busty, tiny-legged pygmy gypsies, just a couple hundred yards ahead."
                    Don.c "Nothin' but tits, ass, and the shortest damn legs you ever laid eyes on."
                    Don.c "Needless to say… the juices started flowin'. If you know what I mean."
                    Evan.c "ABSOLUTELY! Please continue!"
                    n "With that, [Don.c] fulfills his side of the deal, gently pulling [Evan.c] away to give the girls a quick and silent escape."
                "Accept ({color=e809ce}{i}+1 [Don.c]{/color}{/i}, {color=8006d6}{i}+2 COR{/color}{/i}, {color=009E39}{i}+$200{/i}{/color})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, 2)], rom=[(Don, CharacterType.VALERIA, 1)], money=[(Valeria, 200)])

                    play sound "audio/sfx/money1.ogg"
                    scene x41yes17strip39accept1 with dissolve
                    n "Reaching over [Valeria.c] grabs the wad of bills from him outstretched hand."
                    $ voice("<volume 1.32>audio/voice/v024/val/v210.mp3")
                    Valeria.c "Fine. You have a deal."
                    Mariana.c "Miss [Valeria.short_name]?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v211.mp3")
                    Valeria.c "It's okay sugar. I'll be right here."
                    $ voice("<volume 1.32>audio/voice/v024/val/v212.mp3")
                    Valeria.c "That much money will really help... both of us."

                    scene x41yes17strip39accept2 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v213.mp3")
                    Valeria.c "Well? What are you waiting for?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v214.mp3")
                    Valeria.c "Let's get this show on the road."
                    $ voice("<volume 1.32>audio/voice/v024/val/v215.mp3")
                    Valeria.c "You need to make it fast though... we can't be in here all day."

                    scene x41yes17strip39accept3 with dissolve
                    $ Mariana.unlock_kink(_("HANDJOB"))
                    play sound "audio/sfx/touch1.ogg"
                    Don.c "Ahhh... good choice."
                    Don.c "And don't you worry ladies."
                    Don.c "Ol' [Don.c] can be as fast as a roadrunner when he needs to be."
                    Don.c "Now senorita, grab that cock and give me a little squeeze."
                    call vvid20 from _call_vvid20
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept4 with dissolve
                    play sound "audio/sfx/handjob2_slow.ogg" loop
                    n "[Mariana.c] tentatively wraps her fingers around his swollen shaft."
                    n "Looking up at him, her soft hands slowly stroke his engorged member."
                    Don.c "I see that look your in your eyes senorita."
                    Don.c "No reason to be shy now..."
                    Don.c "Time to get that pretty mouth working."
                    call vvid19 from _call_vvid19
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    
                    stop sound fadeout 2.0
                    scene x41yes17strip39accept5 with dissolve
                    play sound "audio/sfx/SWFSlosh11.ogg"
                    n "No argument or hesitation comes from [Mariana.c] as she begins rubbing his leaking cock head over her tongue."
                    Don.c "Rootin' fuckin' tootin'!"
                    Don.c "Not hard to see why you're in the business you're in!"
                    Don.c "That tongue so soft and wet it could water a desert!"
                    Don.c "Wrap those lips 'round it. I want to feel that mouth."
                    call vvid18 from _call_vvid18
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept6 with dissolve
                    $ Mariana.unlock_kink(_("BLOWJOB"))
                    play sound "audio/sfx/touch1.ogg"
                    n "Sliding her hand to base of his shaft, she slides his cock further down her throat."
                    n "His head reaching just far enough back to trigger her gag reflex."
                    Mariana.c "GLURK... cough..."
                    call vvid16 from _call_vvid16
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept7 with dissolve
                    play sound "audio/sfx/handjob1.ogg" loop
                    n "The pleasure too great, he is unable to contain himself and thrusts his hips forward, driving his cock down her throat."
                    Mariana.c "cough!... glurk... glurk..."
                    Don.c "Good fucking girl! You're a real goddamn pro!"
                    stop sound fadeout 2.0
                    call vvid15 from _call_vvid15
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept8 with dissolve
                    play sound "audio/sfx/handjob2.ogg" loop
                    n "With both women at his feet, [Don.c] continues his now relentless attack on her throat."
                    n "Each thrust forcing a series of gags and coughs from [Mariana.c]."
                    n "Never slowing down or backing off, she allows [Don.c] to pound her face over and over."
                    stop sound fadeout 2.0
                    scene x41yes17strip39accept9 with dissolve
                    Don.c "Whoa, whoa now."
                    Don.c "You're like one of them there goddamn fleshlights!"
                    Don.c "Give ol' [Don.c] a breather. Phew!"
                    n "Never fully stopping, her lips remain sealed around his head."
                    n "As if waiting further instructions, her tongue continually works around the remaining shaft in her mouth."
                    call vvid14 from _call_vvid14
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    
                    scene x41yes17strip39accept10 with dissolve
                    Don.c "How about you buttercup?"
                    Don.c "I see eyeballing [Don.c]'s big old meat."
                    Don.c "Aren't you gonna join in?"
                    Don.c "I'm sure a lady with your... experience, could teach our girl here a few new moves?"
                    Don.c "Don't be shy."
                    Don.c "There's plenty to go around hehe."

                    scene x41yes17strip39accept11 with dissolve
                    $ Valeria.unlock_kink(_("HANDJOB"))
                    play sound "audio/sfx/chpok3.ogg"
                    n "[Valeria.c] firmly grips the spit soaked shaft and expertly begins stroking the top half of his veiny member."
                    Don.c "Leapin' lizards! I was right!"
                    Don.c "Easy to tell this ain't the first rodeo you've worked is it darlin?"
                    call vvid13 from _call_vvid13
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept12 with dissolve
                    play sound "audio/sfx/hlup2.ogg"
                    Don.c "Pay attention [Mariana.c]... this woman is a fuckin' pro!"
                    Don.c "You could learn a thing or two from her."
                    Don.c "Might help you earn some extra bucks at that cock sleeve job of yours!"
                    call vvid12 from _call_vvid12
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept13 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v216.mp3")
                    Valeria.c "You either keep your voice down, or this ends right now."
                    $ voice("<volume 1.32>audio/voice/v024/val/v217.mp3")
                    Valeria.c "My husband is just outside the door."
                    $ voice("<volume 1.32>audio/voice/v024/val/v218.mp3")
                    Valeria.c "You obviously don't care, but I do."
                    Don.c "Don't be so cold Miss Swallows. He can't hear nothing."
                    Don.c "Besides, it adds to the excitement wouldn't y'all say?"
                    call vvid07 from _call_vvid07
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept14 with dissolve
                    n "A feeling of restlessness rises in [Mariana.c]'s body as she watches [Valeria.c] suck the cock in front of them."
                    n "Not knowing what else she can do, she slides behind [Valeria.c] and removes her sundress."
                    n "Both women, now fully naked, continue their work on [Don.c]'s member."
                    scene x41yes17strip39accept14a with dissolve
                    play sound "audio/sfx/fingeringslow.ogg"
                    Don.c "Come on now [Valeria.short_name]... you've got more tricks up your sleeve than that."
                    Don.c "We're gonna be here all day if you keep acting like a granny."
                    stop sound fadeout 2.0
                    call vvid06 from _call_vvid06
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept15 with dissolve
                    $ Valeria.unlock_kink(_("BLOWJOB"))
                    play sound "audio/sfx/touch1.ogg"
                    n "Though disgusted with the situation, her pride gets the better of her."
                    $ voice("<volume 1.32>audio/voice/v024/val/v219.mp3")
                    Valeria.tc "Oh, this man!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v220.mp3")
                    Valeria.tc "Granny!?"
                    n "Her resolve now concrete, she grips his cock harder and begins rapidly flicking her tongue on his frenelum."
                    $ voice("<volume 1.32>audio/voice/v024/val/v221.mp3")
                    Valeria.tc "See how long you last now you prick."
                    call vvid11 from _call_vvid11
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept16 with dissolve
                    play sound "audio/sfx/fingering.ogg" loop
                    n "As if on cue, his cock swells even larger in her hands."
                    n "His sticky precum leaks on to her tongue."
                    n "She knows he's close and begins to feverishly pump his cock with her hand."
                    call vvid10 from _call_vvid10
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene x41yes17strip39accept17 with dissolve
                    n "[Mariana.c] also sensing he's close, begins to squeeze her ample chest, hoping the added stimulation will end all of this quicker."
                    Mariana.c "Are you going to fill her mouth Mr. [Don.last_name]?"
                    Mariana.c "Fill it full of your hot cum?"
                    Don.c "As sure as shit in a cat I am!"
                    Don.c "Here it comes!!"
                    stop sound fadeout 2.0
                    scene x41yes17strip39accept18 with dissolve
                    play sound "audio/sfx/squirt1.ogg"
                    n "[Don.c] violently erupts into her mouth."
                    n "The massive amount of cum almost instantly filling her up."
                    Don.c "YES!!! Keeping stroking it!"

                    scene x41yes17strip39accept19 with dissolve
                    play sound "audio/sfx/gulp.ogg"
                    n "[Valeria.c] let's an ungodly amount of cum slide down the back of her throat."
                    n "The sheer volume pours into her mouth."
                    n "An overwhelming feeling of almost drowning in his sticky splooge overtakes her thoughts as she pulls his cock away from her mouth."

                    scene x41yes17strip39accept20 with dissolve
                    play sound "audio/sfx/cum3.ogg"
                    n "Unable to stomach any more, the remaining cum drools down her chin as [Don.c]'s orgasm's continue in wave after wave."
                    n "[Valeria.c] simply watches in disgust as his body is racked in pleasure."

                    scene x41yes17strip39accept21 with dissolve
                    Don.c "(breathlessly) Goddamn sweet honeysuckle!"
                    Don.c "I don't know if there's ever been a better suck-job given on this green earth!"
                    Don.c "You can learn a lot from her senorita."
                    Don.c "Fuck!"

                    scene x41yes17strip39accept22 with vpunch
                    n "Wiping her face and covering her chest, [Valeria.c] rises to meet [Don.c] face to face."
                    $ voice("<volume 1.32>audio/voice/v024/val/v222.mp3")
                    Valeria.c "Fun time is over."
                    $ voice("<volume 1.32>audio/voice/v024/val/v223.mp3")
                    Valeria.c "If you have any decency left in your body, you'll at least go out there and distract my numbskull husband for a few minutes."
                    $ voice("<volume 1.32>audio/voice/v024/val/v224.mp3")
                    Valeria.c "Help us get out of here with a little bit of pride."
                    $ voice("<volume 1.32>audio/voice/v024/val/v225.mp3")
                    Valeria.c "It's the least you can do."

                    scene x41yes17strip39accept23 with dissolve
                    play sound "audio/sfx/scrub1.ogg"
                    Evan.c "Ahhh, nothing more satisfying than the pristine shine of white porcelain."
                    Evan.c "You've done it again, [Evan.c]…"
                    Evan.c "Clean enough to eat off of!"

                    scene x41yes17strip39accept24 with vpunch
                    play sound "audio/sfx/glass_shatter2.ogg"
                    play audio "audio/sfx/door2.ogg"
                    n "The stall door cracks open just enough for [Don.c] to squeeze through."
                    n "As he pushes it carelessly, [Evan.c]'s picture slips from the frame and crashes to the floor."

                    scene x41yes17strip39accept25 with dissolve
                    play audio "audio/sfx/glasswalk.ogg"
                    n "Spotting the perfect chance to irritate the oblivious janitor, [Don.c] grinds his heel through the shards."
                    n "The sickening crunch finally snaps [Evan.c] out of his cleaning trance."

                    scene x41yes17strip39accept26 with vpunch
                    Evan.c "Ahhhh! No! No, no, no!"
                    Evan.c "Not again!"
                    Evan.c "You really should watch where you're wal—"


                    scene x41yes17strip39accept27 with dissolve
                    Don.c "[Evan.c], right?"
                    Evan.c "Huh? Oh, yeah. That's me."
                    Don.c "[Evan.c]… that's a fine name. Y'know, it reminds me of a cowboy I used to ride with. He went by [Evan.c] too."
                    Evan.c "Went? What do you mean {i}went{/i}? Something happen to him?"
                    Don.c "You could say that."
                    Don.c "Now c'mon, lend me your ear for a minute."
                    n "He turns [Evan.c] slightly away from the stall as he begins his tale."

                    scene x41yes17strip39accept28 with dissolve
                    Don.c "We'd been ridin' the trail for a few days, lookin' for a gypsy camp folks swore was somewhere near our grounds."
                    Don.c "Word was they were a band of, how do I put this nicely, {i}extremely{/i} well-endowed gypsy women. You catch my drift?"
                    Evan.c "Indeed I do! I'm all ears good sir."
                    Don.c "Good man... so we kept ridin' for days, until one evenin' we {i}finally{/i} saw it."
                    Evan.c "Saw what?"
                    Don.c "The unmistakable silhouette of a whole group of busty, tiny-legged pygmy gypsies, just a couple hundred meters ahead."
                    Don.c "Nothin' but tits, ass, and the shortest damn legs you ever laid eyes on."
                    Don.c "Needless to say… the juices started flowin'. If you know what I mean."
                    Evan.c "ABSOLUTELY! Please continue!"
                    n "With that, [Don.c] fulfills his side of the deal, gently pulling [Evan.c] away to give the girls a quick and silent escape."
    stop music fadeout 2.0
    return

label v04_2:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "Wait for Evan ({color=e809ce}{i}+1 [Evan.c]{/color}{/i}, {color=e60712}{i}-1 [Mariana.c]{/color}{/i})":
            $ play_music_if_different("audio/music/funk_edit.ogg")
            if not _in_replay:
                $ intro_apply_stats(rom=[(Evan, CharacterType.VALERIA, 1), (Mariana, CharacterType.VALERIA, -1)])
            scene x144evan1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v399.mp3")
            Valeria.c "Thank you for the offer, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v400.mp3")
            Valeria.c "Really, you're too precious for even suggesting that."
            $ voice("<volume 1.32>audio/voice/v024/val/v400a.mp3")
            Valeria.c "But we can't use breast milk, unfortunately."
            $ voice("<volume 1.32>audio/voice/v024/val/v401.mp3")
            Valeria.c "If the health inspector caught wind of that, we'd be shut down faster than [Evan.c]'s brain cells disappear."
            $ voice("<volume 1.32>audio/voice/v024/val/v402.mp3")
            Valeria.c "So... we'll just wait for [Evan.c]."
            $ voice("<volume 1.32>audio/voice/v024/val/v403.mp3")
            Valeria.c "He should be here in just a few more minutes. Probably."

            scene x144evan2 with dissolve
            n "Several very long, very silent minutes pass…"
            n "Still no sign of [Evan.c]."
            $ voice("<volume 1.32>audio/voice/v024/val/v365.mp3")
            Valeria.tc "Unbelievable."
            $ voice("<volume 1.32>audio/voice/v024/val/v405.mp3")
            Valeria.tc "The one time I need him to be competent for more than five seconds..."
            $ voice("<volume 1.32>audio/voice/v024/val/v406.mp3")
            Valeria.tc "Alright. No choice. I'll have to face Señor Sunglasses myself."
            $ voice("<volume 1.32>audio/voice/v024/val/v407.mp3")
            Valeria.tc "God help me."

            scene x144evan3 with dissolve
            n "[Valeria.c] glances at the door one last time, realizing [Evan.c] isn't coming, then quickly turns and heads toward [Pedro.c]."

            scene x144evan4 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v408.mp3")
            Valeria.c "Excuse me, sir?"
            $ voice("<volume 1.32>audio/voice/v024/val/v409.mp3")
            Valeria.c "Mister [Pedro.last_name]?"
            $ voice("<volume 1.32>audio/voice/v024/val/v410.mp3")
            Valeria.c "I'm afraid we've run out of fresh milk."
            $ voice("<volume 1.32>audio/voice/v024/val/v411.mp3")
            Valeria.c "It seems our… 'supplier'… forgot to include it in our delivery."
            $ voice("<volume 1.32>audio/voice/v024/val/v412.mp3")
            Valeria.c "My deepest apologies for the inconvenience."
            $ voice("<volume 1.32>audio/voice/v024/val/v413.mp3")
            Valeria.c "If you'd like to wait a moment—"

            scene x144evan5 with dissolve
            Pedro.c "Wait?!"
            Pedro.c "Do I look like a man who has time to stand around twiddling my thumbs?"
            Pedro.c "This level of incompetence is absolutely unacceptable."

            scene x144evan6 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v414.mp3")
            Valeria.c "Mr. [Pedro.last_name], I'm not sure what kind of man you consider yourself to be,"
            $ voice("<volume 1.32>audio/voice/v024/val/v415.mp3")
            Valeria.c "But I've apologized, offered to remake your order, and even put your meal on the house."
            $ voice("<volume 1.32>audio/voice/v024/val/v416.mp3")
            Valeria.c "If that still isn't enough for you, then you're more than welcome to leave."
            $ voice("<volume 1.32>audio/voice/v024/val/v417.mp3")
            Valeria.c "We don't bully our staff here."

            scene x144mar40val8 with dissolve
            Pedro.c "You know what..."
            Pedro.c "[Valeria.short_name], was it?"

            scene x144mar41 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            Pedro.c "Perhaps I was a bit… harsh earlier."
            Pedro.c "Let me 'make it up to you.'"

            scene x144mar42 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            n "He slips a hand into his jacket, pulling out a glossy business card with a flourish that makes her stomach turn."
            n "[Valeria.c] accepts it only because refusing would mean touching him longer."
            $ Valeria.add_item("valbusinesscard")

            scene x144mar43 with dissolve
            n "The card reads: '[Pedro.c]'s PP Pumper'"
            Pedro.c "My door is always open for a woman of your…"
            Pedro.c "Talents."
            Pedro.c "And your new hire as well."
            Pedro.c "We're always looking for fresh faces at my establishment."
            n "He flashes a slimy grin, turns on his heel, and leaves the restaurant like he owns the place."
            n "[Valeria.c] exhales slowly, resisting the urge to burn the card on the spot."
            stop music fadeout 2.0
            scene x144mar44 with dissolve
            play music "audio/music/conversation6.ogg" fadein 2.0
            Mariana.c "Miss [Valeria.short_name]? Are you okay?"
            $ voice("<volume 1.32>audio/voice/v024/val/v418.mp3")
            Valeria.c "Hm? Oh yes, sugar. I'm alright. Just needed a second to breathe."
            Mariana.c "Ese gringo... he's bad news. Stay far away from el diablo."
            Mariana.c "Can I... ask you something?"
            $ voice("<volume 1.32>audio/voice/v024/val/v419.mp3")
            Valeria.c "Of course, sweetheart. Anything."
            Mariana.c "I... don't have anywhere to stay tonight."
            Mariana.c "Is there maybe… somewhere here I could sleep? Just for one night?"
            
            scene x144mar45 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v420.mp3")
            Valeria.c "Oh, honey. Oh my goodness, pumpkin."
            $ voice("<volume 1.32>audio/voice/v024/val/v421.mp3")
            Valeria.c "You don't even have to ask."
            $ voice("<volume 1.32>audio/voice/v024/val/v423.mp3")
            Valeria.c "You're staying here, and that's final."
            $ voice("<volume 1.32>audio/voice/v024/val/v424.mp3")
            Valeria.c "You are not spending a single night out on the street, not while I'm breathing."
            $ voice("<volume 1.32>audio/voice/v024/val/v425.mp3")
            Valeria.c "Let me grab some blankets and fix up the storage room."
            $ voice("<volume 1.32>audio/voice/v024/val/v426.mp3")
            Valeria.c "We'll get you warm, fed, and cozy as a bug in a rug, alright?"

        "Milking [Mariana.c] ({color=e809ce}{i}+1 [Mariana.c]{/color}{/i}, {color=e60712}{i}-1 [Evan.c]{/color}{/i})":
            $ play_music_if_different("audio/music/funk_edit.ogg")
            if not _in_replay:
                $ intro_apply_stats(rom=[(Evan, CharacterType.VALERIA, -1), (Mariana, CharacterType.VALERIA, 1)])
            scene x144mar1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v427.mp3")
            Valeria.c "[Mariana.c], you're a genius!"
            $ voice("<volume 1.32>audio/voice/v024/val/v428.mp3")
            Valeria.c "This can totally work!"
            $ voice("<volume 1.32>audio/voice/v024/val/v429.mp3")
            Valeria.c "Let's give it a try!"

            scene x144mar2 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            n "With a steady breath, [Mariana.c] removes her top, exposing her large, swollen breasts."
            Mariana.c "It should only take a second."
            Mariana.c "At least... it usually only takes a second."

            scene x144mar3 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            Mariana.c "Maybe… could you cover your eyes?"
            Mariana.c "I'm a bit shy doing this in front of someone. I don't want you to think badly of me."

            scene x144mar4 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v430.mp3")
            Valeria.c "Of course, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v431.mp3")
            Valeria.c "And don't you worry for a second."
            $ voice("<volume 1.32>audio/voice/v024/val/v432.mp3")
            Valeria.c "There's nothing wrong or embarrassing about this, okay?"
            $ voice("<volume 1.32>audio/voice/v024/val/v433.mp3")
            Valeria.c "You just tell me when you're ready."

            scene x144mar5 with dissolve
            n "Gently holding her right breast, she massages around her nipple with practiced care."
            n "Trying to coax the milk out the way she's done many times before."
            call vvid24 from _call_vvid24_v04_2
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x144mar6 with dissolve
            play sound "audio/sfx/waterdrop.ogg"
            n "A few minutes pass, but only a couple small drops appear."
            Mariana.c "Mierda..."
            call vvid23 from _call_vvid23_v04_2
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x144mar7 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v434.mp3")
            Valeria.c "What is it, honey?"
            $ voice("<volume 1.32>audio/voice/v024/val/v435.mp3")
            Valeria.c "Are you feeling alright over there?"
            Mariana.c "Nothing's coming out."
            Mariana.c "I'm sorry… I guess I'm just tense. It normally never takes this long."

            scene x144mar8 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v436.mp3")
            Valeria.c "Sweetheart, listen… I breastfed [Zoey.c] when she was a baby."
            $ voice("<volume 1.32>audio/voice/v024/val/v437.mp3")
            Valeria.c "There were plenty of times when my milk wouldn't flow right away."
            $ voice("<volume 1.32>audio/voice/v024/val/v438.mp3")
            Valeria.c "It happens to the best of us, trust me."
            $ voice("<volume 1.32>audio/voice/v024/val/v439.mp3")
            Valeria.c "I learned a few tricks back then… if you'd like me to help you try them?"

            scene x144mar9 with dissolve
            Mariana.c "You can... try... if you think it will work?"

            scene x144mar10 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v440.mp3")
            Valeria.c "I can't promise it'll work, but I'm sure willing to give it a try if you are?"
            Mariana.c "Si Miss [Valeria.c]."
            Mariana.c "I trust you. Please try."

            scene x144mar11 with dissolve
            # Batch notify so the two unlocks show as a single combined update
            $ Mariana.unlock_kink(_("BREASTFEEDING"), notify=False)
            $ Valeria.unlock_kink(_("BREASTFEEDING"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Mariana.c.name, Valeria.c.name))
            n "Grabbing the swollen breast in her hand, [Valeria.short_name] gives the erect nipple a gentle lick as her mouth moves closer and closer."
            n "The drops of [Mariana.c]'s milk leaving a sweet taste on the tip of her tongue."

            scene x144mar12 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            n "Firmly squeezing the nipple with her right hand, [Valeria.c] latches on and hungrily begins sucking her fully erect nipple."
            n "Her full lips creating a perfect seal around her areola."

            scene x144mar13 with dissolve
            play sound "audio/sfx/drop6.ogg"
            n "Stumbling back, [Mariana.c] momentarily loses her balance, leaning against the counter for support."
            Mariana.c "Ahh! Dios Mio!"

            scene x144mar14 with dissolve
            n "The unexpected arousal between her legs takes her back for a second."
            Mariana.c "Are you sure about this?"
            Mariana.c "There still seems to be nothing coming."

            scene x144mar15 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v441.mp3")
            Valeria.c "Trust me sugar."
            $ voice("<volume 1.32>audio/voice/v024/val/v442.mp3")
            Valeria.c "I know exactly what I'm doing."
            $ voice("<volume 1.32>audio/voice/v024/val/v443.mp3")
            Valeria.c "You ready to try again?"
            Mariana.c "S...Si..."
            $ voice("<volume 1.32>audio/voice/v024/val/v444.mp3")
            Valeria.c "Good. Now just relax. This will only take a sec."

            scene x144mar16 with dissolve
            n "Cupping her hands she once again places both around [Mariana.c]'s areola."
            n "Gently scooping her heavy tit in her hands, she begins slowly pumping and squeezing."
            call vvid22 from _call_vvid22_v04_2
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x144mar17 with dissolve
            play sound "audio/sfx/chmok2.ogg"
            n "The feel of her soft hands and practiced motions gradually tease [Mariana.c]'s nipple, until it practically screams to jump off her breast."
            n "Puckering her lips as if to kiss a lover, [Valeria.c] clamps the very tip of the rock hard nipple between her top and bottom lip."
            n "Continuing to pump and squeeze while firmly sealed to her nipple elicits a quiet moan from a now very relaxed [Mariana.c]."
            call vvid21 from _call_vvid21_v04_2
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene x144mar18 with dissolve
            play sound "audio/sfx/breath.ogg"
            Mariana.c "Hmmmm..."
            Mariana.c "Si. Mas dificil..."

            scene x144mar19 with dissolve
            play sound "audio/sfx/slurp5.ogg"
            n "Pulling the massive breast toward her wet mouth, she stops pumping and firmly squeezes."
            n "Twirling her tongue around the nipple as she forcefully slurps it deeper into her mouth pushes [Mariana.c] over the edge."
            n "Ahhhhh... SI!"
            n "The first consistent trickle of sweet milk begins to flow into [Valeria.c]'s mouth."

            scene x144mar20 with dissolve
            play sound "audio/sfx/cum3.ogg"
            n "Whether enjoying the increased sexual tension, or simply concentrating on the job at hand, she closes her eyes."
            n "Swallowing the first mouthful, she maintains her suction until she can feel [Mariana.c]'s full flow."

            scene x144mar21 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            Valeria.c "MWAH!"
            $ voice("<volume 1.32>audio/voice/v024/val/v445.mp3")
            Valeria.c "There we go baby!"
            $ voice("<volume 1.32>audio/voice/v024/val/v446.mp3")
            Valeria.c "You did it!!"

            scene x144mar22 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v447.mp3")
            Valeria.c "I knew you had it in you, dear."
            Mariana.c "Only because you helped me, Miss [Valeria.short_name]."
            Mariana.c "(blushing) You... you were very gentle."
            $ voice("<volume 1.32>audio/voice/v024/val/v447a.mp3")
            Valeria.c "Oh hush, sweetheart."
            $ voice("<volume 1.32>audio/voice/v024/val/v448.mp3")
            Valeria.c "You did the hard part. I just guided you a little."

            scene x144mar23 with dissolve
            play sound "audio/sfx/waterdrop2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v449.mp3")
            Valeria.c "Looks like we've got more than enough to work with."
            Mariana.c "Sí… this one, and maybe another if you need."
            stop sound fadeout 2.0
            scene x144mar24 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v450.mp3")
            Valeria.c "My goodness, sugar-pie."
            $ voice("<volume 1.32>audio/voice/v024/val/v451.mp3")
            Valeria.c "This one cup is already a blessing."
            $ voice("<volume 1.32>audio/voice/v024/val/v452.mp3")
            Valeria.c "If we ever run low again, I know who I can count on."
            Valeria.c "(soft chuckle)"
            $ voice("<volume 1.32>audio/voice/v024/val/v454.mp3")
            Valeria.c "Alright, sweetheart... let's finish up."
            $ voice("<volume 1.32>audio/voice/v024/val/v455.mp3")
            Valeria.c "Our customer asked for fresh milk? Well—"
            $ voice("<volume 1.32>audio/voice/v024/val/v456.mp3")
            Valeria.c "This is the freshest in the whole town."

            scene x144mar25 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v457.mp3")
            Valeria.c "My sincerest apologies for the wait, Mr. [Pedro.last_name]."
            $ voice("<volume 1.32>audio/voice/v024/val/v458.mp3")
            Valeria.c "Our neighbor was kind enough to bring us some milk on short notice."

            scene x144mar26 with dissolve
            play sound "audio/sfx/tea.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v459.mp3")
            Valeria.c "A freshly brewed latte, made with the freshest milk in the city."
            $ voice("<volume 1.32>audio/voice/v024/val/v460.mp3")
            Valeria.c "I hope everything is to your liking."

            scene x144mar27 with dissolve
            play sound "audio/sfx/cupdrop.ogg"
            Mariana.c "Su café, señor."
            Mariana.c "Perdón por la espera."

            scene x144mar28 with dissolve
            Mariana.c "Can I get you anything els—"

            scene x144mar28a with hpunch
            n "Mid-sentence, [Mariana.c] feels a sudden familiar warmth beneath her pasties."
            n "Mortified, she instinctively crosses her arms, trying to hide the small leak forming."
            Mariana.c "...anything else, señor?"

            scene x144mar29 with dissolve
            Pedro.c "No. No, nothing else."
            Pedro.c "Just stand right there until I know I'm getting what I paid for."

            scene x144mar30 with dissolve
            play sound "audio/sfx/slurp1.ogg"
            n "He lifts the cup, giving it a cautious sniff before taking a slow, exaggerated sip."
            Pedro.c "Sluuuurp..."
            stop sound fadeout 2.0
            scene x144mar31 with dissolve
            play sound "audio/sfx/slurp4.ogg"
            n "His eyes suddenly widen, like he's just tasted the elixir of life."
            Pedro.c "SSSLLLUUUURPP—oh my... my GOD..."
            stop sound fadeout 2.0
            scene x144mar32 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v461.mp3")
            Valeria.c "Well?"
            $ voice("<volume 1.32>audio/voice/v024/val/v462.mp3")
            Valeria.c "Is everything acceptable... sir?"

            scene x144mar33 with dissolve
            Pedro.c "Acceptable?"
            Pedro.c "Acceptable?! This is... this is OUTSTANDING!"
            Pedro.c "Fantastic!!"
            Pedro.c "I don't think I've EVER had a latte this good."
            Pedro.c "And the milk? Fresh? Fresh doesn't even BEGIN to describe it."
            Pedro.c "It tastes like it was harvested in heaven."
            Pedro.c "Give my sincerest thanks to your... neighbor."

            scene x144mar34 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v463.mp3")
            Valeria.c "I'm so very pleased to hear that."
            $ voice("<volume 1.32>audio/voice/v024/val/v464.mp3")
            Valeria.c "So I suppose we no longer have a misunderstanding?"
            $ voice("<volume 1.32>audio/voice/v024/val/v465.mp3")
            Valeria.c "Certainly a report won't be necessary."
            $ voice("<volume 1.32>audio/voice/v024/val/v466.mp3")
            Valeria.c "If there's nothing else, we'll leave you to your coffee."
            $ voice("<volume 1.32>audio/voice/v024/val/v467.mp3")
            Valeria.c "And of course, your meal is on the house."
            n "With that, [Valeria.c] turns to leave, though Pedro remains frozen, still clutching the cup like a priceless treasure."

            scene x144mar35 with dissolve
            play sound "audio/sfx/vjuh1.ogg"
            n "Suddenly, [Pedro.c]'s arm shoots out, his fingers clamping around [Valeria.c]'s wrist with a cold, possessive grip."
            Pedro.c "Actually... there is something else I want."
            Pedro.c "We're missing a little... condiment."
            $ voice("<volume 1.32>audio/voice/v024/val/v468.mp3")
            Valeria.c "Sugar, cream, milk, sweetener... looks like everything is here."
            Pedro.c "Not everything."
            Pedro.c "I want you to spit in my cup."

            scene x144mar36 with hpunch
            n "For a moment, the world seems to stop. His request is so vile, so abrupt, that it hits her like a physical blow."
            $ voice("<volume 1.32>audio/voice/v024/val/v469.mp3")
            Valeria.c "I'm sorry, did you just say... spit?"
            Pedro.c "You heard me."
            Pedro.c "Go on."
            Pedro.c "Spit. A lot. Don't hold back."
            Pedro.c "I'll pay extra. You look like someone who could really use it."
            $ voice("<volume 1.32>audio/voice/v024/val/v470.mp3")
            Valeria.c "What kind of twisted—"

            scene x144mar37 with dissolve
            Mariana.c "Miss [Valeria.short_name]?"
            Mariana.c "If you want... I can do it."
            Mariana.c "No me gusta... but money is money."
            Mariana.c "And we need it."
            Pedro.c "See? She understands value."
            Pedro.c "Maybe she's the smart one here."
            n "The way he looks at [Mariana.c] makes her shrink back. He's clearly sizing her up, and enjoying every second of their discomfort."

            scene x144mar38choice with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v471.mp3")
            Valeria.tc "How do I keep ending up with creeps like this?"
            $ voice("<volume 1.32>audio/voice/v024/val/v472.mp3")
            Valeria.tc "I should just throw him out… but would he retaliate?"
            $ voice("<volume 1.32>audio/voice/v024/val/v473.mp3")
            Valeria.tc "One complaint from a man like him could crush this place."
            $ voice("<volume 1.32>audio/voice/v024/val/v474.mp3")
            Valeria.tc "[Mariana.c] says she's willing… but she's shaken. She shouldn't have to degrade herself again."
            $ voice("<volume 1.32>audio/voice/v024/val/v475.mp3")
            Valeria.tc "We could both spit and get it over with… but the thought makes my skin crawl."
            $ voice("<volume 1.32>audio/voice/v024/val/v476.mp3")
            Valeria.tc "Still... I'm the owner. This place is my responsibility."

            menu:
                "Both spit ({color=e809ce}{i}+2 [Pedro.c]{/color}{/i}, {color=8006d6}{i}+2 COR{/color}{/i}, {color=009E39}{i}+$250{/i}{/color})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, 2)], rom=[(Pedro, CharacterType.VALERIA, 2)], money=[(Valeria, 250)])
                        $ Valeria.unlock_kink(_("SPIT PLAY"), notify=False)
                        $ Mariana.unlock_kink(_("SPIT PLAY"), notify=False)
                        $ Pedro.unlock_kink(_("SPIT PLAY"), notify=False)
                    $ renpy.notify(_("Profiles Updated (3): {}, {} & {}" ).format(Valeria.c.name, Mariana.c.name, Pedro.c.name))
                    scene x144mar39all with dissolve
                    n "[Valeria.c] inhales slowly, steadying her voice. Her eyes meet [Mariana.c]'s—soft, reassuring—before she turns back to the man."
                    $ voice("<volume 1.32>audio/voice/v024/val/v477.mp3")
                    Valeria.c "Fine. We'll do it."
                    $ voice("<volume 1.32>audio/voice/v024/val/v478.mp3")
                    Valeria.c "Both of us."
                    $ voice("<volume 1.32>audio/voice/v024/val/v479.mp3")
                    Valeria.c "But you pay double. And this is the last thing you're asking for today."

                    scene x144mar39all2 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    n "Pedro's grin stretches unnaturally wide, delighted in a way that makes both women's stomachs twist."
                    Pedro.c "Oh, I'll pay."
                    Pedro.c "Just make it quick."

                    scene x144mar40both1 with dissolve
                    Pedro.c "Chop, chop ladies. Time is money!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v480.mp3")
                    Valeria.c "Calm your horses."
                    $ voice("<volume 1.32>audio/voice/v024/val/v481.mp3")
                    Valeria.c "Give us a second."

                    scene x144mar40both2 with dissolve
                    play sound "audio/sfx/spitting5.ogg"
                    n "The restaurant falls silent, an uncomfortable, heavy stillness."
                    n "[Valeria.c] breathes through her nose, gathering saliva with a forced calmness that feels more like suppression."
                    n "She leans over the cup."
                    play sound "audio/sfx/spitting4.ogg"
                    Valeria.c "{i}Tch...{/i}"

                    scene x144mar40both3 with dissolve
                    n "She wipes her mouth, then nods to [Mariana.c]."
                    $ voice("<volume 1.32>audio/voice/v024/val/v482.mp3")
                    Valeria.c "Your turn, sweetheart. Slow and steady."
                    n "[Mariana.c] leans forward. A long, shaky string of spit slips past her lip and falls into the cup."
                    play sound "audio/sfx/spitting4.ogg"
                    Mariana.c "{i}P... tch...{/i}"
                    Pedro.c "Good. Good... that'll do."

                    scene x144mar40mar4 with dissolve
                    Pedro.c "Now then..."
                    Pedro.c "Let's see if it was worth the money."

                    scene x144mar40val6 with dissolve
                    play sound "audio/sfx/slurp4.ogg"
                    Pedro.c "SSLLUURRRPPPP..."
                    Pedro.c "Mmmmmmmmmm..."

                    scene x144mar40val7 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v483.mp3")
                    Valeria.c "Satisfied?"
                    Pedro.c "More than satisfied!"
                    Pedro.c "This was... simply exquisite!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v484.mp3")
                    Valeria.c "Great... now I believe you owe us something?"
                    scene x84 with dissolve
                    Pedro.c "Of course! Of course!"
                    Pedro.c "I'm a man of my word, and you ladies have FAR exceeded my expectations."

                    scene x144mar40val8 with dissolve
                    Pedro.c "Honestly, I don't think anyone's ever treated me this well."

                    scene x144mar41 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    Pedro.c "Perhaps I was... a bit too harsh earlier."
                    Pedro.c "Let me make it up to you. Properly."

                    scene x144mar42 with dissolve
                    play sound "audio/sfx/vjuh2.ogg"
                    n "Reaching into his jacket, he produces a business card and offers it to [Valeria.short_name], who accepts with a cautious frown."
                    Pedro.c "Here. My direct line."
                    Pedro.c "If you ever need anything, and I mean ANYTHING, call me. No questions asked."

                    if not _in_replay:
                        $ Valeria.add_item("valbusinesscard")
                    scene x144mar43 with dissolve
                    n "[Pedro.c]'s PP Pumper."
                    Pedro.c "My door is always open for a woman of your..."
                    Pedro.c "Talents."
                    Pedro.c "Think about it... you and your new hire."
                    Pedro.c "There's always room for new faces at [Pedro.c]'s."
                    n "With that [Pedro.c] walks out of the restaurant. A scar like grin forms across his face."
                    stop music fadeout 2.0
                    scene x144mar44 with dissolve
                    play music "audio/music/conversation6.ogg" fadein 2.0
                    Mariana.c "Miss [Valeria.short_name]? Are you okay?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v485.mp3")
                    Valeria.c "Hmm? Oh, yes, sugar... just fine."
                    Mariana.c "Ese gringo… he's bad news. Stay far away from el diablo."
                    Mariana.c "Can I... ask you something?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v486.mp3")
                    Valeria.c "Sure, sweetie. What is it?"
                    Mariana.c "I... have nowhere to stay... Is there maybe somewhere here I might sleep for the night?"
                    
                    scene x144mar45 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v420.mp3")
                    Valeria.c "Oh, honey. Oh my goodness, pumpkin."
                    $ voice("<volume 1.32>audio/voice/v024/val/v421.mp3")
                    Valeria.c "You don't even have to ask."
                    $ voice("<volume 1.32>audio/voice/v024/val/v423.mp3")
                    Valeria.c "You're staying here, and that's final."
                    $ voice("<volume 1.32>audio/voice/v024/val/v424.mp3")
                    Valeria.c "You are not spending a single night out on the street, not while I'm breathing."
                    $ voice("<volume 1.32>audio/voice/v024/val/v425.mp3")
                    Valeria.c "Let me grab some blankets and fix up the storage room."
                    $ voice("<volume 1.32>audio/voice/v024/val/v426.mp3")
                    Valeria.c "We'll get you warm, fed, and cozy as a bug in a rug, alright?"
                "[Mariana.c] spit ({color=e809ce}{i}+1 [Pedro.c]{/color}{/i}, {color=e60712}{i}-1 [Mariana.c]{/color}{/i}, {color=8006d6}{i}+1 COR{/color}{/i}, {color=009E39}{i}+$125{/i}{/color})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, 1)], rom=[(Pedro, CharacterType.VALERIA, 1), (Mariana, CharacterType.VALERIA, -1)], money=[(Valeria, 125)])
                        $ Mariana.unlock_kink(_("SPIT PLAY"), notify=False)
                        $ Pedro.unlock_kink(_("SPIT PLAY"), notify=False)
                        $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Mariana.c.name, Pedro.c.name))
                    scene x144mar39all with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v490.mp3")
                    Valeria.c "Alright... if it's just you this time, [Mariana.c]..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v491.mp3")
                    Valeria.c "Are you absolutely sure, baby? I don't want you doing anything that makes you uncomfortable."
                    Mariana.c "No hay problema… it's no problem, Miss [Valeria.short_name]."
                    $ voice("<volume 1.32>audio/voice/v024/val/v492.mp3")
                    Valeria.c "Okay, sweetie. Just take your time, alright?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v493.mp3")
                    Valeria.c "And Mr. [Pedro.last_name], this is the last request. No more."

                    scene x144mar39all2 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    Pedro.c "You've got yourself a deal!"
                    Pedro.c "Go on then, get those juices flowing, Mommy Milkers! Hahaha!"
                    Pedro.c "The more spit, the better!"

                    scene x144mar40mar1 with dissolve
                    n "With [Valeria.c] watching her like a protective hawk, [Mariana.c] leans forward over the table, her eyes still burning holes through [Pedro.c]."

                    scene x144mar40mar2 with dissolve
                    play sound "audio/sfx/spitting5.ogg"
                    n "She lowers her head over the cup without hesitation."
                    n "A long, glossy ribbon of saliva slips from her bottom lip, dripping over the steaming latte."
                    Pedro.c "Just beautiful. Beautiful."

                    scene x144mar40mar3 with dissolve
                    n "The slow, steady trickle continues, until she finally forces out one last push."
                    play sound "audio/sfx/spitting4.ogg"
                    Mariana.c "Ahhhh… {i}Tch...{/i}"
                    Mariana.c "Eso es todo… that's it."

                    scene x144mar40mar4 with dissolve
                    Pedro.c "And now... the taste test."

                    scene x144mar40val6 with dissolve
                    play sound "audio/sfx/slurp4.ogg"
                    Pedro.c "SSLLUURRRPPPP..."
                    Pedro.c "Mmmmmmmmmm..."

                    scene x144mar40val7 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v483.mp3")
                    Valeria.c "Satisfied?"
                    Pedro.c "More than satisfied!"
                    Pedro.c "Simply exquisite!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v495.mp3")
                    Valeria.c "Wonderful. Now... I believe you owe her something?"
                    scene x84 with dissolve
                    Pedro.c "Of course, of course!"
                    Pedro.c "I'm a man of my word. And she has far exceeded my expectations."
                    Pedro.c "I'm happy to pay. Very happy."

                    scene x144mar40val8 with dissolve
                    Pedro.c "And perhaps... I was a bit too harsh earlier."

                    scene x144mar41 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    Pedro.c "Let me make it up to you, Miss [Valeria.last_name]."

                    scene x144mar42 with dissolve
                    play sound "audio/sfx/vjuh2.ogg"
                    n "He reaches into his jacket with deliberate slowness, producing a glossy business card."
                    n "With clear reluctance, [Valeria.c] accepts it between two fingers-like handling something dirty."

                    if not _in_replay:
                        $ Valeria.add_item("valbusinesscard")

                    scene x144mar43 with dissolve
                    n "'[Pedro.c]'s PP Pumper.'"
                    Pedro.c "My door is always open to a woman of your…"
                    Pedro.c "Talents."
                    Pedro.c "Think about it."
                    Pedro.c "you and your new hire."
                    Pedro.c "There's always room for fresh faces at my place."
                    n "His grin slices across his face as he turns and strolls out of the restaurant."
                    stop music fadeout 2.0
                    scene x144mar44 with dissolve
                    play music "audio/music/conversation6.ogg" fadein 2.0
                    Mariana.c "Miss [Valeria.last_name]? Are you alright?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v485.mp3")
                    Valeria.c "Hmm? Oh, yes, sugar... just fine."
                    Mariana.c "Ese gringo… he's bad news. Stay far away from el diablo."
                    Mariana.c "Can I... ask you something?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v497.mp3")
                    Valeria.c "Of course, sweetie. Tell me."
                    Mariana.c "I… I have nowhere to stay tonight."
                    Mariana.c "Is there maybe somewhere here I could sleep?"

                    scene x144mar45 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v420.mp3")
                    Valeria.c "Oh, honey. Oh my goodness, pumpkin."
                    $ voice("<volume 1.32>audio/voice/v024/val/v421.mp3")
                    Valeria.c "You don't even have to ask."
                    $ voice("<volume 1.32>audio/voice/v024/val/v423.mp3")
                    Valeria.c "You're staying here, and that's final."
                    $ voice("<volume 1.32>audio/voice/v024/val/v424.mp3")
                    Valeria.c "You are not spending a single night out on the street, not while I'm breathing."
                    $ voice("<volume 1.32>audio/voice/v024/val/v425.mp3")
                    Valeria.c "Let me grab some blankets and fix up the storage room."
                    $ voice("<volume 1.32>audio/voice/v024/val/v426.mp3")
                    Valeria.c "We'll get you warm, fed, and cozy as a bug in a rug, alright?"

                "[Valeria.c] spit ({color=e809ce}{i}+1 [Pedro.c]{/color}{/i}, {color=e809ce}{i}+1 [Mariana.c]{/color}{/i}, {color=8006d6}{i}+1 COR{/color}{/i}, {color=009E39}{i}+$125{/i}{/color})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, 1)], rom=[(Pedro, CharacterType.VALERIA, 1), (Mariana, CharacterType.VALERIA, 1)], money=[(Valeria, 125)])
                        $ Valeria.unlock_kink(_("SPIT PLAY"), notify=False)
                        $ Pedro.unlock_kink(_("SPIT PLAY"), notify=False)
                    $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Valeria.c.name, Pedro.c.name))
                    scene x144mar39all with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v503.mp3")
                    Valeria.c "Fine. I'll do it."
                    Mariana.c "Miss [Valeria.short_name]... are you sure?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v504.mp3")
                    Valeria.c "It's okay, sweetie. Really. It'll only take a second."
                    $ voice("<volume 1.32>audio/voice/v024/val/v493.mp3")
                    Valeria.c "And Mr. [Pedro.last_name], this is the last request. No more."

                    scene x144mar39all2 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    Pedro.c "Perfect!"
                    Pedro.c "You have yourself a deal!"
                    Pedro.c "Now get those juices flowing!"
                    Pedro.c "The more spit, the better!"

                    scene x144mar40val1 with dissolve
                    n "[Valeria.c] takes a steady breath, holding his cup with visible reluctance."
                    n "A long, strained silence follows as she works up the saliva to satisfy her customer's... unique taste." 

                    scene x144mar40val2 with dissolve
                    play sound "audio/sfx/spitting5.ogg"
                    n "Lowering her chin over the cup, she gathers the spit behind her lips."
                    n "A thin, clear trickle escapes, sliding down into the warm latte."
                    
                    scene x144mar40val3 with dissolve
                    n "The clear saliva thickens, turning cloudy—a faint reminder of [Mariana.c]'s milk from earlier."
                    play sound "audio/sfx/spitting4.ogg"
                    Valeria.c "{i}Tch...{/i}"

                    scene x144mar40val4 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v506.mp3")
                    Valeria.c "There."
                    $ voice("<volume 1.32>audio/voice/v024/val/v507.mp3")
                    Valeria.c "Will that be enough?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v508.mp3")
                    Valeria.c "Sir?"

                    scene x144mar40val5 with dissolve
                    Pedro.c "We'll see in a moment, won't we?"
                    Pedro.c "And now... the taste test."

                    scene x144mar40val6 with dissolve
                    play sound "audio/sfx/slurp4.ogg"
                    Pedro.c "SSLLUURRPPPP—"
                    Pedro.c "Mmmmmmmmm..."

                    scene x144mar40val7 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v483.mp3")
                    Valeria.c "Satisfied?"
                    Pedro.c "More than satisfied!"
                    Pedro.c "Simply exquisite!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v510.mp3")
                    Valeria.c "Wonderful. Now I believe you owe me something?"

                    scene x84 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    Pedro.c "Of course! Of course!"
                    Pedro.c "I'm a man of my word. And you've far exceeded my expectations."
                    Pedro.c "I'm more than happy to pay."

                    scene x144mar40val8 with dissolve
                    Pedro.c "Perhaps I was too harsh earlier."

                    scene x144mar41 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    Pedro.c "Let me make it up to you."

                    scene x144mar42 with dissolve
                    play sound "audio/sfx/vjuh2.ogg"
                    n "He slowly reaches inside his jacket, pulling out a business card."
                    n "[Valeria.c] accepts it reluctantly, holding it as if it might stain her fingers."

                    $ Valeria.add_item("valbusinesscard")

                    scene x144mar43 with dissolve
                    n "'[Pedro.c]'s PP Pumper.' The logo is cheap, tacky… and unmistakably sleazy."
                    Pedro.c "My door is always open for a woman of your…"
                    Pedro.c "Talents."
                    Pedro.c "Think about it—"
                    Pedro.c "You and your new hire."
                    Pedro.c "There's always room for fresh faces at my place."
                    n "With that, he strolls out of the restaurant, a knife-like grin carved across his face."
                    stop music fadeout 2.0
                    scene x144mar44 with dissolve
                    play music "audio/music/conversation6.ogg" fadein 2.0
                    Mariana.c "Miss [Valeria.short_name]? Are you okay?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v485.mp3")
                    Valeria.c "Hmm? Oh, yes, sugar... just fine."
                    Mariana.c "Ese gringo… he's bad news. Stay far away from el diablo."
                    Mariana.c "Can I... ask you something?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v497.mp3")
                    Valeria.c "Of course, sweetie. Tell me."
                    Mariana.c "I—I have nowhere to stay tonight."
                    Mariana.c "Do you maybe... have a place I could sleep?"
                    
                    scene x144mar45 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v420.mp3")
                    Valeria.c "Oh, honey. Oh my goodness, pumpkin."
                    $ voice("<volume 1.32>audio/voice/v024/val/v421.mp3")
                    Valeria.c "You don't even have to ask."
                    $ voice("<volume 1.32>audio/voice/v024/val/v423.mp3")
                    Valeria.c "You're staying here, and that's final."
                    $ voice("<volume 1.32>audio/voice/v024/val/v424.mp3")
                    Valeria.c "You are not spending a single night out on the street, not while I'm breathing."
                    $ voice("<volume 1.32>audio/voice/v024/val/v425.mp3")
                    Valeria.c "Let me grab some blankets and fix up the storage room."
                    $ voice("<volume 1.32>audio/voice/v024/val/v426.mp3")
                    Valeria.c "We'll get you warm, fed, and cozy as a bug in a rug, alright?"
    
                "Kick him out ({color=e60712}{i}-2 COR{/i}{/color}, {color=e809ce}{i}+2 [Mariana.c]{/color}{/i}, {color=e60712}{i}-2 [Pedro.c]{/color}{/i})":
                    if not _in_replay:
                        $ intro_apply_stats(cor=[(Valeria, -2)], rom=[(Pedro, CharacterType.VALERIA, -2), (Mariana, CharacterType.VALERIA, 2)])
                    scene x144mar39all with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v518.mp3")
                    Valeria.c "Absolutely not!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v519.mp3")
                    Valeria.c "Neither of us will be degrading ourselves for your cheap thrills today."
                    $ voice("<volume 1.32>audio/voice/v024/val/v520.mp3")
                    Valeria.c "Now if you don't mind, I'd like you to leave at once before I call the police."

                    scene x144mar41 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    Pedro.c "Perhaps I was a bit too harsh earlier."
                    Pedro.c "Let me make it up to you."

                    scene x144mar42 with dissolve
                    play sound "audio/sfx/vjuh2.ogg"
                    n "Reaching into his jacket, he produces a business card and hands it to [Valeria.c], who reluctantly accepts."

                    $ Valeria.add_item("valbusinesscard")

                    scene x144mar43 with dissolve
                    n "[Pedro.c]'s PP Pumper."
                    Pedro.c "My door is always open for a woman of your..."
                    Pedro.c "Talents."
                    Pedro.c "Think about it... you and your new hire."
                    Pedro.c "There's always room for new faces at [Pedro.c]'s."
                    n "With that [Pedro.c] walks out of the restaurant. A scar-like grin forms across his face."
                    stop music fadeout 2.0
                    scene x144mar44 with dissolve
                    play music "audio/music/conversation6.ogg" fadein 2.0
                    Mariana.c "Miss [Valeria.short_name]? Are you okay?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v485.mp3")
                    Valeria.c "Hmm? Oh, yes, sugar... just fine."
                    Mariana.c "Ese gringo… he's bad news. Stay far away from el diablo."
                    Mariana.c "Can I ask you a question?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v497.mp3")
                    Valeria.c "Of course, sweetie. Tell me."
                    Mariana.c "I... have nowhere to stay... Is there maybe somewhere here I could sleep tonight?"
                    
                    scene x144mar45 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v420.mp3")
                    Valeria.c "Oh, honey. Oh my goodness, pumpkin."
                    $ voice("<volume 1.32>audio/voice/v024/val/v421.mp3")
                    Valeria.c "You don't even have to ask."
                    $ voice("<volume 1.32>audio/voice/v024/val/v423.mp3")
                    Valeria.c "You're staying here, and that's final."
                    $ voice("<volume 1.32>audio/voice/v024/val/v424.mp3")
                    Valeria.c "You are not spending a single night out on the street, not while I'm breathing."
                    $ voice("<volume 1.32>audio/voice/v024/val/v425.mp3")
                    Valeria.c "Let me grab some blankets and fix up the storage room."
                    $ voice("<volume 1.32>audio/voice/v024/val/v426.mp3")
                    Valeria.c "We'll get you warm, fed, and cozy as a bug in a rug, alright?"
    return

label v04_3:
    if _in_replay:
        menu:
            "🎵 Living Like It's the 80s":
                play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            "🎵 You're a Wildfire":
                play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            "🎵 Still Alive":
                play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            "🎵 Right Here, Right Now":
                play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            "🎵 Through the Fire":
                play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            "🎵 Velvet Static":
                play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            "🎵 Nightdrive":
                play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
    else:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "Hide ({color=e60712}{i}-1 COR{/i}{/color})":
            if not _in_replay:
                $ intro_apply_stats(cor=[(Valeria80s, -1)])
            scene vf75hide1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v739.mp3")
            Valeria80s.tc "Okay, [Valeria80s.short_name]. Stay quiet. No one knows you're here."
            $ voice("<volume 1.32>audio/voice/v024/val/v740.mp3")
            Valeria80s.tc "Let's see what kind of weirdo just walked in."
            scene vf119 with dissolve
            play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
            play sound "audio/sfx/brake2.ogg"
            n "A car roars up from outside. She recognizes that engine sound."
            $ voice("<volume 1.32>audio/voice/v024/val/v741.mp3")
            Valeria80s.tc "Wait... is that the same car that—"
            $ voice("<volume 1.32>audio/voice/v024/val/v742.mp3")
            Valeria80s.tc "Oh, you've GOT to be kidding me."
            n "Tires screech to a halt with a loud, obnoxious skid."

            scene vf120 with dissolve
            n "A car door slams. Heavy boots stomp toward the front door."
            $ voice("<volume 1.32>audio/voice/v024/val/v743.mp3")
            Valeria80s.tc "Please don't be who I think it is. Please don't be who I think it is."

            stop sound channel "background" fadeout 2.0
            scene vf124 with dissolve
            $ Buck.unlock_profile()
            $ Evan80s.unlock_profile()
            Buck.c "Well, butter my biscuit and slap my grandma!"
            Buck.c "[Evan.c], you crazy son of a gun! What brings ya out to my humble establishment?"
            $ voice("<volume 1.32>audio/voice/v024/val/v744.mp3")
            Valeria80s.tc "Great. The puddle asshole has friends. Of course he does."
            $ voice("<volume 1.32>audio/voice/v024/val/v745.mp3")
            Valeria80s.tc "And they're EXACTLY the type of people I expected."

            scene vf75hide2 with dissolve
            n "She turns off the music and holds her breath, crawling slowly down the aisle."
            n "Every muscle tense, every movement calculated."
            $ voice("<volume 1.32>audio/voice/v024/val/v746.mp3")
            Valeria80s.tc "Quiet... quiet... don't even breathe too loud."
            $ voice("<volume 1.32>audio/voice/v024/val/v747.mp3")
            Valeria80s.tc "Just get what you need and get out."

            scene vf75hide3 with dissolve
            play sound "audio/sfx/grab3.ogg"
            n "She starts grabbing snacks off the shelves: chips, peanuts, anything that looks edible."
            $ voice("<volume 1.32>audio/voice/v024/val/v748.mp3")
            Valeria80s.tc "Chips... peanuts... whatever. Survival mode activated."
            $ voice("<volume 1.32>audio/voice/v024/val/v749.mp3")
            Valeria80s.tc "If I make it out of here, I'm eating like a queen tonight."

            scene vf150 with dissolve
            play sound "audio/sfx/drop5.ogg"
            n "[Evan.c] drops a pile of stuff on the counter: beers, a porn magazine, moisturizer, cigarettes, and a lighter."
            Evan.c "[Buck.c], my man! You know why I'm here!"
            Evan.c "New issue dropped today! Wouldn't miss it for the world, dude!"
            $ voice("<volume 1.32>audio/voice/v024/val/v750.mp3")
            Valeria80s.tc "Porn magazines. Of course. Why am I not surprised."

            scene vf151 with dissolve
            play sound "audio/sfx/money1.ogg"
            n "[Evan.c] waves some cash around like he's hot shit."
            Evan.c "Gotta keep the supplies topped up, ya know? Road beers, smokes... the essentials!"
            Buck.c "That there moisturizer another one of yer essentials? Shoot, that's the second bottle this week, ain't it?"
            Evan.c "Ring it up, [Buck.c]. Can't let this handsome face dry out... I'd end up looking like you! All crusty and shriveled! Haha!"
            $ voice("<volume 1.32>audio/voice/v024/val/v751.mp3")
            Valeria80s.tc "'Handsome face'? Really?"
            
            scene vf75hide4 with dissolve 
            n "The two weirdos keep talking, lost in their own bizarre conversation."
            Buck.c "Man, I swear, women these days? You try givin' 'em a compliment an' and she looks at ya like you kicked her damn dog."
            Evan.c "Dude, for real! I told this girl she had 'perfect breeding hips' cause, like... evolution, right? And she freaked out! Women hate science, dude."
            Buck.c "Hell, son, that ain't even offensive. Where I come from, that's weddin' talk right there."
            Evan.c "Exactly! Modern girls don't get it. They want a dude who, like... journals or whatever. And believes in crystals."
            Buck.c "Yeah, they want some soft lil' fella cryin' about the moon phases, smellin' like coconut lotion."
            Evan.c "Not me, bro. If she can't handle a king, she ain't queen material."
            Buck.c "Damn right. I need me a woman who knows her place—"
            Evan.c "Uh, uhh, in the kitchen?"
            Buck.c "Hell yeah, brother. World's simple if folks stop pretendin' it ain't."
            $ voice("<volume 1.32>audio/voice/v024/val/v752.mp3")
            Valeria80s.tc "Jesus Christ... It's like listening to two microwaves argue."
            $ voice("<volume 1.32>audio/voice/v024/val/v753.mp3")
            Valeria80s.tc "Two total strangers trauma-bonding over being aggressively undateable."
            $ voice("<volume 1.32>audio/voice/v024/val/v754.mp3")
            Valeria80s.tc "If I ever end up marrying a guy like that, put me down humanely."
            $ voice("<volume 1.32>audio/voice/v024/val/v755.mp3")
            Valeria80s.tc "Alright, keep barking, you clowns. The louder you get, the easier this gets."

            scene vf75hide5 with dissolve 
            n "She crouches lower, inching toward the counter like she's in a spy movie."
            $ voice("<volume 1.32>audio/voice/v024/val/v756.mp3")
            Valeria80s.tc "Okay... almost there. Don't look this way."
            n "Her eyes land on the counter. Car keys. Bracelets. Sunglasses. Jackpot."
            $ voice("<volume 1.32>audio/voice/v024/val/v757.mp3")
            Valeria80s.tc "Hello, beautiful. Come to mama."

            scene vf75hide6 with dissolve
            play audio "audio/sfx/grab3.ogg"
            play sound "audio/sfx/keys1.ogg"
            if not _in_replay:
                $ intro_add_items_summary(Valeria80s, ["valbracelets", "valglasses", "valcarkey"])
            n "With one smooth motion, she sweeps everything into her bag."
            $ voice("<volume 1.32>audio/voice/v024/val/v758.mp3")
            Valeria80s.tc "Bracelets? Mine. Sunglasses? Mine. Car key? DEFINITELY mine."
            $ voice("<volume 1.32>audio/voice/v024/val/v759.mp3")
            Valeria80s.tc "This is my villain origin arc and I am THRIVING."
            $ voice("<volume 1.32>audio/voice/v024/val/v760.mp3")
            Valeria80s.tc "If that rusty Beetle actually starts, I'm naming it after Dad."

            scene vf162a with dissolve
            play sound "audio/sfx/money3.ogg"
            if not _in_replay:
                $ intro_apply_stats(money=[(Valeria80s, -65)])
            n "She pauses near the counter and sets down a folded stack of bills."
            $ voice("<volume 1.32>audio/voice/v024/val/v761.mp3")
            Valeria80s.tc "Steal the car, pay for the snacks... balance in the universe, I guess."
            $ voice("<volume 1.32>audio/voice/v024/val/v762.mp3")
            Valeria80s.tc "Good deed of the day. Now I'm gone."

            scene vf75hide7 with dissolve
            play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
            play sound "audio/sfx/footsteps5.ogg"
            n "She slips outside, walking fast toward her new ride."
            $ voice("<volume 1.32>audio/voice/v024/val/v763.mp3")
            Valeria80s.tc "Mission accomplished, [Valeria80s.short_name]!"
            $ voice("<volume 1.32>audio/voice/v024/val/v764.mp3")
            Valeria80s.tc "Peak survival skills. Absolutely peak. Dad would be proud."
            $ voice("<volume 1.32>audio/voice/v024/val/v765.mp3")
            Valeria80s.tc "...Okay, maybe not proud. But definitely impressed."
            n "Behind her, she hears Buck's confused voice: 'Now where in tarnation did Petunia's keys run off to?'"
            stop sound fadeout 2.0

        "Wait here ({color=8006d6}{i}+1 COR{/color}{/i})":
            if not _in_replay:
                $ intro_apply_stats(cor=[(Valeria80s, 1)])
            scene vf76 with vpunch
            play sound "audio/sfx/guncock2.ogg"
            $ Buck.unlock_profile()
            Buck.c "Y'all hold it right there, missy!"
            Buck.c "Just what in tarnation are y'all doin' tucked away back there?"
            $ voice("<volume 1.32>audio/voice/v024/val/v766.mp3")
            Valeria80s.tc "Aaaand there's the gun. Because of course there's a gun."
            Buck.c "Drop those ill-gotten goods and get 'dem paws up where I can eyeball 'em!"
            
            scene vf77 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v767.mp3")
            Valeria80s.c "Oh my! No, no... I think there's been a misunderstanding."
            $ voice("<volume 1.32>audio/voice/v024/val/v768.mp3")
            Valeria80s.c "I've been traveling for days. I'm exhausted. My car broke down, and I just needed some supplies."
            $ voice("<volume 1.32>audio/voice/v024/val/v769.mp3")
            Valeria80s.c "Just passing through, that's all. Just a customer doing some shopping."
            Buck.c "Don't wanna hear it! You clamp that mouth shut!"
            Buck.c "This ain't my first time catchin' a greasy pig!"
            Buck.c "You're itchin' to steal from ol' [Buck.c], ain't ya?"
            $ voice("<volume 1.32>audio/voice/v024/val/v770.mp3")
            Valeria80s.tc "'Greasy pig'? THIS guy's calling ME greasy?"

            scene vf78 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v771.mp3")
            Valeria80s.c "Stealing? You've got to be fucking kidding me!"
            $ voice("<volume 1.32>audio/voice/v024/val/v772.mp3")
            Valeria80s.c "I walk in here looking like hell and you jump straight to that?"
            $ voice("<volume 1.32>audio/voice/v024/val/v773.mp3")
            Valeria80s.c "For the love of God... I'm a customer!"
            Buck.c "You shush that purty mouth of yours. Ain't seen no car outside."
            Buck.c "Strange for someone just passin' through as you say. Now quiet while ol' [Buck.c] thinks... don't you move even a hair."
            $ voice("<volume 1.32>audio/voice/v024/val/v774.mp3")
            Valeria80s.c "What are you going to do? Shoot me?"
            $ voice("<volume 1.32>audio/voice/v024/val/v775.mp3")
            Valeria80s.c "I already told you, I..."

            scene vf79 with dissolve
            play sound "audio/sfx/gunshot5.ogg"
            Buck.c "SHUSH! I SAID!"            
            Valeria80s.c "..."
            
            scene vf80 with dissolve
            n "Lowering his gun, [Buck.c] slowly makes his way toward [Valeria80s.c]."
            n "The smell of old, baked-on sweat immediately invades her nostrils."
            Buck.c "That's more like it."
            Buck.c "First things first. I'll be taking back ALL of my fine merchandise."
            Buck.c "Ya got a face on ya finer than frog's hair, but it ain't gettin' ya clear of this."
            Buck.c "This type of ornery behavior? Ya might as well be shoveling shit against the tide."
            scene vf81 with dissolve
            Buck.c "Then we're gonna have a l'il chat about what we do to thieves 'round here."

            Buck.c "Pretty face or not, I reckon the sheriff's gonna be real interested in hearin' about this."
            Buck.c "He's not one to fall for some floozy flutterin' her eyelashes like a butterfly in a hurricane."

            scene vf82 with vpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v776.mp3")
            Valeria80s.c "Are you DEAF?!"
            $ voice("<volume 1.32>audio/voice/v024/val/v777.mp3")
            Valeria80s.c "I literally just grabbed a few things and then you walked in."
            $ voice("<volume 1.32>audio/voice/v024/val/v778.mp3")
            Valeria80s.c "All of a sudden I'm a thief?"
            $ voice("<volume 1.32>audio/voice/v024/val/v779.mp3")
            Valeria80s.c "Have you lost your damn mind?!"

            scene vf83 with dissolve
            play sound "audio/sfx/phone2.ogg"
            Buck.c "Riiiight... that's what they all say."
            Buck.c "You rich city folk come on out here thinkin' everything you see is yours."
            Buck.c "Not on my watch. No sir. Not on mine."
            Buck.c "We'll just have to give the ol' sheriff a call and see what he thinks of this whole stink."

            scene vf84 with dissolve
            play sound "audio/sfx/phone1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v780.mp3")
            Valeria80s.tc "Fuck, I've gotta do something or I'm gonna end up in jail 'cause of this crazy coot!"
            $ voice("<volume 1.32>audio/voice/v024/val/v781.mp3")
            Valeria80s.tc "Think, [Valeria80s.short_name]! Think!"

            scene vf85 with vpunch
            n "Her eyes snap open, staring a hole through [Buck.c]'s now startled face."
            n "Her rage now boiling over, she reaches out and grabs the closest thing to her, which unfortunately for him... was [Buck.c]."
            $ voice("<volume 1.32>audio/voice/v024/val/v782.mp3")
            Valeria80s.c "NOW SHUT THE FUCK UP AND LISTEN TO ME, OLD MAN!"
            $ voice("<volume 1.32>audio/voice/v024/val/v783.mp3")
            Valeria80s.c "I'M NOT A FUCKING THIEF AND DIDN'T FUCKING STEAL ANYTHING! YOU GOT IT!?"

            scene vf86 with dissolve
            play sound "audio/sfx/choking1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v784.mp3")
            Valeria80s.c "My FUCKING car decided to throw up and die on the side of the road..."
            $ voice("<volume 1.32>audio/voice/v024/val/v785.mp3")
            Valeria80s.c "I slept under a TREE last night... IN THE FUCKING DIRT!!"
            $ voice("<volume 1.32>audio/voice/v024/val/v786.mp3")
            Valeria80s.c "I've been walking for hours, my feet are killing me. I'm thirsty, hungry, tired..."
            $ voice("<volume 1.32>audio/voice/v024/val/v787.mp3")
            Valeria80s.c "And to top it all off... I've had this makeup caked to my face for way longer than it should be!!"
            $ voice("<volume 1.32>audio/voice/v024/val/v788.mp3")
            Valeria80s.c "Now, [Buck.c]... please..."

            scene vf87 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v789.mp3")
            Valeria80s.tc "Okay, maybe that was a bit too much."
            $ voice("<volume 1.32>audio/voice/v024/val/v790.mp3")
            Valeria80s.tc "Calm down [Valeria80s.short_name]. Focus."
            $ voice("<volume 1.32>audio/voice/v024/val/v791.mp3")
            Valeria80s.c "Look... [Buck.c], I'm sorry for snapping."
            $ voice("<volume 1.32>audio/voice/v024/val/v792.mp3")
            Valeria80s.c "I haven't had a decent bite to eat in a couple days."
            $ voice("<volume 1.32>audio/voice/v024/val/v793.mp3")
            Valeria80s.c "I just want to get some food and get out of here. No tricks. No bullshit."
            scene vf88 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v794.mp3")
            Valeria80s.c "Now. I DID notice that Beetle outside. Certainly doesn't look like it gets many miles anymore."
            $ voice("<volume 1.32>audio/voice/v024/val/v795.mp3")
            Valeria80s.c "Any chance you'd be interested in selling it?"
            $ voice("<volume 1.32>audio/voice/v024/val/v796.mp3")
            Valeria80s.c "I kinda need a ride now."

            scene vf89 with dissolve
            Buck.c "You must be talkin' about my sweet Petunia out there."
            Buck.c "I dunno, missy. Ol' [Buck.c]'s got a heap of memories in that ol' princess."
            Buck.c "Tell you what. I'll let you have her for, let's say... $5,000 bucks. How's that sound?"
            $ voice("<volume 1.32>audio/voice/v024/val/v797.mp3")
            Valeria80s.c "$5,000?! Are you out of your fuckin-"
            $ voice("<volume 1.32>audio/voice/v024/val/v798.mp3")
            Valeria80s.tc "No [Valeria80s.short_name]! Be smart about this!"

            scene vf90 with dissolve
            play sound "audio/sfx/vjuh3.ogg"
            n "Grabbing his hand, she stares deeply into his bloodshot eyes."
            $ voice("<volume 1.32>audio/voice/v024/val/v799.mp3")
            Valeria80s.c "Mr. [Buck.c], I'm a bit short on money right now, but I'm sure we can come up with some sort of deal."
            Buck.c "I'll have you know, I'm quite the negotiator."
            $ voice("<volume 1.32>audio/voice/v024/val/v800.mp3")
            Valeria80s.c "Is that so?"
            $ voice("<volume 1.32>audio/voice/v024/val/v801.mp3")
            Valeria80s.c "I could be wrong, but I don't think I've seen one other person walking around here since I arrived."

            scene vf91 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v802.mp3")
            Valeria80s.c "You must get lonely out here, [Buck.c]. Living all the way out here, just you and Petunia."

            scene vf92 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v803.mp3")
            Valeria80s.c "I'm sure there's something we can do to knock a couple zeros off that price."
    
            scene vf93 with dissolve
            Buck.c "Well... you ain't wrong on that."
            Buck.c "Now, the number of zeros all depends on you, sweet cheeks."

            scene vf94 with hpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v804.mp3")
            Valeria80s.c "I'll be honest with you, [Buck.c]. I am absolutely fed up with being out here."
            $ voice("<volume 1.32>audio/voice/v024/val/v805.mp3")
            Valeria80s.c "So you listen and listen up well, old man."
            $ voice("<volume 1.32>audio/voice/v024/val/v806.mp3")
            Valeria80s.c "I'm not some hooker. I'm not your plaything. You don't get to call the shots."
            $ voice("<volume 1.32>audio/voice/v024/val/v807.mp3")
            Valeria80s.c "I do what I want, how I want. You just stand there and be grateful."
            $ voice("<volume 1.32>audio/voice/v024/val/v808.mp3")
            Valeria80s.c "Is that clear?"
            Buck.c "Yep. Crystal clear."
            scene vf95 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v809.mp3")
            Valeria80s.c "Good. Now give me the keys and let's get this over with quickly. I have a long way to go."
            $ voice("<volume 1.32>audio/voice/v024/val/v810.mp3")
            Valeria80s.c "And I definitely can't stand the smell in here another second longer than I have to. You could cut it with a knife."

            scene vf96 with dissolve
            play sound "audio/sfx/keys1.ogg"
            $ Valeria80s.add_item("valcarkey")
            n "He hands over the keys with a gross, hopeful smile."
            Buck.c "Make sure you take care of ol' Petunia."
            Buck.c "She gets extra sensitive if you ride her too hard."
            $ voice("<volume 1.32>audio/voice/v024/val/v811.mp3")
            Valeria80s.tc "Is he... is he talking about the car or...?"
            $ voice("<volume 1.32>audio/voice/v024/val/v812.mp3")
            Valeria80s.tc "You know what, I don't want to know."

            scene vf97 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v813.mp3")
            Valeria80s.c "Yeah, I'll treat her real nice."
            $ voice("<volume 1.32>audio/voice/v024/val/v814.mp3")
            Valeria80s.c "Now. Pants. Down. Let's get this over with."
            $ voice("<volume 1.32>audio/voice/v024/val/v815.mp3")
            Valeria80s.c "And don't get any ideas. Hands stay where I can see them."

            scene vf98 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v816.mp3")
            Valeria80s.tc "Finally!"
            $ voice("<volume 1.32>audio/voice/v024/val/v817.mp3")
            Valeria80s.tc "Now... let's get this over with quickly so I can get the hell outta here with my new car."

            play sound "audio/sfx/clothdrop.ogg"
            scene vf99 with dissolve
            Buck.c "Well then? What y'all waiting for, honey-boo?"
            Buck.c "Ain't got all day, you know... got a business to run here."

            scene vf100 with dissolve
            n "Dropping to her knees, [Valeria80s.short_name] inspects his limp, shriveled manhood with disgust."
            
            scene vf101 with dissolve
            n "Tilting his head with just her index finger, her lips curl into a grimace as his thick, unwashed scent hits her face."
            $ voice("<volume 1.32>audio/voice/v024/val/v818.mp3")
            Valeria80s.tc "Holy SHIT. This smells like something crawled up there and died."
            $ voice("<volume 1.32>audio/voice/v024/val/v819.mp3")
            Valeria80s.tc "Twice. It died TWICE."
            scene vf102 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v820.mp3")
            Valeria80s.c "What the hell is THIS, [Buck.c]?"
            $ voice("<volume 1.32>audio/voice/v024/val/v821.mp3")
            Valeria80s.c "You can't live up to your end of the bargain? I'm taking the keys and leaving."
            $ voice("<volume 1.32>audio/voice/v024/val/v822.mp3")
            Valeria80s.c "Nice doing business with you..."

            scene vf103 with dissolve
            Buck.c "I'll live up to my end, don't you worry."
            Buck.c "We ain't agreed on nuthin' about who gets ol' big [Buck.c] here movin'."
            Buck.c "Way I see it... that's the BUYER'S responsibility."
            Buck.c "Unless you think we should bring the sheriff along for a discussion?"

            scene vf104 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v823.mp3")
            Valeria80s.c "You know what, [Buck.c]?"
            $ voice("<volume 1.32>audio/voice/v024/val/v824.mp3")
            Valeria80s.c "Fine."

            scene vf105 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v824a.mp3")
            Valeria80s.c "No need to bring along your sheriff friend."

            scene vf106 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v824b.mp3")
            Valeria80s.c "I've got just the solution to your LITTLE problem."


            scene vf107 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            n "With her clothes tossed into a pile, [Valeria80s.short_name] gently places her Walkman down."
            n "Gritting her teeth, she turns and faces [Buck.c] once again."

            scene vf109 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "Exposing her perfectly shaped, hefty chest, [Buck.c]'s once previously limp cock springs to life."
            n "Its erect length barely exposing his head above the edge of his hand."
            n "Its small size and odd color making the situation that much more repulsive to [Valeria80s.short_name]."
            stop sound fadeout 2.0
            scene vf110 with dissolve
            if not _in_replay:
                $ Valeria80s.unlock_kink(_("HANDJOB"), notify=False)
                $ Buck.unlock_kink(_("HANDJOB"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Valeria80s.c.name, Buck.c.name))
            n "Leaning forward, she breathes through her mouth to avoid gagging from the thick aroma pouring out of [Buck.c]."
            $ voice("<volume 1.32>audio/voice/v024/val/v825.mp3")
            Valeria80s.tc "Focus [Valeria80s.short_name]... get this done... the faster the better."

            scene vf111 with dissolve
            n "The oily texture of his small shaft coats her hands."
            n "A filthy combination of sweat and old cum."
            call vvid27 from _call_vvid27_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf112 with dissolve
            if not _in_replay:
                $ Valeria80s.unlock_kink(_("BLOWJOB"), notify=False)
                $ Buck.unlock_kink(_("BLOWJOB"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Valeria80s.c.name, Buck.c.name))
            play sound "audio/sfx/chpok3.ogg"
            n "Immediately, the tip of her tongue stings as she licks his tip."
            n "Waves of disgust and regret churn in her mind and stomach."

            call vvid25 from _call_vvid25_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf113 with hpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v826.mp3")
            Valeria80s.c "Have you EVER washed this... thing?"
            $ voice("<volume 1.32>audio/voice/v024/val/v827.mp3")
            Valeria80s.c "Even ONCE in your entire life?"
            scene vf114 with dissolve
            Buck.c "'Course I have! Just last week... or maybe the week before. Hard to say."
            Buck.c "Gotta save water out here in the desert, ya know?"
            Buck.c "'Sides, I know you lady folk like it a bit 'manly.'"
            Buck.c "Like that fancy cheese all y'all city folk eat... the more aged, the better!"
            $ voice("<volume 1.32>audio/voice/v024/val/v828.mp3")
            Valeria80s.tc "...Did he just compare his dick to CHEESE?"
            $ voice("<volume 1.32>audio/voice/v024/val/v829.mp3")
            Valeria80s.tc "I'm going to vomit. I'm actually going to vomit."

            scene vf115 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "Trying to force what she just heard out of her head, [Valeria80s.c]'s mouth begins to water."
            n "Not from lust, but rather a warning."
            n "If her stomach wasn't so empty, she was certain its contents would be all over the gas station floor by now."
            call vvid26 from _call_vvid26_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            stop sound fadeout 2.0
            scene vf116 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            n "Her throat fights as she forces the vile shaft further into her mouth."

            scene vf117 with dissolve
            play sound "audio/sfx/fingering.ogg" loop
            n "Pushing it further and further, its taste becoming more acidic and raw with each agonizing inch."
            n "Like a long-distance runner, her mind goes blank. Her sheer resolve to reach the finish line, the only thing keeping her on her knees."
            call vvid65 from _call_vvid65_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            stop sound fadeout 2.0
            scene vf118 with dissolve
            play sound "audio/sfx/man_moan2.ogg"
            n "Her eyes now watering and her head spinning, she feels the foul cock in her mouth enlarging."
            n "She knows that in another few seconds her torment will be over."

            scene vf119 with dissolve
            play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
            play sound "audio/sfx/brake2.ogg"
            n "The thunderous roar of a car engine abruptly breaks her concentration."
            n "The distinct smell of burning rubber soon pierces her nostrils."

            stop sound fadeout 2.0
            scene vf120 with dissolve
            n "Its powerful engine idles monotonously for a moment, then silence."
            n "A car door slams, followed by the sound of a pair of boots approaching the front door."
            stop sound channel "background" fadeout 2.0
            scene vf122 with hpunch
            play sound "audio/sfx/clothtouch.ogg"
            n "Quickly dislodging the disgusting slab of meat from her mouth, [Valeria80s.short_name] quickly gathers her clothes and scurries behind the counter."
            n "[Buck.c] meanwhile, tucks his cockhead into the waistband of his pants as he hurriedly adjusts himself for the rapidly approaching stranger."

            scene vf124 with dissolve
            if not _in_replay:
                $ Evan80s.unlock_profile()
            n "Just as [Valeria80s.c] thinks her luck can't get any worse, the door slams open and a voice booms through the dust."
            Buck.c "Well, butter my butt and call me a biscuit!"
            Buck.c "[Evan.c], you wild little tumbleweed! What brings you out here, lost or just lookin' for trouble?"
            $ voice("<volume 1.32>audio/voice/v024/val/v830.mp3")
            Valeria80s.tc "Oh, fantastic. The local wildlife can talk. And apparently, it knows my new least favorite person."
            $ voice("<volume 1.32>audio/voice/v024/val/v831.mp3")
            Valeria80s.tc "If these two start swapping spit or stories, I'm crawling out the window."

            scene vf125 with dissolve
            Evan.c "[Buck.c] you ol' shagger! Just the guy I need right about now."
            Evan.c "Something wrong with the ol' girl."
            Evan.c "Maybe pop out and have a look, if you got a second?"
            Buck.c "'Course ol' [Buck.c] will take a look-see."
            Buck.c "Love gettin' my hands dirty. The dirtier the better!"
            Evan.c "Ain't that the truth! There ain't nothing I like more than..."
            n "With that, both men walk outside. Their words cut off with an abrupt slam of the door."

            scene vf126 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v832.mp3")
            Valeria80s.tc "Unbelievable. So close to getting my ass out of here and the only person within a hundred miles decides to show up!"
            $ voice("<volume 1.32>audio/voice/v024/val/v833.mp3")
            Valeria80s.tc "If I didn't have bad luck, I'd have no luck at all."

            scene vf127 with dissolve
            play sound "audio/sfx/tape1.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v834.mp3")
            Valeria80s.tc "Well, since I'm stuck here for a bit, might as well make the best of it."
            n "With a quick tap of the play button, she's lost in the rhythm and vibes of her music."
            n "Closing her eyes, she lets the familiar beats carry her away from the dirty floor."

            scene vf128 with dissolve
            n "Unknown to [Valeria80s.short_name], both men re-enter the store."
            Evan.c "... you wouldn't believe the mess she made! Hahaha"
            Buck.c "That might just be the most rotten thing ol' [Buck.c] here's ever heard [Evan.c] m'boy."
            Evan.c "Rotten... but worth it! Hahahaha"

            scene vf129 with dissolve
            Buck.c "I still don't see how she managed to get it..."
            Buck.c "Actually, never mind that. What y'all got your eyes on today?"

            scene vf130 with dissolve
            Evan.c "Just topping up a few supplies."
            Evan.c "You know. Road beers and smokes..."
            Evan.c "... just the essentials."     

            scene vf131 with dissolve
            n "Lost in her music, [Valeria80s.short_name]'s mind drifts away to better times and happier days."

            scene vf132 with hpunch
            play sound "audio/sfx/clothdrop.ogg"
            n "The two men continue their conversation above her head."
            n "The minutes slowly drift by until [Buck.c]'s pants drop to his ankles."
            n "An unspoken reminder that he still expects her to fulfill her end of their bargain."
            n "His once-again flaccid cock smacks her forehead with a soft 'plop'."

            scene vf133 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v835.mp3")
            Valeria80s.tc "This son of a bitch. The nerve of him!"
            $ voice("<volume 1.32>audio/voice/v024/val/v836.mp3")
            Valeria80s.tc "Time to end this once and for all... and quickly."
            $ voice("<volume 1.32>audio/voice/v024/val/v837.mp3")
            Valeria80s.tc "Note to self: never accept a 'deal' from a man who calls his car Petunia."

            scene vf134 with dissolve
            n "Running her fingers along his member, still slick from her previous efforts, his manhood surprisingly springs to life almost instantly."

            call vvid41 from _call_vvid41_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf135 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            n "Now even more disgusted with the fleshy mass in front of her, she once again swallows down the rising disgust in her throat."
            n "Her only consolation is that once she closes their 'deal', she'll be on her way, never to see [Buck.c] and his shitty gas station again."

            call vvid28 from _call_vvid28_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf136 with dissolve
            play sound "audio/sfx/squish.ogg"
            n "Wordlessly, she slips the head of his cock into her mouth."
            n "Her eyes watering at the fetid stench still emanating from his crotch."
            n "The two men prattle on and on... nothing but background noise at this point..."

            scene vf137 with dissolve
            Evan.c "Know what... come to think of it dude."
            Evan.c "Any new reading material come in?"
            Evan.c "If you catch my drift?"

            scene vf138 with dissolve
            n "Placing his hands on either side of her head, [Buck.c] squares his hips in front of [Valeria80s.short_name]'s face."
            Buck.c "Hmmm... lemme think for a sec..."

            scene vf139 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            Buck.c "Seems I reckon there was a shipment come in..."
            Buck.c "Most likely be buried... DEEP!... in one of them there boxes down on the back shelf."

            call vvid29 from _call_vvid29_v04_3
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf140 with dissolve
            play audio "audio/sfx/man_moan2.ogg"
            play sound "audio/sfx/fingeringslow.ogg" loop
            Buck.c "Oooohhhh... YES! That's exactly the spot..."

            scene vf141 with dissolve
            Buck.c "...the spot just down back... the spot I put them..."
            Buck.c "Why don't y'all head over and have a quick look... I'll ring in the rest of this gear."

            stop sound fadeout 2.0
            scene vf142 with dissolve
            n "Her anger boiling over, she pulls his unit from her mouth and glares up at [Buck.c]."
            n "Ignoring the daggers shooting from her eyes, he pushes his hips forward."
            n "His intentions perfectly clear."

            scene vf143 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v838.mp3")
            Valeria80s.tc "You disgusting fucker..."

            scene vf144 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            
            n "Releasing his cock, she slowly moves her head forward... cautious to make sure the nasty piece of flesh doesn't slip too far down her throat."

            scene vf145 with dissolve
            play sound "audio/sfx/fingering.ogg" loop
            $ voice("<volume 1.32>audio/voice/v024/val/v839.mp3")
            Valeria80s.tc "Oh my god... I can't even..."
            $ voice("<volume 1.32>audio/voice/v024/val/v840.mp3")
            Valeria80s.tc "Just another minute."
            $ voice("<volume 1.32>audio/voice/v024/val/v841.mp3")
            Valeria80s.tc "Come on [Valeria80s.short_name]... don't give up."

            stop sound fadeout 2.0
            scene vf146 with dissolve
            play sound "audio/sfx/cum3.ogg"
            n "As if on cue, his balls begin to tighten. His cock once again engorges..."
            n "Seconds later, the first jet of thick cum explodes into her mouth."

            scene vf147 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "Jet after jet of rancid, thick cum flows into her mouth."
            n "Against all odds, she manages to keep the filthy load in her cheeks as his cock slowly stops twitching."

            scene vf148 with dissolve
            play sound "audio/sfx/spitting4.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v842.mp3")
            Valeria80s.c "PTOOO... (whispering) You filthy fucking bastard."

            scene vf149 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v843.mp3")
            Valeria80s.tc "Oh my God... When I get out of here, I'm going to burn these clothes."
            $ voice("<volume 1.32>audio/voice/v024/val/v844.mp3")
            Valeria80s.tc "... Scald myself in a burning hot shower, and drink a gallon of gas... anything's better than HIS taste."

            scene vf150 with dissolve
            play sound "audio/sfx/drop5.ogg"
            Evan.c "[Buck.c] you sly old dude!"
            Evan.c "You were right!"
            Evan.c "Brand new issue down back... just like you said man!"

            scene vf151 with dissolve
            play sound "audio/sfx/money1.ogg"
            Buck.c "That moisturizer counts as supplies too, I s'pose? Second bottle for you this week, I reckon."
            Evan.c "Just ring it up [Buck.c]. Can't have this handsome face drying out, dude... I'll end up looking like you. All shriveled and crusty! Hehe."                       

            scene vf152 with dissolve
            Evan.c "Hey, come check out my ride real quick. Think there's somethin' rattlin' under the hood."
            Buck.c "Alright, alright. Lemme take a look."
            n "Gathering her senses, she sits and waits against the counter as her retching stomach begins to calm down."
            $ voice("<volume 1.32>audio/voice/v024/val/v845.mp3")
            Valeria80s.tc "Don't puke, [Valeria80s.short_name]... not now."
            scene vf153 with dissolve
            n "The two weirdos keep talking, lost in their own bizarre conversation."
            $ voice("<volume 1.32>audio/voice/v024/val/v846.mp3")
            Valeria80s.tc "Okay... keep chatting, please. The longer you're distracted, the better for me."
            $ voice("<volume 1.32>audio/voice/v024/val/v847.mp3")
            Valeria80s.tc "I grab the food, grab the bag, grab the keys... and I'm out. Easy. Totally easy."

            scene vf154 with dissolve
            n "She moves slowly, each step light and controlled."
            $ voice("<volume 1.32>audio/voice/v024/val/v848.mp3")
            Valeria80s.tc "Quiet, quiet... don't even breathe too loud, [Valeria80s.c]."

            scene vf155 with dissolve
            play sound "audio/sfx/search1.ogg"
            n "She crouches beside her bag, glancing sideways, heart beating too fast."
            $ voice("<volume 1.32>audio/voice/v024/val/v849.mp3")
            Valeria80s.tc "Come on... look away... keep staring at whatever freak show you two are discussing."

            scene vf156 with dissolve 
            play sound "audio/sfx/chips.ogg"
            n "She starts grabbing snacks off the shelves with careful, fast fingers."
            n "She spots some chewing gum and snatches a few packs. A girl's gotta stay minty fresh, even in survival mode."
            $ voice("<volume 1.32>audio/voice/v024/val/v850.mp3")
            Valeria80s.tc "Chips... cookies... cereal... I don't care, everything's coming with me."
            $ voice("<volume 1.32>audio/voice/v024/val/v851.mp3")
            Valeria80s.tc "If I live through tonight, I'm eating like a queen."

            scene vf157 with dissolve
            play sound "audio/sfx/cereal.ogg"
            n "She continues stuffing her arms with anything remotely edible."
            $ voice("<volume 1.32>audio/voice/v024/val/v852.mp3")
            Valeria80s.tc "Yep. All of this. Mine now. Survival tax."

            scene vf158 with dissolve 
            n "The door creaks as Buck and Evan shuffle back inside, still muttering about the car."
            n "She freezes, eyes flicking toward the two men again."
            $ voice("<volume 1.32>audio/voice/v024/val/v853.mp3")
            Valeria80s.tc "Still talking... good. Don't turn around. Don't look at me. Just stay weird over there."

            scene vf159 with dissolve
            play sound "audio/sfx/search1.ogg"
            n "She quietly stuffs everything into her bag, pushing it down to make room."
            $ voice("<volume 1.32>audio/voice/v024/val/v854.mp3")
            Valeria80s.tc "Almost done... almost. Please don't let this bag rip right now."
            stop sound fadeout 2.0
            scene vf160 with dissolve
            n "Hidden behind a dusty shelf, [Valeria80s.c] listens as [Buck.c] and [Evan.c] try way too hard to impress each other."
            Buck.c "Man, I swear, women these days? You try givin' 'em a compliment an' and she looks at ya like you kicked her damn dog."
            Evan.c "Dude, for real! I told this girl she had 'perfect breeding hips' cause, like... evolution, right? And she freaked out! Women hate science, dude."
            Buck.c "Hell, son, that ain't even offensive. Where I come from, that's weddin' talk right there."
            Evan.c "Exactly! Modern girls don't get it. They want a dude who, like... journals or whatever. And believes in crystals."
            Buck.c "Yeah, they want some soft lil' fella cryin' about the moon phases, smellin' like coconut lotion."
            Evan.c "Not me, bro. If she can't handle a king, she ain't queen material."
            Buck.c "Damn right. I need me a woman who knows her place—"
            Evan.c "Uh—uhh, in the kitchen?"
            Buck.c "Hell yeah, brother. World's simple if folks stop pretendin' it ain't."
            $ voice("<volume 1.32>audio/voice/v024/val/v752.mp3")
            Valeria80s.tc "Jesus Christ... It's like listening to two microwaves argue."
            $ voice("<volume 1.32>audio/voice/v024/val/v753.mp3")
            Valeria80s.tc "Two total strangers trauma-bonding over being aggressively undateable."
            $ voice("<volume 1.32>audio/voice/v024/val/v754.mp3")
            Valeria80s.tc "If I ever end up marrying a guy like that, put me down humanely."
            $ voice("<volume 1.32>audio/voice/v024/val/v755.mp3")
            Valeria80s.tc "Alright, keep barking, you clowns. The louder you get, the easier this gets."

            scene vf161 with dissolve
            n "She crouches lower, inching toward the counter like she's on some stealth mission."
            $ voice("<volume 1.32>audio/voice/v024/val/v855.mp3")
            Valeria80s.tc "Okay... focus. Grab what you need, and disappear."
            $ voice("<volume 1.32>audio/voice/v024/val/v856.mp3")
            Valeria80s.tc "If they look this way, I'm screwed. If they don't... jackpot."

            scene vf162 with dissolve
            play sound "audio/sfx/grab3.ogg"
            if not _in_replay:
                $ intro_add_items_summary(Valeria80s, ["valbracelets", "valglasses"])
            $ voice("<volume 1.32>audio/voice/v024/val/v857.mp3")
            Valeria80s.tc "Hello, beautiful."
            n "With a quick, silent swipe, she slips the bracelets and sunglasses into her bag."
            $ voice("<volume 1.32>audio/voice/v024/val/v858.mp3")
            Valeria80s.tc "Bracelets? Mine. Sunglasses? Mine."
            $ voice("<volume 1.32>audio/voice/v024/val/v759.mp3")
            Valeria80s.tc "This is my villain origin arc and I am THRIVING."
            $ voice("<volume 1.32>audio/voice/v024/val/v860.mp3")
            Valeria80s.tc "Time to bounce. If that rusty heap actually starts, I'm naming it after Dad."

            scene vf162a with dissolve
            play sound "audio/sfx/money3.ogg"
            if not _in_replay:
                $ intro_apply_stats(money=[(Valeria80s, -65)])
            n "[Valeria80s.c] slows near the front counter."
            n "She sets down a small folded stack of bills, enough to cover everything stuffed into her bag."
            $ voice("<volume 1.32>audio/voice/v024/val/v861.mp3")
            Valeria80s.tc "Steal the car, pay for the snacks... balance in the universe, I guess."
            $ voice("<volume 1.32>audio/voice/v024/val/v762.mp3")
            Valeria80s.tc "Good deed of the day. Now I'm gone."

            scene vf163 with dissolve
            play sound "audio/sfx/desert.ogg" channel "background" loop fadein 2.0
            play sound "audio/sfx/footsteps5.ogg"
            n "She slips outside, shirt still missing, bag stuffed and bouncing against her hip."
            $ voice("<volume 1.32>audio/voice/v024/val/v863.mp3")
            Valeria80s.tc "Look at me. Shirtless, starving, and now the proud owner of... whatever that car is."
            $ voice("<volume 1.32>audio/voice/v024/val/v864.mp3")
            Valeria80s.tc "Honestly? I've had worse days."
            stop sound fadeout 2.0
            scene vf164 with dissolve
            play sound "audio/sfx/dressup.ogg"
            n "As she starts pulling her shirt back on..."
            Buck.c "HEY! Give me my damn key back!"
            Evan.c "Dude... did you actually give her your key?"
            Buck.c "Shut up! I knew she looked sneaky!"
            $ voice("<volume 1.32>audio/voice/v024/val/v865.mp3")
            Valeria80s.tc "Oh wow. Now I'm 'sneaky'. Add that to my résumé."
    return

label v04_4:
    if _in_replay:
        menu:
            "🎵 Living Like It's the 80s":
                play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            "🎵 You're a Wildfire":
                play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            "🎵 Still Alive":
                play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            "🎵 Right Here, Right Now":
                play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            "🎵 Through the Fire":
                play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            "🎵 Velvet Static":
                play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            "🎵 Nightdrive":
                play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
    else:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "Don't skip":
            scene vf197 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            n "To [Buck.c]'s shock, [Celeste80s.c]'s demeanor shifts. The murderous tension drains from her shoulders."

            Celeste80s.c "Well then. Now that the unpleasant business is done..."
            Celeste80s.c "I find myself in need of some... stress relief."
            Celeste80s.c "What do you say, old man? Still got some life in that wrinkled body?"

            scene vf198 with dissolve
            Buck.c "What in the sam-hill tarnation are you prattlin' about?!"
            Buck.c "You crazier than a two-headed rattlesnake!"
            Buck.c "First you damn near kill me, now you're—"
            Celeste80s.c "Shut up."

            scene vf199 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            Celeste80s.c "I don't need your commentary. I need you to perform."
            Celeste80s.c "Everyone has their own way to unwind. Mine happens to be... physical."
            Celeste80s.c "Think of it as a reward for your cooperation. Or a test."
            Celeste80s.c "Fail... and we go back to the other option."

            scene vf200 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            Celeste80s.c "Now tell me..."

            scene vf201 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            Celeste80s.c "You wanna FUCK... [Buck.c]?"

            scene vf202 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            n "Not waiting for his reply, she slides her panties down her hips."
            n "[Buck.c]'s hands grabbing and stroking the tattooed skin sprawling above him."
            Celeste80s.c "You're gonna stick that nasty cock of yours in my pussy and I'm going to squirt ALL of my frustration from the last few days all over your caked on filth."

            scene vf203 with dissolve
            Buck.c "Holy fuckin' fiery shit-balls!"
            Buck.c "Y'all sure you didn't shoot me? I done died and gone to heaven for certain!"

            scene vf204 with vpunch
            $ Celeste.unlock_kink(_("DOMINATION"), notify=False)
            $ Celeste.unlock_kink(_("COWGIRL"), notify=False)
            $ Buck.unlock_kink(_("COWGIRL"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Celeste80s.c.name, Buck.c.name))
            play sound "audio/sfx/damage4.ogg"
            Celeste80s.c "Take a good look [Buck.c]... keep it there."
            Celeste80s.c "I can't come with that wrinkled shoe of a face looking up at me."

            scene vf205 with dissolve
            Celeste80s.c "Keep your mouth shut as well..."
            Celeste80s.c "One more whiff of your ghastly breath and I'm gonna shoot you in the face."

            scene vf206 with dissolve
            play sound "audio/sfx/spitting4.ogg"
            Celeste80s.c "Let's slick that nasty cock up and go for a ride, old man... ready for me?"

            scene vf207 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            n "Slathering his now erect cock with a huge dollop of spit, she warms [Buck.c] up for the ride of his life."
            Celeste80s.c "So nice and hard already... fucking perv."
            call vvid30 from _call_vvid30
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf208 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            Celeste80s.c "Ahhh... that's it... slide it there."
            Celeste80s.c "No time to be shy... now's your chance... fuck me like a little whore!"

            scene vf209 with dissolve
            play sound "audio/sfx/breath.ogg"
            Celeste80s.c "Come on you fucking redneck!!"
            Celeste80s.c "FUCK MY GODDAMN PUSSY!!"

            scene vf210 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "Pumping his cock like a jackhammer, her sweet fluids coat his raging hard-on as she increases her pace."
            Celeste80s.c "Oh fuck YES! Just like that... let me pump that cock..."

            call vvid49 from _call_vvid49
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf211 with dissolve
            Celeste80s.c "Impressive old man!"
            Celeste80s.c "Almost... fucking... there!"

            scene vf212 with dissolve
            call vvid37 from _call_vvid37
            $ config.menu_include_disabled = False
            $ side_choice = False
            Celeste80s.c "YYYEEESSSS!!!!!"
            n "Her orgasm sends wave after wave of pleasure coursing through her body."
            n "Her soaking pussy contracting over and over."

            scene vf213 with dissolve
            play audio "audio/sfx/ahhh4.ogg" 
            Celeste80s.c "Fuck... YES!"
            Celeste80s.c "That's exactly what I needed."
            n "She catches her breath, a rare smile crossing her face."
            Celeste80s.tc "Not bad for a disgusting old man in the middle of nowhere."

            call vvid48 from _call_vvid48
            $ config.menu_include_disabled = False
            $ side_choice = False

            stop sound fadeout 2.0
            scene vf214 with dissolve
            play sound "audio/sfx/chmok.ogg" 
            n "As her orgasm subsides, she looks down at the pathetic creature beneath her."
            n "He stares up at her like she's a goddess descended from heaven."
            play sound "audio/sfx/lollipop2.ogg" loop
            n "Grabbing his head, she shoves his face into her massive chest."
            Celeste80s.c "Suck. Hard as you can."
            Celeste80s.c "You've earned it... for now."

            scene vf215 with dissolve
            Celeste80s.c "HARDER! Bite them!"
            Celeste80s.c "That's it... good boy."
            Celeste80s.c "Ready for your reward? Ready to cum inside me?"
            n "He nods frantically, mouth still attached to her tit like his life depends on it."
            n "Which, knowing [Celeste80s.c], it probably does."
            stop sound fadeout 2.0
            scene vf216 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            Buck.c "GODDAMN HELL RIGHT!"
            play sound "audio/sfx/fingering.ogg" loop
            n "She picks up the pace, riding him like she's trying to break something."
            Celeste80s.c "That's it... give me everything you've got, old man."
            Celeste80s.c "Don't you DARE hold back on me!"
            call vvid17 from _call_vvid17
            $ config.menu_include_disabled = False
            $ side_choice = False


            scene vf217 with dissolve
            n "Her hips slam down harder and harder. The old man can barely keep up."
            Celeste80s.c "Almost... fucking... THERE!"
            Celeste80s.c "Don't you cum before I tell you to!"
            call vvid52 from _call_vvid52
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf218 with dissolve
            play sound "audio/sfx/cum3.ogg"
            n "She slams down one final time, taking him as deep as possible."
            Celeste80s.c "NOW! Cum inside me, you filthy old bastard!"

            scene vf219 with dissolve
            play sound "audio/sfx/woman_moan15.ogg"
            n "[Celeste80s.c] throws her head back, her whole body shaking."
            Celeste80s.c "FUUUUCK! Yes! That's it!"
            stop sound fadeout 2.0
            scene vf220 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "[Buck.c] explodes inside her, his entire body convulsing."
            n "Rope after rope of cum fills her as she milks every last drop."
            Buck.c "Sweet baby Jesus in a hand-basket!"

            scene vf221 with dissolve
            n "[Buck.c] lies there, completely spent, a stupid grin plastered across his wrinkled face."
            n "He looks like a man who's seen God and gotten a lap dance from her."
            Celeste80s.c "Hmph. Not bad for an old-timer."
            Celeste80s.c "Don't let it go to your head."

        "Skip":
            scene vf221 with dissolve
            $ Celeste.unlock_kink(_("DOMINATION"), notify=False)
            $ Celeste.unlock_kink(_("COWGIRL"), notify=False)
            $ Buck.unlock_kink(_("COWGIRL"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Celeste80s.c.name, Buck.c.name))
            n "[Buck.c] lies there, completely spent, a stupid grin plastered across his wrinkled face."
            n "He looks like a man who's seen God and gotten a lap dance from her."
            Celeste80s.c "Hmph. Not bad for an old-timer."
            Celeste80s.c "Don't let it go to your head."
    return

label v04_5:
    if _in_replay:
        menu:
            "🎵 Living Like It's the 80s":
                play music "audio/music/Demon Sound - Living Like It's the 80s.ogg" fadein 2.0
            "🎵 You're a Wildfire":
                play music "audio/music/Demon Sound - You're a Wildfire.ogg" fadein 2.0
            "🎵 Still Alive":
                play music "audio/music/Demon Sound - Still Alive.ogg" fadein 2.0
            "🎵 Right Here, Right Now":
                play music "audio/music/Demon Sound - Right Here, Right Now (Neon Heat).ogg" fadein 2.0
            "🎵 Through the Fire":
                play music "audio/music/Demon Sound - Through the Fire.ogg" fadein 2.0
            "🎵 Velvet Static":
                play music "audio/music/Demon Sound - Velvet Static.ogg" fadein 2.0
            "🎵 Nightdrive":
                play music "audio/music/Demon Sound - Nightdrive.ogg" fadein 2.0
    else:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "[Melody80s.c] Wins ({color=e809ce}{i}+3 [Melody80s.c]{/color}{/i}, {color=e60712}{i}-1 COR{/i}{/color})":
            if not _in_replay:
                $ intro_apply_stats(cor=[(Valeria80s, -1)], rom=[(Melody80s, CharacterType.VALERIA80S, 3)])
            scene vf438mel1 with dissolve
            play sound "audio/sfx/airhockey4.ogg"
            play audio "audio/sfx/airhockey5.ogg"
            n "With a quick flick of her wrist, [Melody80s.short_name] sends the puck slicing in at an angle, careening off the boards."
            n "The extra spin catching [Valeria80s.c] off-guard as she misjudges its trajectory."
            n "[Melody80s.short_name]'s victory is sealed with a satisfying 'chunk'."

            scene vf438mel2 with dissolve
            Melody80s.c "Oh my god! Yes! YES!"
            Melody80s.c "Did you see that?! That was BEAUTIFUL!"
            Melody80s.c "Air hockey goddess right here!"

            scene vf438mel3 with dissolve
            Melody80s.c "Awesome try, babe! Really!"
            Melody80s.c "But I told you..."
            Melody80s.c "Best in the state!"

            scene vf438mel4 with hpunch
            play sound "audio/sfx/hug2.ogg"
            Melody80s.c "Ooohhhh... that was SO MUCH FUN!"
            Melody80s.c "You tried so hard... I could just squeeze you to pieces!"

            scene vf438mel5 with dissolve
            Melody80s.c "Shoulda listened when you had the chance!"
            Melody80s.c "If it's any consolation, you looked SO cute with your face all sweaty, grunting and groaning."

            scene vf438mel6 with dissolve
            Melody80s.c "So cute, in fact, I'm pretty sure you got lover boy's attention over there..."
            Melody80s.c "Just look at that prize... big bushy sideburns... big ass afro... clothes no one has any right to be wearing..."
            Melody80s.c "TOTAL. DREAM."
            Melody80s.c "Time to introduce yourself, babe."
            Melody80s.c "Good luck... hope his moustache doesn't tickle too much!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1063.mp3")
            Valeria80s.c "I hate you so much right now."
            Melody80s.c "Love you too!"

            scene vf438mel7 with dissolve
            play sound "audio/sfx/footsteps4.ogg" 
            $ voice("<volume 1.32>audio/voice/v024/val/v1064.mp3")
            Valeria80s.c "Oh my god... you're the absolute worst, you know that?"
            Melody80s.c "I am... I really am."
            $ voice("<volume 1.32>audio/voice/v024/val/v1065.mp3")
            Valeria80s.c "Ugh. Fine. Outta my way. Here goes nothing."
            stop sound fadeout 2.0
            scene vf438mel8 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1066.mp3")
            Valeria80s.c "Um... hey there... I'm [Valeria80s.c]."
            $ voice("<volume 1.32>audio/voice/v024/val/v1067.mp3")
            Valeria80s.c "Saw you over here by yourself and figured you might want some company?"

            scene vf438mel9 with hpunch
            $ Alexa.unlock_profile()
            Alexa.c "Bitch! You best get your skank ass outta my vision before you get slapped the fuck up!"
            Alexa.c "This hunk of man-meat right here is my client."
            Alexa.c "You just move along... the only ass getting fucked 'round here tonight is mine."
            Alexa.c "Think I saw a couple bums out back that might give you a run though!"

            scene vf438mel10 with hpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v1068.mp3")
            Valeria80s.c "SKANK ASS?!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1069.mp3")
            Valeria80s.c "What the hell is wrong with you? I'm not a whore, you psycho!"
            scene vf438valwin13 with dissolve
            n "Before [Valeria80s.c] can even process what's happening, [Alexa.c] pounces on [Evan80s.c] like a lioness claiming her kill."
            Alexa.c "Mmmmm, don't you worry baby. Mama's gonna take REAL good care of you tonight."
            n "She wraps herself around him like a boa constrictor with zero personal boundaries."

            scene vf438valwin14 with dissolve
            play sound "audio/sfx/clothslides.ogg" 
            n "With one swift motion, [Alexa.c] yanks her top down, her massive breasts spilling free like a sudden tide breaking loose."
            Alexa.c "You see these, baby? These are PREMIUM. Grade-A certified."
            Alexa.c "That skinny bitch ain't got NOTHING on mama!"
            n "[Evan80s.c] looks like a deer caught in very inappropriate headlights."

            scene vf438valwin15 with dissolve
            n "While shoving [Evan80s.c]'s face directly into her cleavage, [Alexa.c] shoots [Valeria80s.c] a death glare and raises her middle finger high."
            Alexa.c "BYE BYE, BITCH! This train is LEAVING the station!"
    
            scene vf438mel11 with dissolve
            play sound "audio/sfx/glass2.ogg" 
            n "[Melody80s.c] watches the spectacle unfold, barely containing her laughter."

            scene vf438mel12 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1070.mp3")
            Valeria80s.c "(silently mouthing the words) What. The. Fuck?"
            n "Both girls burst out laughing as [Valeria80s.c] speed-walks back to [Melody80s.short_name]."

            scene vf438mel13 with dissolve
            Melody80s.c "Wow, babe. Just... wow."
            Melody80s.c "I totally did NOT see that coming."
            Melody80s.c "Although I guess technically, that's the bet fulfilled? In the weirdest way possible?"
            Melody80s.c "Too bad our handsome prince already hit the road."
            Melody80s.c "Guess it's just the two of us now."

            scene vf438mel14 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1071.mp3")
            Valeria80s.c "Okaaaaaay... So what now? What's the backup plan?"
            Melody80s.c "Backup plan? Oh, I ALWAYS have a backup plan."

            scene vf438mel15 with dissolve
            play sound "audio/sfx/glass2.ogg"
            play audio "audio/sfx/vjuh2.ogg"
            Melody80s.c "Okay! Change of plans. New bet."
            Melody80s.c "Arcade games. You beat me, I'll let you take my car to Boner-City... free of charge."
            Melody80s.c "If I beat you, I want..."
            Melody80s.c "... a kiss. Deal?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1072.mp3")
            Valeria80s.c "A kiss? That's all you want?"
            Melody80s.c "For now."
            $ voice("<volume 1.32>audio/voice/v024/val/v1073.mp3")
            Valeria80s.c "...Deal."
            Melody80s.c "Lemme grab some tokens and then it's game time."

            scene vf438mel16 with dissolve
            Melody80s.c "'Scuse me... mind changing this up? 20 bucks in tokens, please."

            scene vf438mel17 with dissolve
            play sound "audio/sfx/money1.ogg"
            n "[Melody80s.c] fishes a crumpled bill from her bra and slides it across the counter with a grin."
            scene vf438mel18 with dissolve
            play sound "audio/sfx/coins.ogg"
            Celeste80s.c "You girls closing it down tonight, are you?"
            Celeste80s.c "You're the only ones left."
            Melody80s.c "We'll be outta your hair soon... just some unfinished business."
            scene vf438mel19 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1074.mp3")
            Valeria80s.c "'Kay, so... rules?"
            Melody80s.c "Rules? Oh, I'm so glad you asked."
            Melody80s.c "One: no whining when I destroy you."
            Melody80s.c "Two: no distracting the champ with those big pretty eyes."
            Melody80s.c "Three: if you accidentally win, you have to act humble about it."
            Melody80s.c "And four..."
            Melody80s.c "You buy the next round."
            Melody80s.c "Now come on, pick your character."

            scene vf438mel20 with dissolve
            play sound "audio/sfx/arcade2.ogg"
            Melody80s.c "You do realize you have, like, ZERO chance of beating me, right?"
            Melody80s.c "I grew up playing this bad-boy baby!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1075.mp3")
            Valeria80s.c "Yeah, yeah... keep talking. I'm still taking that car."

            scene vf438mel21 with dissolve
            play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
            play sound "audio/sfx/arcade.ogg"
            n "Buttons mash furiously. [Melody80s.c] is completely in the zone, fingers dancing across the controls like she was born for this."
            n "[Valeria80s.c] struggles to keep up, frustration building with every lost round."
            $ voice("<volume 1.32>audio/voice/v024/val/v1076.mp3")
            Valeria80s.c "How are you so good at this?!"
            Melody80s.c "Practice, baby! Lots and lots of practice!"

            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0

            scene vf438mel22 with dissolve
            play audio "audio/sfx/airhockey5.ogg"
            play sound "audio/sfx/win.ogg"
            Melody80s.c "Aaaaannnnndddd... BOOM!"
            Melody80s.c "Game over, sweetness!"
            Melody80s.c "Nice try though, babe!"
            Melody80s.c "Two for two, baby! Undefeated!"
            Melody80s.c "I LOVE IT!!"

            scene vf438mel23 with dissolve
            Melody80s.c "Now, if I'm not mistaken... I think someone owes someone a little kiss?"
            scene vf438mel24 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1077.mp3")
            Valeria80s.c "Uh uh... not so fast."
            $ voice("<volume 1.32>audio/voice/v024/val/v1078.mp3")
            Valeria80s.c "Gimme one more shot. Double or nothin'."
            $ voice("<volume 1.32>audio/voice/v024/val/v1079.mp3")
            Valeria80s.c "I'm just getting the hang of it."
            $ voice("<volume 1.32>audio/voice/v024/val/v1080.mp3")
            Valeria80s.c "I'll beat you this time. Promise."

            scene vf438mel25 with dissolve
            play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
            play sound "audio/sfx/arcade.ogg"
            Melody80s.c "Okay... One more shot."
            Melody80s.c "But now you owe me TWO kisses! With tongue. Non-negotiable."
            $ voice("<volume 1.32>audio/voice/v024/val/v1081.mp3")
            Valeria80s.c "Deal. Prepare to eat your words."
            Melody80s.c "The only thing I'll be eating is victory pie, babe."

            scene vf438mel26 with dissolve
            play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
            play sound "audio/sfx/arcade.ogg"
            n "Even with her focus locked on button combos and timing, [Valeria80s.c] is still no match for [Melody80s.c]'s skills."
            n "Not willing to go down again, [Valeria80s.short_name] knows there's only one option left..."
            stop sound fadeout 2.0
            stop sound channel "background" fadeout 2.0
            scene vf438mel27 with hpunch
            play sound "audio/sfx/button.ogg"
            n "In one swift motion, [Valeria80s.short_name] reaches over and mashes [Melody80s.short_name]'s buttons."
            Melody80s.c "HEY! What the—?!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1082.mp3")
            Valeria80s.c "Oops! My bad! My hand slipped!"

            scene vf438mel28 with dissolve
            play sound "audio/sfx/win.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v1083.mp3")
            Valeria80s.c "(squeals with laughter) Ooohhhh... would you look at that!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1084.mp3")
            Valeria80s.c "The universe has spoken!"
            stop music fadeout 2.0
            scene vf438mel29 with vpunch
            play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 1.0
            play sound "audio/sfx/kiss3.ogg" loop
            play audio "audio/sfx/fall2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v1085.mp3")
            Valeria80s.c "Come here you..."
            n "Grabbing and pinning her to the table, [Valeria80s.c] passionately begins kissing [Melody80s.c]."
            n "Their lips and tongues frantically dancing in the now empty bar."
            stop sound fadeout 1.0
            call vvid46 from _call_vvid46
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel30 with dissolve
            play sound "audio/sfx/kiss3.ogg" loop
            n "Their chemistry finally has room to breathe, soft at first, then more certain with every second that passes."
            n "Their hearts race in sync as [Valeria80s.c] trails sweet kisses along [Melody80s.short_name]'s lips, cheek, and neck."
            stop sound fadeout 1.0
            scene vf438mel31 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            Melody80s.c "(laughing) Oh my god... I should have known..."
            Melody80s.c "You are SUCH a cheater! You literally pushed my buttons!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1086.mp3")
            Valeria80s.c "I have NO idea what you're talking about. My hand slipped."
            Melody80s.c "Your hand SLIPPED all the way across to MY side?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1087.mp3")
            Valeria80s.c "Maybe."

            scene vf438mel32 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1088.mp3")
            Valeria80s.c "Besides... I told you..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1089.mp3")
            Valeria80s.c "I. Always. Win."
            $ voice("<volume 1.32>audio/voice/v024/val/v1090.mp3")
            Valeria80s.c "(softly) Maybe I didn't catch ALL the rules." 
            $ voice("<volume 1.32>audio/voice/v024/val/v1091.mp3")
            Valeria80s.c "(softly) Like what happens when the champ gets kissed senseless by a sore loser."
            $ voice("<volume 1.32>audio/voice/v024/val/v1092.mp3")
            Valeria80s.c "(softly) Because I could get used to this..."
            Melody80s.c "(softly) I might just let you get away with it this once..."

            call screen transition_screen(_("A FEW MOMENTS LATER...")) with dissolve
            scene vf438mel33 with dissolve
            play sound "audio/sfx/night2.ogg" channel "background" loop fadein 2.0
            n "Outside, wrapped in each other's arms, wordless seconds pass."
            n "The silence almost deafening. The only noise is the sounds of their hearts beating in their ears."
            n "The pull between them is undeniable."
        
            scene vf438mel34 with dissolve
            play sound "audio/sfx/kiss3.ogg" loop
            n "A gentle spark passes between them, the world falling away as their lips finally meet in a slow, breathless kiss."
            n "No further words were needed as [Valeria80s.c]'s lips passionately crash into [Melody80s.c]'s."
            n "Both girls cast aside the 'what ifs' and all the reasons they shouldn't be together."
            n "The only thing that mattered was here and now."   

            scene vf438mel35 with dissolve
            n "They pull apart just long enough to catch their breath, foreheads touching, hearts racing."
            Melody80s.c "(breathlessly) Don't... stop kissing... me..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1093.mp3")
            Valeria80s.c "(whispering) ...never..."
            n "[Valeria80s.c] kisses her again, slow and deep, their arms wrapped around each other as if the world might end."
            stop sound fadeout 2.0
            scene vf438mel36 with dissolve 
            n "[Valeria80s.c] crouches down, her eyes drinking in every curve of [Melody80s.c]'s body, a soft smile on her lips."
            n "Her hands glide slowly from [Melody80s.c]'s shoulders, tracing down her arms, her waist, and finally resting on her hips, fingertips memorizing every inch."
            $ voice("<volume 1.32>audio/voice/v024/val/v1094.mp3")
            Valeria80s.c "God... you're absolutely breathtaking."
            $ voice("<volume 1.32>audio/voice/v024/val/v1095.mp3")
            Valeria80s.c "Every single inch of you... I want to memorize it all."
            Melody80s.c "(blushing) Stop staring at me like that..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1096.mp3")
            Valeria80s.c "(softly) Can't help it. You're too beautiful not to."

            scene vf438mel37 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            n "[Valeria80s.c] sinks lower, her breath warm against [Melody80s.c]'s skin as she trails slow, adoring kisses up and down the soft curve of her outer thigh."
            n "She lets her lips linger, savoring the taste and the shiver she feels beneath her touch, each kiss growing bolder, more reverent, more hungry."
            n "[Melody80s.c]'s skin tingles, goosebumps rising where [Valeria80s.c]'s mouth worships her, the world narrowing to the heat between them."
            $ voice("<volume 1.32>audio/voice/v024/val/v1097.mp3")
            Valeria80s.c "(softly) You're so soft... so perfect..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1098.mp3")
            Valeria80s.c "I could do this forever, [Melody80s.short_name]."

            scene vf438mel38 with dissolve
            n "[Valeria80s.c]'s fingers dance lightly over [Melody80s.c]'s skin, making her giggle and squirm at first, a sweet, ticklish spark between them."
            n "But as [Valeria80s.c]'s touch grows softer and more loving, [Melody80s.c]'s laughter fades into a dreamy smile, her eyes shining with warmth."
            Melody80s.c "(giggling) That tickles, you tease..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1099.mp3")
            Valeria80s.c "(smirking) Good. I love watching you squirm."
            Melody80s.c "Mmm... I've wanted this since the moment I saw you."
            Melody80s.c "Just... don't stop, okay?"

            scene vf438mel39 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1100.mp3")
            Valeria80s.c "(smiling) I'm not going anywhere, babe..."

            scene vf438mel40 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            n "Hooking her fingers in the waistband of [Melody80s.c]'s fishnet, she slowly and sensually slides it down her thighs."
            n "Her fingertips savor the smooth, perfect skin of her legs."
            n "The scent of her arousal hardens [Valeria80s.c]'s nipples beneath her top."
            n "Resting her palm on the inside of her leg, [Valeria80s.c] gently slides her hand up the inside of her thigh."

            scene vf438mel41 with dissolve
            $ Melody80s.unlock_kink(_("FINGERING"), notify=False)
            $ Valeria80s.unlock_kink(_("FINGERING"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
            play sound "audio/sfx/chpok3.ogg"
            n "Ever so lightly brushing the back of her finger along her swollen slit, [Valeria80s.c] looks up at [Melody80s.c]'s beautiful face."
            $ voice("<volume 1.32>audio/voice/v024/val/v1101.mp3")
            Valeria80s.c "(whispering) Let me take away all the pain..."

            scene vf438mel42 with dissolve
            play audio "audio/sfx/breath.ogg"
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "[Melody80s.c] bites her finger, trying to muffle a moan as heat rushes through her body."
            n "She feels her heart pounding, every nerve alive with want, the world outside fading away."
            Melody80s.c "(breathlessly) Hmmmmm... yesssss... please yessss..."

            scene vf438mel43 with dissolve
            n "[Valeria80s.c] slowly slides the tip of her finger between [Melody80s.c]'s folds, her wet pussy dripping down [Valeria80s.c]'s hand."
            n "As her finger moves in and out, [Valeria80s.c] leans in, her tongue gliding up and down [Melody80s.c]'s thigh, savoring every perfumed inch of her perfect skin while her hand keeps a steady, gentle rhythm inside."
            stop sound fadeout 1.0
            call vvid55 from _call_vvid55
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel44 with dissolve
            play audio "audio/sfx/ahhh12.ogg"
            Melody80s.c "Ahhhh... fuck [Valeria80s.short_name]... yes..."
            Melody80s.c "Just like that... don't stop..."

            scene vf438mel45 with dissolve
            stop sound fadeout 2.0
            n "Rising to her feet, [Valeria80s.c] keeps her hand buried deep inside [Melody80s.c], her fingers gliding in and out with slow, deliberate strokes."
            n "Their eyes lock, [Valeria80s.c] gazing down with a fierce, loving intensity, her body towering over [Melody80s.c]'s trembling form."
            n "Every thrust of her hand is matched by a subtle roll of her hips, her thumb circling and teasing, never breaking eye contact."
            $ voice("<volume 1.32>audio/voice/v024/val/v1102.mp3")
            Valeria80s.c "Look at me, baby. I want to see every second of your pleasure."
            Melody80s.c "Don't stop... please... I need you inside me... just like that..."

            scene vf438mel46 with dissolve
            play sound "audio/sfx/insert.ogg"
            Melody80s.c "Yes... right there... keep going..." 
            call vvid32 from _call_vvid32
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene vf438mel47 with dissolve
            Melody80s.c "Don't look away..."
            Melody80s.c "I want to see your eyes... feel how much you want me..."

            scene vf438mel48 with dissolve
            play sound "audio/sfx/chpok6.ogg"
            n "[Melody80s.c]'s body starts to lose its balance, her knees trembling as [Valeria80s.c] moves in and out of her. Each thrust makes her shudder, barely able to keep herself upright."
            Melody80s.c "HMMMM! YES!"
            Melody80s.c "Slide it in nice and slow... feel my pussy wrap around your soft finger."

            scene vf438mel49 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "[Valeria80s.c]'s hands move with loving confidence, her fingers gliding over [Melody80s.c]'s slick heat, searching for every secret place that makes her gasp."
            n "She teases, circling and stroking, her touch both gentle and electric, like she's unlocking [Melody80s.c]'s heart and body at once."
            Melody80s.c "Oh god yes... feel how tight I am."
            Melody80s.c "My little pussy is burning for your touch."
            Melody80s.c "I'm so close... keep... Ahhh!... slowly..."
            call vvid33 from _call_vvid33
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel50 with dissolve
            play audio "audio/sfx/insert.ogg"
            n "[Valeria80s.c] finds that perfect spot inside, pressing and stroking with expert care. [Melody80s.c]'s body arches, her breath catching as pleasure floods through her."
            Melody80s.c "(whispering) That's it babe... can you feel?"
            Melody80s.c "(whispering) You're driving me crazy... deeper... please..."
            stop sound fadeout 2.0
            scene vf438mel51 with dissolve
            play sound "audio/sfx/kiss3.ogg"
            n "[Valeria80s.c] leans in, capturing [Melody80s.c]'s moans with a deep, hungry kiss. Their mouths meet, desperate and soft, muffling the sounds of pleasure that threaten to spill into the night."
            n "[Valeria80s.c]'s fingers never stop moving, coaxing [Melody80s.c] higher with every stroke."
            n "She seals their lips together, swallowing every moan, keeping their secret safe in the quiet alley."
            n "Her soaked lips now provide little resistance. The slick sounds of [Valeria80s.c] fingering her are the only sounds in the alley."
            $ voice("<volume 1.32>audio/voice/v024/val/v1103.mp3")
            Valeria80s.c "(whispering) Kiss me..."

            scene vf438mel52 with dissolve
            play sound "audio/sfx/insert.ogg"
            n "Their lips tangle, tongues exploring, as [Valeria80s.c]'s hand slides lower, spreading [Melody80s.c] open with reverent care."
            n "[Melody80s.c]'s body trembles, her pussy aching and ready, every barrier gone."
            Melody80s.c "(whispering) Fill me again... deeper, babe... I need you..."

            scene vf438mel53 with dissolve
            play sound "audio/sfx/pussy1.ogg" loop
            n "[Valeria80s.c] teases [Melody80s.c]'s clit with slow, deliberate circles, her fingers slick and sure. She finds the most sensitive spot, holding [Melody80s.c] on the edge."
            Melody80s.c "Massage my clit... yes... right there..."
            Melody80s.c "Just... slip it in again... hmmmm... please..."

            stop sound fadeout 2.0
            scene vf438mel54 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            n "[Valeria80s.c] pushes her fingers deeper, curling them to stroke [Melody80s.c]'s g-spot with practiced tenderness. [Melody80s.c]'s body tenses, her walls clenching around [Valeria80s.c], so close to release."
            Melody80s.c "Oh god yes... feel my pussy squeeze you, babe... don't stop..."

            scene vf438mel55 with dissolve
            n "[Melody80s.c] reaches up, gently caressing [Valeria80s.c]'s cheek, her eyes shining with love and need."
            Melody80s.c "(whispering) From the first time I saw you... I felt it."
            Melody80s.c "(whispering) Something pure... something special..."
            Melody80s.c "(whispering) When your car broke down... you didn't stop or hesitate. You just kept going all the way here."
            Melody80s.c "(whispering) Just like that, I want you to finish what you started, right here, right now."
            Melody80s.c "(whispering) I'm ready for you. I'm all yours."
            scene vf438mel56 with dissolve
            play audio "audio/sfx/hlup2.ogg"
            n "Hearing those words, [Valeria80s.c] slides in a second finger, stretching [Melody80s.c] open, her hand working in perfect rhythm."
            n "Their mouths meet again, breath mingling, as [Valeria80s.c] brings her closer and closer to the edge."
            play sound "audio/sfx/fingering.ogg" loop
            n "[Melody80s.c]'s juices coat [Valeria80s.c]'s hand, her hips rocking helplessly, lost in the pleasure [Valeria80s.c] gives her."
            $ voice("<volume 1.32>audio/voice/v024/val/v1104.mp3")
            Valeria80s.c "(whispering) That's it baby... I can feel it coming... let it all out for me..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1105.mp3")
            Valeria80s.c "(whispering) I've got you... just let it happen... give me everything..."
            call vvid36 from _call_vvid36
            $ config.menu_include_disabled = False
            $ side_choice = False
            stop sound fadeout 2.0

            scene vf438mel57 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "An unstoppable wave, from her toes to her head, begins crashing over her."
            n "Her eyes roll back as the pleasure reaches its peak, an unstoppable wave of ecstasy."
            Melody80s.c "AHHHHH... I'M COMING!!!"
            Melody80s.c "...FUUCCKK YYEEESSSS!!!!"
            call vvid40 from _call_vvid40
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel58 with dissolve
            play sound "audio/sfx/hug2.ogg"
            n "Melody wraps her arms around [Valeria80s.c], holding her as tightly as she can."
            n "Silent tears stream down her cheeks. She buries her face in [Valeria80s.c]'s shoulder, trying to hide her trembling."
            n "For the first time in so long, someone has made her feel this happy. She doesn't want [Valeria80s.c] to see her cry."

            scene vf438mel59 with dissolve
            n "They hold each other tightly, heartbeats pressed together, the world around them utterly still."
            n "For a moment, the air barely moves. It feels as if they are floating, weightless in each other's arms."
            n "Neither wants to let go, both lost in the quiet, perfect closeness."
            $ voice("<volume 1.32>audio/voice/v024/val/v1106.mp3")
            Valeria80s.c "Are you okay sweetie?"
            Melody80s.c "I'm okay... just hold me... just another second..."
            scene vf438mel60 with dissolve
            n "Averting her face, [Melody80s.c] softly pushes past [Valeria80s.c], silently wiping her eyes."
            $ voice("<volume 1.32>audio/voice/v024/val/v1107.mp3")
            Valeria80s.c "[Melody80s.short_name]?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1108.mp3")
            Valeria80s.c "Are you okay babe? Do you want to go home?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1109.mp3")
            Valeria80s.c "I'm sorry if I came on too strong..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1110.mp3")
            Valeria80s.tc "She's putting on a brave face... but I can see it in her eyes. Something's hurting her. What has she been through all this time?"
            scene vf438mel62 with hpunch
            play sound "audio/sfx/vjuh1.ogg"
            n "[Melody80s.c] takes a deep breath, pulls herself together, and suddenly pushes [Valeria80s.c] back against the wall."
            Melody80s.c "No, I'm fine. Really."
            n "She flashes a playful smile, doing her best to hide any trace of emotion."

            scene vf438mel63 with dissolve
            Melody80s.c "Now it's your turn."
            $ voice("<volume 1.32>audio/voice/v024/val/v1111.mp3")
            Valeria80s.tc "Her smile doesn't reach her eyes. And what did she mean by 'quiet doesn't hit' earlier?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1112.mp3")
            Valeria80s.tc "Nope, not going to ask her. She's been through enough."
        
            scene vf438mel64 with dissolve
            play sound "audio/sfx/fall2.ogg"
            play audio "audio/sfx/ahhh10.ogg"
            n "In a sudden burst of wild energy, [Melody80s.c] quickly strips [Valeria80s.c] and lays her down."
            n "Without hesitation, she spreads [Valeria80s.c]'s legs and presses her mouth hungrily to her pussy."
            Valeria80s.c "Aaaahhhh!!!..." #NO VOICE
            $ voice("<volume 1.32>audio/voice/v024/val/v1114.mp3")
            Valeria80s.c "Yes!! Don't stop... it's all yours!!..."

            scene vf438mel65 with dissolve
            play sound "audio/sfx/pussy1.ogg" loop
            n "The insane pleasure between her legs instantly fogging her brain."
            n "Her only thoughts focused on the sensation of [Melody80s.c]'s tongue rapidly flicking her engorged clit."
            call vvid42 from _call_vvid42
            $ config.menu_include_disabled = False
            $ side_choice = False
            stop sound fadeout 2.0

            scene vf438mel66 with dissolve
            $ Melody80s.unlock_kink(_("ORALJOB"), notify=False)
            $ Valeria80s.unlock_kink(_("ORALJOB"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
            play sound "audio/sfx/fingeringslow.ogg" loop
            n "Overwhelmed by pleasure, [Valeria80s.short_name] grabs the back of [Melody80s.c]'s head, pulling her deeper between her thighs."
            n "[Melody80s.c]'s tongue works eagerly, exploring every inch, her lips and mouth worshipping [Valeria80s.c] with hungry devotion."
            $ voice("<volume 1.32>audio/voice/v024/val/v1115.mp3")
            Valeria80s.c "Stick your tongue out... for me..."
            Valeria80s.c "Please... right there... Ahhhhhh... just... like that..." #NO VOICE
            call vvid38 from _call_vvid38
            $ config.menu_include_disabled = False
            $ side_choice = False
            stop sound fadeout 2.20

            scene vf438mel67 with dissolve
            play sound "audio/sfx/SWFSuck76.ogg"
            n "[Melody80s.c] plunges her tongue deep inside [Valeria80s.short_name], then wraps her lips around her clit, sucking and flicking with wild, hungry abandon."
            n "[Valeria80s.c]'s hips buck helplessly, her hands tangled in [Melody80s.c]'s hair as waves of pleasure crash through her."
            Valeria80s.c "...RIGHT THERE!!!... Ahhhhhh!!!" #NO VOICE
            Valeria80s.c "I'm... gonna... cum!!!... YYEESSSS!!!" #NO VOICE

            scene vf438mel68 with dissolve
            n "As the waves of pleasure fade, [Valeria80s.c] gently strokes [Melody80s.c]'s hair, her breath still shaky."
            n "But instead of basking in her own ecstasy, she looks down at [Melody80s.c], concern flickering in her eyes."
            $ voice("<volume 1.32>audio/voice/v024/val/v1119.mp3")
            Valeria80s.c "Hey... are you okay? I didn't hurt you, did I?"

            scene vf438mel69 with dissolve
            n "[Melody80s.c] looks up, her lips glistening, and grins."
            Melody80s.c "Are you kidding? I'm amazing. And so are you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1120.mp3")
            Valeria80s.tc "Such a sweet liar. I can see it in your eyes... but I don't blame you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1121.mp3")
            Valeria80s.tc "All this happiness... it must have stirred up something painful."
            Melody80s.c "(smiling) Mmm... you taste even better than I imagined."
            $ voice("<volume 1.32>audio/voice/v024/val/v1122.mp3")
            Valeria80s.c "(breathlessly) Oh my god, [Melody80s.short_name]..."
            Melody80s.c "Ready for round two? Because I'm just getting started with you."
            scene vf438mel70 with dissolve
            n "With a playful, loving smile, [Melody80s.c] slides up and climbs on top of [Valeria80s.c], straddling her hips and looking down into her eyes with warmth and affection."

            scene vf438mel71 with dissolve
            $ Melody80s.unlock_kink(_("SPIT PLAY"), notify=False)
            $ Valeria80s.unlock_kink(_("SPIT PLAY"), notify=False)
            $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
            n "[Melody80s.c] gently cradles [Valeria80s.c]'s head in her hands, her fingers threading softly through her hair."
            n "[Valeria80s.c] surrenders herself completely, melting into [Melody80s.c]'s touch, trusting her with every part of her body and heart."
            Melody80s.c "I have something special for you..."
            Melody80s.c "Something a little naughty. Do you trust me?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1123.mp3")
            Valeria80s.c "(smiling) With my life, babe."
            Melody80s.c "(playfully) Good girl. Now open wide for me..."
            n "Looking deep into her eyes, [Valeria80s.c] obediently parts her lips."
            scene vf438mel72 with dissolve
            n "A slow, sensual hush falls over them as [Melody80s.c] leans in, her lips glistening with a playful promise."
            n "The air between them is thick with anticipation, every heartbeat echoing the wild, breathless energy of their love."
            play sound "audio/sfx/SWFSlosh26.ogg"
            n "Gathering the sweet mixture of the remnants of [Valeria80s.c] cum and her own saliva in her, she sensually drools the love concoction over her bottom lip."
            scene vf438mel73 with dissolve
            play sound "audio/sfx/insert.ogg"
            n "[Melody80s.c] grins at [Valeria80s.c], her eyes sparkling as she lets a drop of their mixed sweetness hang from her tongue."
            n "She leans in close, letting it fall onto [Valeria80s.c]'s lips, both of them giggling a little at how intimate and silly it feels."
            n "The taste makes [Valeria80s.short_name] shiver, but it's the way [Melody80s.c] looks at her, so open and loving, that really makes her heart race."

            call vvid35 from _call_vvid35
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel74 with dissolve
            play sound "audio/sfx/kiss3.ogg"
            n "Their lips crash together in a wild, hungry kiss, soft at first, then deepening with every heartbeat."
            n "Tongues tangle, breaths mingle, and the world blurs around them as they lose themselves in each other."
            n "Saliva glistens between their mouths, passion spilling over as hands roam and bodies press close, desperate for more."
            Melody80s.c "(whispering) Good girl... hold it in there..."

            scene vf438mel75 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            n "Gently caressing her head with one hand, she slowly pushes two fingers into [Valeria80s.c]'s mouth."
            n "Offering no resistance, [Valeria80s.c] begins suckling the digits now teasing the back of her throat."
            n "A small gag is more than enough to fill her mouth with fresh saliva..."
            call vvid39 from _call_vvid39
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel76 with dissolve
            n "[Melody80s.c] slowly pulls her fingers from [Valeria80s.c]'s mouth and gives her a sweet, playful smile."
            Melody80s.c "So sexy..."
            Melody80s.c "You're so beautiful."
            Melody80s.c "Stay just like that baby... not finished with you yet."

            scene vf438mel77 with dissolve
            n "Rolling off of her, [Melody80s.c] slides [Valeria80s.c]'s legs wide open, once again exposing her glistening labia and clit."
            Melody80s.c "(whispering in her ear) Let me rub our juices all over that delicious pussy baby."
            Melody80s.c "Feels good doesn't it?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1124.mp3")
            Valeria80s.c "Hmmm... so good... don't stop..."
            call vvid63 from _call_vvid63
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene vf438mel78 with dissolve
            play sound "audio/sfx/insert.ogg"
            Melody80s.c "I'm not stopping till you cum again for me..."
            Melody80s.c "Can you cum again babe? Cum again for me?"

            scene vf438mel79 with dissolve
            play sound "audio/sfx/breath.ogg"
            Valeria80s.c "(panting)... yes... keep going... never stop..." #NO VOICE
            Melody80s.c "Hmmmm That's my girl. I can feel that little kitty getting tighter and tighter."
            Melody80s.c "Squeeze my fingers with that pussy... squeeze them baby..."
            Valeria80s.c "(moaning) [Melody80s.short_name]... I'm yours... all yours..." #NO VOICE
            Melody80s.c "(whispering) That's right, baby. You belong to me now."

            scene vf438mel80 with dissolve
            play sound "audio/sfx/pussy1.ogg" loop
            n "Her fingers now like an engine's piston, fuck [Valeria80s.c]'s pussy at a fevered pace."
            n "The rapid, yet gentle strokes coaxing the cum from her body."
            Melody80s.c "...almost... there... do it for me babe... give me that sweet release again..."
            stop sound fadeout 2.0
            scene vf438mel81 with dissolve
            play sound "audio/sfx/kiss3.ogg"
            n "With [Melody80s.c]'s whispered words already pushing her to the edge, the now familiar taste of her mouth and tongue prove too much to handle."
            stop sound fadeout 2.0
            call vvid34 from _call_vvid34
            $ config.menu_include_disabled = False
            $ side_choice = False

            stop sound fadeout 2.0
            scene vf438mel82 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            Valeria80s.c "FUUUCCKKK MEEEEEE!!!!!" # NO VOICE
            n "Her cum coats her thighs and [Melody80s.short_name]'s hand and forearm. The remainder creates a small puddle on the ground beneath them."

            scene vf438mel83 with dissolve
            n "Rolling over, both girls quietly embrace each other. Once again, their touch, not their words were the only thing necessary."
            $ voice("<volume 1.32>audio/voice/v024/val/v1128.mp3")
            Valeria80s.c "(whispering) I could stay like this forever."
            Melody80s.c "(whispering) Me too babe... me too."
            $ voice("<volume 1.32>audio/voice/v024/val/v1129.mp3")
            Valeria80s.tc "My hero."
            scene vf438mel84 with dissolve
            play sound "audio/sfx/grab1.ogg"
            n "After a few quiet minutes in each other's arms, they both regain their composure and start gathering their clothes."
            Melody80s.c "Come on sweetie... let's get outta here."
            $ voice("<volume 1.32>audio/voice/v024/val/v1130.mp3")
            Valeria80s.c "(smiling) Where to next, partner?"
            Melody80s.c "Anywhere. As long as I'm with you."

        "[Valeria80s.c] Wins":
            scene vf438valwin1 with dissolve
            play sound "audio/sfx/airhockey4.ogg"
            play audio "audio/sfx/airhockey5.ogg"
            n "With a dramatic flick, [Valeria80s.short_name] sends the puck flying, catching [Melody80s.c] totally off-guard."
            n "The final 'chunk' echoes through the bar, and [Valeria80s.c]'s victory is official."

            scene vf438valwin2 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1131.mp3")
            Valeria80s.c "LADIES AND GENTLEMEN... I PRESENT TO YOU..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1132.mp3")
            Valeria80s.c "THE UNDISPUTED, UNDEFEATED, AIR HOCKEY QUEEN OF THE KNOWN UNIVERSE..."
            Valeria80s.c "[Valeria80s.c]!!! Bow before me!" #NO VOICE
            Melody80s.c "Oh god, here we go."

            scene vf438valwin3 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1134.mp3")
            Valeria80s.c "They said it couldn't be done!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1135.mp3")
            Valeria80s.c "They said '[Valeria80s.short_name], you're way in over your head!'"

            $ voice("<volume 1.32>audio/voice/v024/val/v1136.mp3")
            Valeria80s.c "But here we are: me, GLORIOUSLY victorious, and you, adorably crushed!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1137.mp3")
            Valeria80s.c "And as the gracious champion that I am, I present to you..."

            scene vf438valwin4 with dissolve
            play sound "audio/sfx/glass2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v1138.mp3")
            Valeria80s.c "... your consolation prize: a drink and the last sad, lonely onion rings!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1139.mp3")
            Valeria80s.c "Even they look defeated. Perfect."

            scene vf438valwin5 with dissolve
            play sound "audio/sfx/hug2.ogg"
            $ voice("<volume 1.32>audio/voice/v024/val/v1140.mp3")
            Valeria80s.c "Aww, come here, you big baby..."
            $ voice("<volume 1.32>audio/voice/v024/val/v1141.mp3")
            Valeria80s.c "Don't be upset. You're still MY champion, even when you lose."
            $ voice("<volume 1.32>audio/voice/v024/val/v1142.mp3")
            Valeria80s.c "Honestly, watching you try so hard was the best part."
            $ voice("<volume 1.32>audio/voice/v024/val/v1143.mp3")
            Valeria80s.c "You make losing look adorable. It's honestly unfair."

            scene vf438valwin6 with dissolve
            play sound "audio/sfx/eat3.ogg"
            Melody80s.c "You are enjoying this WAY too much, aren't you?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1144.mp3")
            Valeria80s.c "Too much? Impossible. This is the EXACT right amount of enjoyment."
            $ voice("<volume 1.32>audio/voice/v024/val/v1145.mp3")
            Valeria80s.c "Besides, YOU'RE the one who said 'no hard feelings,' remember?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1146.mp3")
            Valeria80s.c "Consider this my victory lap. With a teensy bit of gloating."
            Melody80s.c "Teensy?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1147.mp3")
            Valeria80s.c "Okay, a LOT of gloating. But I earned it!"

            stop sound fadeout 2.0
            scene vf438valwin7 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1148.mp3")
            Valeria80s.c "Now, if I remember correctly..."

            $ voice("<volume 1.32>audio/voice/v024/val/v1149.mp3")
            Valeria80s.c "There's a VERY handsome man over there just DYING for some company!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1150.mp3")
            Valeria80s.c "Did you notice the way his pants make that 'swish swish' sound when he walks? TOTAL hottie material!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1151.mp3")
            Valeria80s.c "And that cologne! I could smell it from three tables away. Very... assertive."
            Melody80s.c "Assertive is one word for it."
            $ voice("<volume 1.32>audio/voice/v024/val/v1152.mp3")
            Valeria80s.c "You're SO lucky! Honestly, I'm kinda jealous! Hehe."
            Melody80s.c "Oh my god. Just. Shut. Up."
            $ voice("<volume 1.32>audio/voice/v024/val/v1153.mp3")
            Valeria80s.c "Chop chop! Don't keep true love waiting!"

            scene vf438valwin8 with dissolve
            Melody80s.c "Aaagghh... FINE. I'm going. I'm going."
            Melody80s.c "But this isn't over."
            $ voice("<volume 1.32>audio/voice/v024/val/v1154.mp3")
            Valeria80s.c "Oh, I know. That's what makes it fun!"
            Melody80s.c "I hate you."
            $ voice("<volume 1.32>audio/voice/v024/val/v1155.mp3")
            Valeria80s.c "Love you too!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1156.mp3")
            Valeria80s.c "Good luck babe!"

            scene vf438valwin9 with dissolve
            play sound "audio/sfx/footsteps4.ogg"
            Melody80s.tc "Unbelievable..."
            Melody80s.tc "No backing out now [Melody80s.short_name]."
            Melody80s.tc "A bet's a bet I guess."
            stop sound fadeout 2.0
            scene vf438valwin10 with dissolve
            Melody80s.c "Uh, hey... I'm Melody."
            Melody80s.c "You look... um... like you could use some company?"

            scene vf438valwin11 with hpunch
            Alexa.c "BITCH! You walk up in here like you own the place? Please!"
            Alexa.c "You see my man sittin' here and think, 'Ooo, maybe I get lucky tonight?' Not with that basic look, honey."
            Alexa.c "Go find yourself another man, slut—this one's taken."
            scene vf438valwin12 with vpunch
            Melody80s.c "What the hell is wrong with you? I'm not a whore, you psycho!"
            
            scene vf438valwin13 with dissolve
            Alexa.c "Yeah, keep tellin' yourself that, sweetie."
            Alexa.c "Oh, he's not alone."
            Alexa.c "He's got his hands full tonight."
            Alexa.c "Isn't that right, baby?"

            scene vf438valwin14 with dissolve
            play sound "audio/sfx/clothslides.ogg" 
            Alexa.c "Gonna have his full aaaaall night with mama's big juggs."
            Alexa.c "Ain't that right baby?"

            scene vf438valwin15 with dissolve
            Alexa.c "Now turn your skinny skank ass around and scram bitch."

            scene vf438valwin16 with dissolve
            Melody80s.c "(silently mouthing) What the actual fuck?"

            scene vf438valwin17 with dissolve
            n "[Valeria80s.c] nearly chokes on her drink, laughing as [Melody80s.c] slinks back in defeat."

            scene vf438valwin18 with dissolve
            Melody80s.c "Shut up. Don't say a word."
            Melody80s.c "And remind me to never bet with you again."

            scene vf438valwin19 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1157.mp3")
            Valeria80s.c "Now, sit back and watch a master at work."
            $ voice("<volume 1.32>audio/voice/v024/val/v1158.mp3")
            Valeria80s.c "You saw me crush air hockey—now watch me crush the dating game."

            scene vf438valwin20 with dissolve
            play sound "audio/sfx/footsteps4.ogg"
            n "[Valeria80s.c] spins on her heel, strutting across the bar with exaggerated confidence, hips swinging for maximum effect."
            n "She flashes [Melody80s.c] a wink, determined to show off."
            stop sound fadeout 2.0
            scene vf438valwin21 with dissolve
            Celeste80s.c "What can I get you, champ?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1159.mp3")
            Valeria80s.c "Whatever Mr. Handsome is drinking. Surprise me!"

            scene vf438valwin22 with dissolve
            play sound "audio/sfx/beer1.ogg"
            Celeste80s.c "You got it. Hope you like adventure."

            scene vf438valwin23 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1160.mp3")
            Valeria80s.c "Mmm... my favorite? Maybe?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1161.mp3")
            Valeria80s.c "Nothing like a cold... beer."

            scene vf438valwin24 with dissolve
            play sound "audio/sfx/gulp2.ogg"
            Celeste80s.c "Cheers, champ."
            $ voice("<volume 1.32>audio/voice/v024/val/v1162.mp3")
            Valeria80s.c "Bottoms up!"
            n "[Valeria80s.c] takes a big swig, instantly regretting it as the beer burns her throat."

            scene vf438valwin25 with dissolve
            play sound "audio/sfx/coughfemale.ogg"
            Celeste80s.c "Should've warned you, it's got a kick."

            scene vf438valwin26 with dissolve
            n "[Melody80s.c] bursts out laughing from across the bar as [Valeria80s.c] coughs and splutters."

            scene vf438valwin27 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1163.mp3")
            Valeria80s.tc "Great. Now my throat's on fire."
            $ voice("<volume 1.32>audio/voice/v024/val/v1164.mp3")
            Valeria80s.tc "Okay, plan B. Time to improvise."

            scene vf438valwin28 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1165.mp3")
            Valeria80s.c "Hey there, handsome... come here often, or just tonight?"

            scene vf438valwin29 with dissolve
            Stranger "Huh? Yeah, I guess... most nights. Maybe some days."
            Stranger "I dunno. It's all kind of a blur."
            Stranger "Thanks for asking, though!"

            scene vf438valwin30 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1166.mp3")
            Valeria80s.tc "No... you've got to be kidding me."
            $ voice("<volume 1.32>audio/voice/v024/val/v1167.mp3")
            Valeria80s.tc "Of course I gotta pick mister dough-head here."
            $ voice("<volume 1.32>audio/voice/v024/val/v1168.mp3")
            Valeria80s.tc "Like, take a hint dude. Jeez."

            scene vf438valwin31 with dissolve
            n "Once again, the sound of stifled laughter is heard from across the bar."
            n "And once again, the culprit is [Melody80s.c] vainly trying to cover her mouth as tears of laughter form in her eyes."

            scene vf438valwin32 with hpunch
            $ voice("<volume 1.32>audio/voice/v024/val/v1169.mp3")
            Valeria80s.c "See that girl over there? The one dying of laughter?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1170.mp3")
            Valeria80s.c "She's my best friend, and she thinks I can't pull this off."

            scene vf438valwin33 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1171.mp3")
            Valeria80s.c "She says I don't have a chance."
            $ voice("<volume 1.32>audio/voice/v024/val/v1172.mp3")
            Valeria80s.c "So, wanna help me prove her wrong?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1173.mp3")
            Valeria80s.c "Just follow my lead 'kay?"

            scene vf438valwin34 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1174.mp3")
            Valeria80s.c "Now, put your arm around my shoulder."
            $ voice("<volume 1.32>audio/voice/v024/val/v1175.mp3")
            Valeria80s.c "Trust me. It'll work like a charm."

            scene vf438valwin35 with hpunch
            Melody80s.tc "..."
            Melody80s.tc "What the hell?"

            scene vf438valwin36 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            Melody80s.c "Excuse me, can I steal my friend for a sec?"
            Melody80s.c "Private girl talk. Over there. Now."

            scene vf438valwin37 with dissolve
            Melody80s.c "Uh, don't you think you might be taking this a little bit too far?"
            Melody80s.c "You don't even know his name, do you?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1176.mp3")
            Valeria80s.c "Minor details, babe. I'm improvising here."
            $ voice("<volume 1.32>audio/voice/v024/val/v1177.mp3")
            Valeria80s.c "I'll call him... Steve. He looks like a Steve."
            Melody80s.c "His name is definitely not Steve."

            scene vf438valwin38 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1178.mp3")
            Valeria80s.c "Uh oh... sounds like someone's a teensy bit jealous, hmm?"
            $ voice("<volume 1.32>audio/voice/v024/val/v1179.mp3")
            Valeria80s.c "Come on, [Melody80s.short_name]. I put in SO much effort... can't I enjoy my prize for like five seconds?"
            Melody80s.c "You talked to him for thirty seconds!"
            $ voice("<volume 1.32>audio/voice/v024/val/v1180.mp3")
            Valeria80s.c "Quality over quantity!"

            scene vf438valwin39choice1 with dissolve
            $ voice("<volume 1.32>audio/voice/v024/val/v1181.mp3")
            Valeria80s.c "You know what? I'm feeling generous tonight."
            $ voice("<volume 1.32>audio/voice/v024/val/v1182.mp3")
            Valeria80s.c "We can share my brand new boyfriend here—I'll even let you call him Steve—or we can ditch him and have the best girls' night ever."
            $ voice("<volume 1.32>audio/voice/v024/val/v1183.mp3")
            Valeria80s.c "Your call, babe. Wild adventure with Not-Steve, or just us?"

            menu:
                "Share the fun with 'Not-Steve' ({color=e60712}{i}-1 [Melody80s.c]{/color}{/i}, {color=8006d6}{i}+2 COR{/color}{/i})":
                    $ intro_apply_stats(cor=[(Valeria80s, 2)], rom=[(Melody80s, CharacterType.VALERIA80S, -1)])
                    scene vf438valwin40yes1 with dissolve
                    Melody80s.c "Alright, fine. You've convinced me."
                    Melody80s.c "Let's have some fun with Not-Steve here."
                    Melody80s.c "But after that, you and I are gonna have a serious talk about your alcohol problem."

                    scene vf438valwin40yes2 with dissolve
                    play sound "audio/sfx/footsteps4.ogg"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1184.mp3")
                    Valeria80s.c "Oh hush, you love it. Besides, we're a team, remember?"
                    Melody80s.c "(smiling) Yeah, yeah... Team Trouble."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1185.mp3")
                    Valeria80s.c "Exactly! Now come on, partner. Time to rock this poor man's world."

                    stop sound fadeout 2.0
                    scene vf438valwin40yes3 with dissolve
                    Melody80s.c "Hey there, handsome. I'm [Melody80s.short_name]."
                    Melody80s.c "I see you've already met my partner in crime, [Valeria80s.short_name]?"
                    Stranger "Uh, yeah... for sure. What's up, [Melody80s.short_name]?"
                    Melody80s.c "Well, [Valeria80s.short_name] and I were just thinking..."
                    Melody80s.c "This party could use a little more... excitement."
                    Melody80s.c "What do you say? Ready for the best night of your life, big guy?"
                    Stranger "Hahaha... hell YEAH I am!"
                    Stranger "What you ladies got in mind?"

                    scene vf438valwin40yes4 with dissolve
                    Melody80s.c "Tell you what, Not-Steve."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1186.mp3")
                    Valeria80s.c "[Melody80s.short_name]!"
                    Melody80s.c "What? You started it!"
                    Melody80s.c "Anyway... let's take this party somewhere a little more private."
                    Melody80s.c "Sound like a plan?"
                    Stranger "Don't need to ask me twice... lead the way, sugar!"

                    scene vf438valwin40yes5 with dissolve
                    play sound "audio/sfx/night2.ogg" channel "background" loop fadein 2.0
                    play sound "audio/sfx/footsteps6.ogg"
                    n "Arm in arm, [Valeria80s.short_name] and [Melody80s.short_name] lead their 'prize' outside to the back alley."
                    n "The guy can barely keep up, his heart pounding as the girls tease him with every step."
                    stop sound fadeout 2.0
                    scene vf438valwin40yes6 with dissolve
                    Melody80s.c "Alright, big guy. Back against the wall."
                    Melody80s.c "Tonight's your lucky night."
                    Melody80s.c "Me and my girl here? We wanna blow off some steam. And you're gonna help us with that."
                    Melody80s.c "Just lean back and enjoy the ride, 'kay?"

                    scene vf438valwin40yes7 with dissolve
                    n "[Melody80s.c] stands in front of the guy, taking charge. Behind her, [Valeria80s.c] crouches low, her hands playfully spreading [Melody80s.c]'s thighs apart like she's about to crawl through a tunnel."
                    Melody80s.c "(glancing back at [Valeria80s.short_name]) You ready down there, partner?"
                    n "[Valeria80s.c] gives [Melody80s.c]'s legs a playful squeeze."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1187.mp3")
                    Valeria80s.c "(grinning) Born ready. Let's do this!"

                    scene vf438valwin40yes8 with dissolve
                    n "[Valeria80s.c] slips between [Melody80s.c]'s legs, crawling forward until she reaches the guy. She gives [Melody80s.c]'s thigh a playful squeeze, already in position."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1188.mp3")
                    Valeria80s.c "I'm in position!"
                    Melody80s.c "(laughing) Look at you, like a little commando. Alright, I got topside covered."

                    scene vf438valwin40yes9 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    n "[Melody80s.c] leans in and starts kissing the guy, keeping him distracted. Below, [Valeria80s.c] gets to work."
                    stop sound fadeout 2.0
                    scene vf438valwin40yes10 with dissolve
                    play sound "audio/sfx/clothdrop.ogg"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1189.mp3")
                    Valeria80s.c "Target acquired!"
                    n "[Melody80s.c] peeks down, breaking from the kiss."
                    Melody80s.c "(giggling) Copy that, gorgeous! You're cleared to engage!"
                    
                    scene vf438valwin40yes11 with dissolve
                    $ Valeria80s.unlock_kink(_("BLOWJOB"))
                    play sound "audio/sfx/insert.ogg"
                    n "[Valeria80s.c] leans in, her tongue flicking out to tease the tip, her eyes half-closed."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1190.mp3")
                    Valeria80s.c "Let's give him a show he'll never forget..."

                    scene vf438valwin40yes12 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    n "Squeezed warmly between [Melody80s.c]'s thighs, [Valeria80s.c] slowly takes the head into her mouth, her eyes fluttering closed."
                    n "Her lips wrap around him gently, feeling the weight on her tongue. She moves with a slow, deliberate rhythm, focused but unhurried."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1191.mp3")
                    Valeria80s.tc "This is... kind of ridiculous. But knowing she's right here with me makes it okay."
                    call vvid62 from _call_vvid62
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes13 with dissolve
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "[Valeria80s.c] works harder, her hair brushing against [Melody80s.c]'s thighs."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1192.mp3")
                    Valeria80s.c "Okay, backup needed! Get down here!"
                    stop sound fadeout 2.0
                    scene vf438valwin40yes14 with dissolve
                    n "[Melody80s.c] drops down behind [Valeria80s.c], hugging her from behind and pressing her cheek against [Valeria80s.c]'s back."
                    Melody80s.c "(whispering in [Valeria80s.short_name]'s ear) You look so hot right now..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1193.mp3")
                    Valeria80s.c "(POP!)... mmmmm... I think he's finally waking up for us."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1194.mp3")
                    Valeria80s.c "What do you think, babe?"
                    Melody80s.c "I think you're doing amazing, baby. Keep going."

                    scene vf438valwin40yes15 with dissolve
                    n "[Melody80s.c] moves in to help, her hand wrapping around the guy's shaft, holding him steady for [Valeria80s.c]. Both girls keep their eyes locked on his, making sure he doesn't lose focus for a second."
                    Melody80s.c "Time to blow his mind."

                    scene vf438valwin40yes16 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    n "[Melody80s.c] gently lifts [Valeria80s.c]'s chin, guiding the tip of his cock back to [Valeria80s.c]'s lips. She helps ease him into [Valeria80s.c]'s mouth, her touch soft and encouraging."
                    Melody80s.c "That's it, babe... nice and gentle."
                    n "[Valeria80s.c] opens wide, letting [Melody80s.c] guide her, both girls still watching the guy's face for every reaction."
                    call vvid54 from _call_vvid54
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes17 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    play audio "audio/sfx/clothslides.ogg"
                    n "As [Valeria80s.c] keeps sucking, [Melody80s.c] simply slips [Valeria80s.c]'s jacket off her shoulders, letting it fall to the ground." 
                    n "[Valeria80s.c] doesn't stop, her lips and tongue working the guy as [Melody80s.c] undresses her."
                    call vvid47 from _call_vvid47
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes18 with dissolve
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    play audio "audio/sfx/clothsdrop.ogg"
                    n "[Melody80s.c] unzips [Valeria80s.c]'s dress from behind, peeling it off."
                    Melody80s.c "Can't have my favorite girl overheating mid-mission..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1195.mp3")
                    Valeria80s.c "(briefly, breathless) Mmm... such a thoughtful partner."
                    stop sound fadeout 2.0
                    scene vf438valwin40yes19 with dissolve
                    play sound "audio/sfx/handjob2_slow.ogg" loop
                    play audio "audio/sfx/clothsdrop.ogg"
                    n "[Valeria80s.c] is now fully naked, still focused on her task. [Melody80s.c] stands back, admiring."
                
                    call vvid31 from _call_vvid31
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    stop sound fadeout 2.0
                    scene vf438valwin40yes20 with dissolve
                    play sound "audio/sfx/chpok6.ogg"
                    n "[Valeria80s.c] starts to push deeper, her lips stretching as his cock grows even thicker in her mouth. She looks a little nervous, but determined, her hands gripping his thighs."
                    Melody80s.c "You're doing so good, [Valeria80s.short_name]... just a little more."
                    n "The guy groans, his hips twitching as [Valeria80s.c] takes him deeper."

                    scene vf438valwin40yes21 with dissolve
                    play sound "audio/sfx/cum3.ogg"
                    n "Finally, the guy can't hold back. He grabs [Valeria80s.c]'s head, pushing her down until his cock is nearly in her throat. [Valeria80s.c] gags, but doesn't pull away, her eyes wide and watering."
                    Valeria80s.c "(GLURK) !!HMMMMM!!" #NO VOICE
                    call vvid51 from _call_vvid51
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes22 with dissolve
                    play audio "audio/sfx/cum3.ogg"
                    play sound "audio/sfx/man_moan2.ogg"
                    n "He cums violently, his moans echoing through the alley as thick ropes of cum fill [Valeria80s.c]'s mouth and throat."
                    Stranger "AAAHHHHH!! SHHHIIIIIITTTTT!!!"
                    Melody80s.c "(softly to [Valeria80s.short_name]) That's it baby... you did so good. Mission success!"
                    Valeria80s.c "(muffled) Mmph... gphh..." #NO VOICE

                    scene vf438valwin40yes23 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    n "[Melody80s.c] grins and starts undressing herself, tossing her top aside and reaching behind to unclasp her bra. Her eyes are locked on the guy, a playful challenge in her smile."
                    Melody80s.c "Don't think you're done yet, big guy. We're just getting started."
                    n "She slowly slides her bra straps down, letting her large breasts spill free, her nipples already hard."

                    scene vf438valwin40yes24 with dissolve
                    Melody80s.c "Eyes up here, buddy. My partner just rocked your world, now it's my turn."
                    call vvid60 from _call_vvid60
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes25 with dissolve
                    play sound "audio/sfx/clothdrop.ogg"
                    n "[Melody80s.c] points at her breasts, winking."
                    Melody80s.c "Well? You gonna stare all night, or are you gonna put that mouth to work?"

                    scene vf438valwin40yes26 with dissolve
                    play sound "audio/sfx/coughfemale.ogg"
                    n "As [Melody80s.c] continues her teasing narrative, [Valeria80s.c] gathers herself on the ground next to her."
                    n "The sheer volume of cum in her mouth forcing her to swallow some and spit the remainder out."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1198.mp3")
                    Valeria80s.c "(coughing) Okay... that was a LOT."

                    scene vf438valwin40yes27 with dissolve
                    n "The guy reaches out, grabbing [Melody80s.c]'s breasts in both hands, squeezing them firmly."
                    Melody80s.c "That's it, baby. Squeeze them, make them feel wanted."

                    scene vf438valwin40yes28 with dissolve
                    play sound "audio/sfx/lollipop.ogg"
                    n "He leans in and starts sucking [Melody80s.c]'s tits, his mouth hungry and rough, making her gasp and arch her back."
                    Melody80s.c "Mmm, that's it! Don't hold back, I'm not made of glass!"
                    call vvid43 from _call_vvid43
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes29 with dissolve
                    play sound "audio/sfx/breath.ogg"
                    n "[Melody80s.c] moans, her body pressing closer as his mouth works her nipples. Her arousal is obvious, her breath coming faster."
                    Melody80s.tc "(breathless) Okay he's... actually pretty good at this..."

                    scene vf438valwin40yes30 with dissolve
                    n "Popping her tit out of his mouth and grabbing her throat, he spins [Melody80s.c] around."
                    n "His once again erect cock now sandwiched between her moist thighs."
                    Melody80s.c "Oh! Someone's ready for round two."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1199.mp3")
                    Valeria80s.c "(moving closer) Need backup, partner?"
                    Melody80s.c "Always."

                    scene vf438valwin40yes31 with dissolve
                    n "[Valeria80s.c] steps in front of [Melody80s.c], cupping her face gently. For a moment, it's just them—the world shrinking to the space between their eyes."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1200.mp3")
                    Valeria80s.c "(softly) Hey there, beautiful."
                    Melody80s.c "(melting) Hey yourself, gorgeous."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1201.mp3")
                    Valeria80s.tc "God, those eyes... those lips... I don't know how much longer I can resist. Do I even want to?"
                    n "For a moment, time stops. They forget the man behind them, the alley, everything. Electric feelings tremble through their bodies—they both know they can't resist this, not any longer."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1202.mp3")
                    Valeria80s.c "Can I... ask you a question?"
                    call vvid45 from _call_vvid45
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes32 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    n "[Melody80s.c] and [Valeria80s.c] lean in, kissing each other passionately, their bodies pressed close as the guy holds [Melody80s.c] from behind."
                    n "[Valeria80s.c] didn't say her question out loud, but she didn't have to. The answer is right here—loud and clear—in the way [Melody80s.c] kisses her back."
                    stop sound fadeout 2.0
                    call vvid53 from _call_vvid53
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes33 with dissolve
                    $ Melody80s.unlock_kink(_("THIGH JOB"))
                    play sound "audio/sfx/pussy1.ogg" loop
                    n "[Valeria80s.c] presses her knee between [Melody80s.c]'s thighs, creating a perfect trap."
                    n "They keep kissing, savoring each other's taste as he thrusts between them."
                 
                    stop sound fadeout 2.0
                    call vvid57 from _call_vvid57
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes34 with dissolve
                    play sound "audio/sfx/plap.ogg" loop
                    n "The guy thrusts harder, his cock sliding back and forth between [Valeria80s.c]'s leg and [Melody80s.c]'s thighs, the friction driving him wild."
                    Stranger "Ahhh... almost there... you two are unreal... so fucking good..."

                    scene vf438valwin40yes35 with dissolve
                    Stranger "Just... a bit... more..."
                    n "[Valeria80s.c] cradles [Melody80s.c]'s face, foreheads touching, breathing each other in."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1203.mp3")
                    Valeria80s.c "(whispering) You're so beautiful like this..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1204.mp3")
                    Valeria80s.tc "I could stay like this forever... just looking into her eyes."
                    n "[Melody80s.c] can't reply—her body trembling from the pressure between her thighs."
                    n "All mixed feelings overwhelm her. She can barely keep herself together. The only thing she knows is that she's in good hands—someone near her, making her heart pound faster."

                    stop sound fadeout 2.0
                    scene vf438valwin40yes36 with dissolve
                    play sound "audio/sfx/squirt1.ogg"
                    n "Suddenly, the guy starts cumming, hot spurts splattering across [Valeria80s.c]'s leg and [Melody80s.c]'s thighs."

                    scene vf438valwin40yes37 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    n "He pulls back for a moment, his cock glistening."

                    scene vf438valwin40yes38 with dissolve
                    play sound "audio/sfx/cum3.ogg"
                    n "With a final, desperate thrust, he slams forward again, another huge spurt of cum erupting, even bigger than before."

                    scene vf438valwin40yes39 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    Melody80s.c "About your question... Here is my answer..."
                    n "They turn to each other and fall into a deep, passionate kiss, lost in the moment."
                    n "Their lips move together, soft and hungry at once. The world around them melts away, just two hearts finally finding each other."
                    stop sound fadeout 2.0
                    scene vf438valwin40yes40 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    n "Dropping to her knees, [Valeria80s.short_name] stares at the semi-erect cock still lodged between [Melody80s.short_name]'s legs."
                
                    call vvid44 from _call_vvid44
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes41 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    n "[Valeria80s.c] drops down and starts sucking his cock again, cleaning up the last drops of cum still dripping from him."
                    Valeria80s.c "(slurp)... mmmm hmmmm..." #NO VOICE
                    call vvid59 from _call_vvid59
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes42 with dissolve
                    play sound "audio/sfx/breath.ogg"
                    n "The guy collapses, completely spent and forgotten. [Valeria80s.c] looks at [Melody80s.c] with puffed cheeks, eyes sparkling."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1206.mp3")
                    Valeria80s.tc "I want to make her smile. I want to share everything with her—even this silly, messy moment."
                    

                    scene vf438valwin40yes43 with dissolve
                    $ Melody80s.unlock_kink(_("CUM SWAP"), notify=False)
                    $ Valeria80s.unlock_kink(_("CUM SWAP"), notify=False)
                    $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
                    Valeria80s.c "Ahhhhhh" #NO VOICE
                    n "Opening her mouth wide, the glistening trails of cum shine on [Valeria80s.c]'s tongue."
                    n "The remaining sticky remnants beginning to slide down her chin."

                    call vvid58 from _call_vvid58
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438valwin40yes44 with dissolve
                    play sound "audio/sfx/chmok2.ogg"
                    n "[Melody80s.c] leans in, sliding her tongue into [Valeria80s.c]'s mouth, savoring every drop they share."
                    Melody80s.c "Mmm... let me get all of it..."
                    n "They share the taste between them, their kiss deepening, becoming more passionate. The exhausted guy watching them is already forgotten—all that exists is the warmth between their lips."



                "Just the two of us ({color=e809ce}{i}+3 [Melody80s.c]{/color}{/i}, {color=e60712}{i}-1 COR{/i}{/color})":
                    $ intro_apply_stats(cor=[(Valeria80s, -1)], rom=[(Melody80s, CharacterType.VALERIA80S, 3)])
                    scene vf438valwin40yes1 with dissolve
                    Melody80s.c "Look at him, [Valeria80s.short_name]."
                    Melody80s.c "Dude can barely see straight, let alone sit upright."
                    Melody80s.c "By the look of him, I'd be surprised if he could find his own nose, let alone get it up."
                    Melody80s.c "Hard pass. Let's ditch this mess and have our OWN fun."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1208.mp3")
                    Valeria80s.c "Music to my ears, babe. Just remember one teensy tiny thing..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1209.mp3")
                    Valeria80s.c "I am the ULTIMATE air-hockey champ!"
                    Melody80s.c "Oh my god. Here we go again."
                    Melody80s.c "Come on, you. Let's go."

                    scene vf438mel13 with dissolve
                    Melody80s.c "Too bad about your handsome prince though."
                    Melody80s.c "He was kinda cute."
                    Melody80s.c "In a sloppy drunk kind of way."

                    scene vf438mel14 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v1210.mp3")
                    Valeria80s.c "Okaaaaaay..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1211.mp3")
                    Valeria80s.c "So it's just us now... what do you wanna do?"

                    scene vf438mel15 with dissolve
                    play sound "audio/sfx/glass2.ogg"
                    play audio "audio/sfx/vjuh2.ogg"
                    Melody80s.c "Okay! Change of plans. New bet."
                    Melody80s.c "Arcade games. You beat me, I'll let you take my car to Boner-City... free of charge."
                    Melody80s.c "If I beat you, I want..."
                    Melody80s.c "... a kiss. Deal?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1072.mp3")
                    Valeria80s.c "A kiss? That's all you want?"
                    Melody80s.c "For now."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1073.mp3")
                    Valeria80s.c "...Deal."
                    Melody80s.c "Lemme grab some tokens and then it's game time."

                    scene vf438mel16 with dissolve
                    Melody80s.c "'Scuse me... mind changing this up? 20 bucks in tokens, please."

                    scene vf438mel17 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    n "[Melody80s.c] fishes a crumpled bill from her bra and slides it across the counter with a grin."
                    scene vf438mel18 with dissolve
                    play sound "audio/sfx/coins.ogg"
                    Celeste80s.c "You girls closing it down tonight, are you?"
                    Celeste80s.c "You're the only ones left."
                    Melody80s.c "We'll be outta your hair soon... just some unfinished business."
                    scene vf438mel19 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v1074.mp3")
                    Valeria80s.c "'Kay, so... rules?"
                    Melody80s.c "Rules? Oh, I'm so glad you asked."
                    Melody80s.c "One: no whining when I destroy you."
                    Melody80s.c "Two: no distracting the champ with those big pretty eyes."
                    Melody80s.c "Three: if you accidentally win, you have to act humble about it."
                    Melody80s.c "And four..."
                    Melody80s.c "You buy the next round."
                    Melody80s.c "Now come on, pick your character."

                    scene vf438mel20 with dissolve
                    play sound "audio/sfx/arcade2.ogg"
                    Melody80s.c "You do realize you have, like, ZERO chance of beating me, right?"
                    Melody80s.c "I grew up playing this bad-boy baby!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1075.mp3")
                    Valeria80s.c "Yeah, yeah... keep talking. I'm still taking that car."

                    scene vf438mel21 with dissolve
                    play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
                    play sound "audio/sfx/arcade.ogg"
                    n "Buttons mash furiously. [Melody80s.c] is completely in the zone, fingers dancing across the controls like she was born for this."
                    n "[Valeria80s.c] struggles to keep up, frustration building with every lost round."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1076.mp3")
                    Valeria80s.c "How are you so good at this?!"
                    Melody80s.c "Practice, baby! Lots and lots of practice!"

                    stop sound fadeout 2.0
                    stop sound channel "background" fadeout 2.0

                    scene vf438mel22 with dissolve
                    play audio "audio/sfx/airhockey5.ogg"
                    play sound "audio/sfx/win.ogg"
                    Melody80s.c "Aaaaannnnndddd... BOOM!"
                    Melody80s.c "Game over, sweetness!"
                    Melody80s.c "Nice try though, babe!"
                    Melody80s.c "Two for two, baby! Undefeated!"
                    Melody80s.c "I LOVE IT!!"

                    scene vf438mel23 with dissolve
                    Melody80s.c "Now, if I'm not mistaken... I think someone owes someone a little kiss?"
                    scene vf438mel24 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v1077.mp3")
                    Valeria80s.c "Uh uh... not so fast."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1078.mp3")
                    Valeria80s.c "Gimme one more shot. Double or nothin'."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1079.mp3")
                    Valeria80s.c "I'm just getting the hang of it."  
                    $ voice("<volume 1.32>audio/voice/v024/val/v1080.mp3")
                    Valeria80s.c "I'll beat you this time. Promise."

                    scene vf438mel25 with dissolve
                    play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
                    play sound "audio/sfx/arcade.ogg"
                    Melody80s.c "Okay... One more shot."
                    Melody80s.c "But now you owe me TWO kisses! With tongue. Non-negotiable."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1081.mp3")
                    Valeria80s.c "Deal. Prepare to eat your words."
                    Melody80s.c "The only thing I'll be eating is victory pie, babe."

                    scene vf438mel26 with dissolve
                    play sound "audio/sfx/arcade2.ogg" channel "background" loop fadein 1.0
                    play sound "audio/sfx/arcade.ogg"
                    n "Even with her focus locked on button combos and timing, [Valeria80s.c] is still no match for [Melody80s.c]'s skills."
                    n "Not willing to go down again, [Valeria80s.short_name] knows there's only one option left..."
                    stop sound fadeout 2.0
                    stop sound channel "background" fadeout 2.0
                    scene vf438mel27 with hpunch
                    play sound "audio/sfx/button.ogg"
                    n "In one swift motion, [Valeria80s.short_name] reaches over and mashes [Melody80s.short_name]'s buttons."
                    Melody80s.c "HEY! What the—?!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1082.mp3")
                    Valeria80s.c "Oops! My bad! My hand slipped!"

                    scene vf438mel28 with dissolve
                    play sound "audio/sfx/win.ogg"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1083.mp3")
                    Valeria80s.c "(squeals with laughter) Ooohhhh... would you look at that!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1084.mp3")
                    Valeria80s.c "The universe has spoken!"
                    stop music fadeout 2.0
                    scene vf438mel29 with vpunch
                    play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 1.0
                    play sound "audio/sfx/kiss3.ogg" loop
                    play audio "audio/sfx/fall2.ogg"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1085.mp3")
                    Valeria80s.c "Come here you..."
                    n "Grabbing and pinning her to the table, [Valeria80s.c] passionately begins kissing [Melody80s.c]."
                    n "Their lips and tongues frantically dancing in the now empty bar."
                    stop sound fadeout 1.0
                    call vvid46 from _call_vvid46_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel30 with dissolve
                    play sound "audio/sfx/kiss3.ogg" loop
                    n "Their chemistry finally has room to breathe, soft at first, then more certain with every second that passes."
                    n "Their hearts race in sync as [Valeria80s.c] trails sweet kisses along [Melody80s.short_name]'s lips, cheek, and neck."
                    stop sound fadeout 1.0
                    scene vf438mel31 with dissolve
                    play sound "audio/sfx/kiss1.ogg"
                    Melody80s.c "(laughing) Oh my god... I should have known..."
                    Melody80s.c "You are SUCH a cheater! You literally pushed my buttons!"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1086.mp3")
                    Valeria80s.c "I have NO idea what you're talking about. My hand slipped."
                    Melody80s.c "Your hand SLIPPED all the way across to MY side?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1087.mp3")
                    Valeria80s.c "Maybe."

                    scene vf438mel32 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v1088.mp3")
                    Valeria80s.c "Besides... I told you..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1089.mp3")
                    Valeria80s.c "I. Always. Win."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1090.mp3")
                    Valeria80s.c "(softly) Maybe I didn't catch ALL the rules." 
                    $ voice("<volume 1.32>audio/voice/v024/val/v1091.mp3")
                    Valeria80s.c "(softly) Like what happens when the champ gets kissed senseless by a sore loser."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1092.mp3")
                    Valeria80s.c "(softly) Because I could get used to this..."
                    Melody80s.c "(softly) I might just let you get away with it this once..."

                    call screen transition_screen(_("A FEW MOMENTS LATER...")) with dissolve
                    scene vf438mel33 with dissolve
                    play sound "audio/sfx/night2.ogg" channel "background" loop fadein 2.0
                    n "Outside, wrapped in each other's arms, wordless seconds pass."
                    n "The silence almost deafening. The only noise is the sounds of their hearts beating in their ears."
                    n "The pull between them is undeniable."
                
                    scene vf438mel34 with dissolve
                    play sound "audio/sfx/kiss3.ogg" loop
                    n "A gentle spark passes between them, the world falling away as their lips finally meet in a slow, breathless kiss."
                    n "No further words were needed as [Valeria80s.c]'s lips passionately crash into [Melody80s.c]'s."
                    n "Both girls cast aside the 'what ifs' and all the reasons they shouldn't be together."
                    n "The only thing that mattered was here and now."   

                    scene vf438mel35 with dissolve
                    n "They pull apart just long enough to catch their breath, foreheads touching, hearts racing."
                    Melody80s.c "(breathlessly) Don't... stop kissing... me..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1093.mp3")
                    Valeria80s.c "(whispering) ...never..."
                    n "[Valeria80s.c] kisses her again, slow and deep, their arms wrapped around each other as if the world might end."
                    stop sound fadeout 2.0
                    scene vf438mel36 with dissolve 
                    n "[Valeria80s.c] crouches down, her eyes drinking in every curve of [Melody80s.c]'s body, a soft smile on her lips."
                    n "Her hands glide slowly from [Melody80s.c]'s shoulders, tracing down her arms, her waist, and finally resting on her hips, fingertips memorizing every inch."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1094.mp3")
                    Valeria80s.c "God... you're absolutely breathtaking."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1095.mp3")
                    Valeria80s.c "Every single inch of you... I want to memorize it all."
                    Melody80s.c "(blushing) Stop staring at me like that..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1096.mp3")
                    Valeria80s.c "(softly) Can't help it. You're too beautiful not to."

                    scene vf438mel37 with dissolve
                    play sound "audio/sfx/kiss1.ogg"
                    n "[Valeria80s.c] sinks lower, her breath warm against [Melody80s.c]'s skin as she trails slow, adoring kisses up and down the soft curve of her outer thigh."
                    n "She lets her lips linger, savoring the taste and the shiver she feels beneath her touch, each kiss growing bolder, more reverent, more hungry."
                    n "[Melody80s.c]'s skin tingles, goosebumps rising where [Valeria80s.c]'s mouth worships her, the world narrowing to the heat between them."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1097.mp3")
                    Valeria80s.c "(softly) You're so soft... so perfect..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1098.mp3")
                    Valeria80s.c "I could do this forever, [Melody80s.short_name]."

                    scene vf438mel38 with dissolve
                    n "[Valeria80s.c]'s fingers dance lightly over [Melody80s.c]'s skin, making her giggle and squirm at first, a sweet, ticklish spark between them."
                    n "But as [Valeria80s.c]'s touch grows softer and more loving, [Melody80s.c]'s laughter fades into a dreamy smile, her eyes shining with warmth."
                    Melody80s.c "(giggling) That tickles, you tease..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1099.mp3")
                    Valeria80s.c "(smirking) Good. I love watching you squirm."
                    Melody80s.c "Mmm... I've wanted this since the moment I saw you."
                    Melody80s.c "Just... don't stop, okay?"

                    scene vf438mel39 with dissolve
                    $ voice("<volume 1.32>audio/voice/v024/val/v1100.mp3")
                    Valeria80s.c "(smiling) I'm not going anywhere, babe..."

                    scene vf438mel40 with dissolve
                    play sound "audio/sfx/clothdrop.ogg"
                    n "Hooking her fingers in the waistband of [Melody80s.c]'s fishnet, she slowly and sensually slides it down her thighs."
                    n "Her fingertips savor the smooth, perfect skin of her legs."
                    n "The scent of her arousal hardens [Valeria80s.c]'s nipples beneath her top."
                    n "Resting her palm on the inside of her leg, [Valeria80s.c] gently slides her hand up the inside of her thigh."

                    scene vf438mel41 with dissolve
                    $ Melody80s.unlock_kink(_("FINGERING"), notify=False)
                    $ Valeria80s.unlock_kink(_("FINGERING"), notify=False)
                    $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
                    play sound "audio/sfx/chpok3.ogg"
                    n "Ever so lightly brushing the back of her finger along her swollen slit, [Valeria80s.c] looks up at [Melody80s.c]'s beautiful face."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1101.mp3")
                    Valeria80s.c "(whispering) Let me take away all the pain..."

                    scene vf438mel42 with dissolve
                    play audio "audio/sfx/breath.ogg"
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "[Melody80s.c] bites her finger, trying to muffle a moan as heat rushes through her body."
                    n "She feels her heart pounding, every nerve alive with want, the world outside fading away."
                    Melody80s.c "(breathlessly) Hmmmmm... yesssss... please yessss..."

                    scene vf438mel43 with dissolve
                    n "[Valeria80s.c] slowly slides the tip of her finger between [Melody80s.c]'s folds, her wet pussy dripping down [Valeria80s.c]'s hand."
                    n "As her finger moves in and out, [Valeria80s.c] leans in, her tongue gliding up and down [Melody80s.c]'s thigh, savoring every perfumed inch of her perfect skin while her hand keeps a steady, gentle rhythm inside."
                    stop sound fadeout 1.0
                    call vvid55 from _call_vvid55_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel44 with dissolve
                    play audio "audio/sfx/ahhh12.ogg"
                    Melody80s.c "Ahhhh... fuck [Valeria80s.short_name]... yes..."
                    Melody80s.c "Just like that... don't stop..."

                    scene vf438mel45 with dissolve
                    stop sound fadeout 2.0
                    n "Rising to her feet, [Valeria80s.c] keeps her hand buried deep inside [Melody80s.c], her fingers gliding in and out with slow, deliberate strokes."
                    n "Their eyes lock, [Valeria80s.c] gazing down with a fierce, loving intensity, her body towering over [Melody80s.c]'s trembling form."
                    n "Every thrust of her hand is matched by a subtle roll of her hips, her thumb circling and teasing, never breaking eye contact."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1102.mp3")
                    Valeria80s.c "Look at me, baby. I want to see every second of your pleasure."
                    Melody80s.c "Don't stop... please... I need you inside me... just like that..."

                    scene vf438mel46 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    Melody80s.c "Yes... right there... keep going..." 
                    call vvid32 from _call_vvid32_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene vf438mel47 with dissolve
                    Melody80s.c "Don't look away..."
                    Melody80s.c "I want to see your eyes... feel how much you want me..."

                    scene vf438mel48 with dissolve
                    play sound "audio/sfx/chpok6.ogg"
                    n "[Melody80s.c]'s body starts to lose its balance, her knees trembling as [Valeria80s.c] moves in and out of her. Each thrust makes her shudder, barely able to keep herself upright."
                    Melody80s.c "HMMMM! YES!"
                    Melody80s.c "Slide it in nice and slow... feel my pussy wrap around your soft finger."

                    scene vf438mel49 with dissolve
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "[Valeria80s.c]'s hands move with loving confidence, her fingers gliding over [Melody80s.c]'s slick heat, searching for every secret place that makes her gasp."
                    n "She teases, circling and stroking, her touch both gentle and electric, like she's unlocking [Melody80s.c]'s heart and body at once."
                    Melody80s.c "Oh god yes... feel how tight I am."
                    Melody80s.c "My little pussy is burning for your touch."
                    Melody80s.c "I'm so close... keep... Ahhh!... slowly..."
                    call vvid33 from _call_vvid33_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel50 with dissolve
                    play audio "audio/sfx/insert.ogg"
                    n "[Valeria80s.c] finds that perfect spot inside, pressing and stroking with expert care. [Melody80s.c]'s body arches, her breath catching as pleasure floods through her."
                    Melody80s.c "(whispering) That's it babe... can you feel?"
                    Melody80s.c "(whispering) You're driving me crazy... deeper... please..."
                    stop sound fadeout 2.0
                    scene vf438mel51 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    n "[Valeria80s.c] leans in, capturing [Melody80s.c]'s moans with a deep, hungry kiss. Their mouths meet, desperate and soft, muffling the sounds of pleasure that threaten to spill into the night."
                    n "[Valeria80s.c]'s fingers never stop moving, coaxing [Melody80s.c] higher with every stroke."
                    n "She seals their lips together, swallowing every moan, keeping their secret safe in the quiet alley."
                    n "Her soaked lips now provide little resistance. The slick sounds of [Valeria80s.c] fingering her are the only sounds in the alley."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1103.mp3")
                    Valeria80s.c "(whispering) Kiss me..."

                    scene vf438mel52 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    n "Their lips tangle, tongues exploring, as [Valeria80s.c]'s hand slides lower, spreading [Melody80s.c] open with reverent care."
                    n "[Melody80s.c]'s body trembles, her pussy aching and ready, every barrier gone."
                    Melody80s.c "(whispering) Fill me again... deeper, babe... I need you..."

                    scene vf438mel53 with dissolve
                    play sound "audio/sfx/pussy1.ogg" loop
                    n "[Valeria80s.c] teases [Melody80s.c]'s clit with slow, deliberate circles, her fingers slick and sure. She finds the most sensitive spot, holding [Melody80s.c] on the edge."
                    Melody80s.c "Massage my clit... yes... right there..."
                    Melody80s.c "Just... slip it in again... hmmmm... please..."

                    stop sound fadeout 2.0
                    scene vf438mel54 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    n "[Valeria80s.c] pushes her fingers deeper, curling them to stroke [Melody80s.c]'s g-spot with practiced tenderness. [Melody80s.c]'s body tenses, her walls clenching around [Valeria80s.c], so close to release."
                    Melody80s.c "Oh god yes... feel my pussy squeeze you, babe... don't stop..."

                    scene vf438mel55 with dissolve
                    n "[Melody80s.c] reaches up, gently caressing [Valeria80s.c]'s cheek, her eyes shining with love and need."
                    Melody80s.c "(whispering) From the first time I saw you... I felt it."
                    Melody80s.c "(whispering) Something pure... something special..."
                    Melody80s.c "(whispering) When your car broke down... you didn't stop or hesitate. You just kept going all the way here."
                    Melody80s.c "(whispering) Just like that, I want you to finish what you started, right here, right now."
                    Melody80s.c "(whispering) I'm ready for you. I'm all yours."
                    scene vf438mel56 with dissolve
                    play audio "audio/sfx/hlup2.ogg"
                    n "Hearing those words, [Valeria80s.c] slides in a second finger, stretching [Melody80s.c] open, her hand working in perfect rhythm."
                    n "Their mouths meet again, breath mingling, as [Valeria80s.c] brings her closer and closer to the edge."
                    play sound "audio/sfx/fingering.ogg" loop
                    n "[Melody80s.c]'s juices coat [Valeria80s.c]'s hand, her hips rocking helplessly, lost in the pleasure [Valeria80s.c] gives her."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1104.mp3")
                    Valeria80s.c "(whispering) That's it baby... I can feel it coming... let it all out for me..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1105.mp3")
                    Valeria80s.c "(whispering) I've got you... just let it happen... give me everything..."
                    call vvid36 from _call_vvid36_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    stop sound fadeout 2.0

                    scene vf438mel57 with dissolve
                    play sound "audio/sfx/squirt1.ogg"
                    n "An unstoppable wave, from her toes to her head, begins crashing over her."
                    n "Her eyes roll back as the pleasure reaches its peak, an unstoppable wave of ecstasy."
                    Melody80s.c "AHHHHH... I'M COMING!!!"
                    Melody80s.c "...FUUCCKK YYEEESSSS!!!!"
                    call vvid40 from _call_vvid40_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel58 with dissolve
                    play sound "audio/sfx/hug2.ogg"
                    n "Melody wraps her arms around [Valeria80s.c], holding her as tightly as she can."
                    n "Silent tears stream down her cheeks. She buries her face in [Valeria80s.c]'s shoulder, trying to hide her trembling."
                    n "For the first time in so long, someone has made her feel this happy. She doesn't want [Valeria80s.c] to see her cry."

                    scene vf438mel59 with dissolve
                    n "They hold each other tightly, heartbeats pressed together, the world around them utterly still."
                    n "For a moment, the air barely moves. It feels as if they are floating, weightless in each other's arms."
                    n "Neither wants to let go, both lost in the quiet, perfect closeness."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1106.mp3")
                    Valeria80s.c "Are you okay sweetie?"
                    Melody80s.c "I'm okay... just hold me... just another second..."
                    scene vf438mel60 with dissolve
                    n "Averting her face, [Melody80s.c] softly pushes past [Valeria80s.c], silently wiping her eyes."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1107.mp3")
                    Valeria80s.c "[Melody80s.short_name]?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1108.mp3")
                    Valeria80s.c "Are you okay babe? Do you want to go home?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1109.mp3")
                    Valeria80s.c "I'm sorry if I came on too strong..."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1110.mp3")
                    Valeria80s.tc "She's putting on a brave face... but I can see it in her eyes. Something's hurting her. What has she been through all this time?"
                    scene vf438mel62 with hpunch
                    play sound "audio/sfx/vjuh1.ogg"
                    n "[Melody80s.c] takes a deep breath, pulls herself together, and suddenly pushes [Valeria80s.c] back against the wall."
                    Melody80s.c "No, I'm fine. Really."
                    n "She flashes a playful smile, doing her best to hide any trace of emotion."

                    scene vf438mel63 with dissolve
                    Melody80s.c "Now it's your turn."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1111.mp3")
                    Valeria80s.tc "Her smile doesn't reach her eyes. And what did she mean by 'quiet doesn't hit' earlier?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1112.mp3")
                    Valeria80s.tc "Nope, not going to ask her. She's been through enough."
                
                    scene vf438mel64 with dissolve
                    play sound "audio/sfx/fall2.ogg"
                    play audio "audio/sfx/ahhh10.ogg"
                    n "In a sudden burst of wild energy, [Melody80s.c] quickly strips [Valeria80s.c] and lays her down."
                    n "Without hesitation, she spreads [Valeria80s.c]'s legs and presses her mouth hungrily to her pussy."
                    Valeria80s.c "Aaaahhhh!!!..." #NO VOICE
                    $ voice("<volume 1.32>audio/voice/v024/val/v1114.mp3")
                    Valeria80s.c "Yes!! Don't stop... it's all yours!!..."

                    scene vf438mel65 with dissolve
                    play sound "audio/sfx/pussy1.ogg" loop
                    n "The insane pleasure between her legs instantly fogging her brain."
                    n "Her only thoughts focused on the sensation of [Melody80s.c]'s tongue rapidly flicking her engorged clit."
                    call vvid42 from _call_vvid42_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    stop sound fadeout 2.0

                    scene vf438mel66 with dissolve
                    $ Melody80s.unlock_kink(_("ORALJOB"), notify=False)
                    $ Valeria80s.unlock_kink(_("ORALJOB"), notify=False)
                    $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "Overwhelmed by pleasure, [Valeria80s.short_name] grabs the back of [Melody80s.c]'s head, pulling her deeper between her thighs."
                    n "[Melody80s.c]'s tongue works eagerly, exploring every inch, her lips and mouth worshipping [Valeria80s.c] with hungry devotion."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1115.mp3")
                    Valeria80s.c "Stick your tongue out... for me..."
                    Valeria80s.c "Please... right there... Ahhhhhh... just... like that..." #NO VOICE
                    call vvid38 from _call_vvid38_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    stop sound fadeout 2.20

                    scene vf438mel67 with dissolve
                    play sound "audio/sfx/SWFSuck76.ogg"
                    n "[Melody80s.c] plunges her tongue deep inside [Valeria80s.short_name], then wraps her lips around her clit, sucking and flicking with wild, hungry abandon."
                    n "[Valeria80s.c]'s hips buck helplessly, her hands tangled in [Melody80s.c]'s hair as waves of pleasure crash through her."
                    Valeria80s.c "...RIGHT THERE!!!... Ahhhhhh!!!" #NO VOICE
                    Valeria80s.c "I'm... gonna... cum!!!... YYEESSSS!!!" #NO VOICE

                    scene vf438mel68 with dissolve
                    n "As the waves of pleasure fade, [Valeria80s.c] gently strokes [Melody80s.c]'s hair, her breath still shaky."
                    n "But instead of basking in her own ecstasy, she looks down at [Melody80s.c], concern flickering in her eyes."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1119.mp3")
                    Valeria80s.c "Hey... are you okay? I didn't hurt you, did I?"

                    scene vf438mel69 with dissolve
                    n "[Melody80s.c] looks up, her lips glistening, and grins."
                    Melody80s.c "Are you kidding? I'm amazing. And so are you."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1120.mp3")
                    Valeria80s.tc "Such a sweet liar. I can see it in your eyes... but I don't blame you."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1121.mp3")
                    Valeria80s.tc "All this happiness... it must have stirred up something painful."
                    Melody80s.c "(smiling) Mmm... you taste even better than I imagined."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1122.mp3")
                    Valeria80s.c "(breathlessly) Oh my god, [Melody80s.short_name]..."
                    Melody80s.c "Ready for round two? Because I'm just getting started with you."
                    scene vf438mel70 with dissolve
                    n "With a playful, loving smile, [Melody80s.c] slides up and climbs on top of [Valeria80s.c], straddling her hips and looking down into her eyes with warmth and affection."

                    scene vf438mel71 with dissolve
                    $ Melody80s.unlock_kink(_("SPIT PLAY"), notify=False)
                    $ Valeria80s.unlock_kink(_("SPIT PLAY"), notify=False)
                    $ renpy.notify(_("Profiles Updated (2): {} & {}" ).format(Melody80s.c.name, Valeria80s.c.name))
                    n "[Melody80s.c] gently cradles [Valeria80s.c]'s head in her hands, her fingers threading softly through her hair."
                    n "[Valeria80s.c] surrenders herself completely, melting into [Melody80s.c]'s touch, trusting her with every part of her body and heart."
                    Melody80s.c "I have something special for you..."
                    Melody80s.c "Something a little naughty. Do you trust me?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1123.mp3")
                    Valeria80s.c "(smiling) With my life, babe."
                    Melody80s.c "(playfully) Good girl. Now open wide for me..."
                    n "Looking deep into her eyes, [Valeria80s.c] obediently parts her lips."
                    scene vf438mel72 with dissolve
                    n "A slow, sensual hush falls over them as [Melody80s.c] leans in, her lips glistening with a playful promise."
                    n "The air between them is thick with anticipation, every heartbeat echoing the wild, breathless energy of their love."
                    play sound "audio/sfx/SWFSlosh26.ogg"
                    n "Gathering the sweet mixture of the remnants of [Valeria80s.c] cum and her own saliva in her, she sensually drools the love concoction over her bottom lip."
                    scene vf438mel73 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    n "[Melody80s.c] grins at [Valeria80s.c], her eyes sparkling as she lets a drop of their mixed sweetness hang from her tongue."
                    n "She leans in close, letting it fall onto [Valeria80s.c]'s lips, both of them giggling a little at how intimate and silly it feels."
                    n "The taste makes [Valeria80s.short_name] shiver, but it's the way [Melody80s.c] looks at her, so open and loving, that really makes her heart race."

                    call vvid35 from _call_vvid35_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel74 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    n "Their lips crash together in a wild, hungry kiss, soft at first, then deepening with every heartbeat."
                    n "Tongues tangle, breaths mingle, and the world blurs around them as they lose themselves in each other."
                    n "Saliva glistens between their mouths, passion spilling over as hands roam and bodies press close, desperate for more."
                    Melody80s.c "(whispering) Good girl... hold it in there..."

                    scene vf438mel75 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    n "Gently caressing her head with one hand, she slowly pushes two fingers into [Valeria80s.c]'s mouth."
                    n "Offering no resistance, [Valeria80s.c] begins suckling the digits now teasing the back of her throat."
                    n "A small gag is more than enough to fill her mouth with fresh saliva..."
                    call vvid39 from _call_vvid39_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel76 with dissolve
                    n "[Melody80s.c] slowly pulls her fingers from [Valeria80s.c]'s mouth and gives her a sweet, playful smile."
                    Melody80s.c "So sexy..."
                    Melody80s.c "You're so beautiful."
                    Melody80s.c "Stay just like that baby... not finished with you yet."

                    scene vf438mel77 with dissolve
                    n "Rolling off of her, [Melody80s.c] slides [Valeria80s.c]'s legs wide open, once again exposing her glistening labia and clit."
                    Melody80s.c "(whispering in her ear) Let me rub our juices all over that delicious pussy baby."
                    Melody80s.c "Feels good doesn't it?"
                    $ voice("<volume 1.32>audio/voice/v024/val/v1124.mp3")
                    Valeria80s.c "Hmmm... so good... don't stop..."
                    call vvid63 from _call_vvid63_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene vf438mel78 with dissolve
                    play sound "audio/sfx/insert.ogg"
                    Melody80s.c "I'm not stopping till you cum again for me..."
                    Melody80s.c "Can you cum again babe? Cum again for me?"

                    scene vf438mel79 with dissolve
                    play sound "audio/sfx/breath.ogg"
                    Valeria80s.c "(panting)... yes... keep going... never stop..."  #NO VOICE
                    Melody80s.c "Hmmmm That's my girl. I can feel that little kitty getting tighter and tighter."
                    Melody80s.c "Squeeze my fingers with that pussy... squeeze them baby..."
                    Valeria80s.c "(moaning) [Melody80s.short_name]... I'm yours... all yours..."  #NO VOICE
                    Melody80s.c "(whispering) That's right, baby. You belong to me now."

                    scene vf438mel80 with dissolve
                    play sound "audio/sfx/pussy1.ogg" loop
                    n "Her fingers now like an engine's piston, fuck [Valeria80s.c]'s pussy at a fevered pace."
                    n "The rapid, yet gentle strokes coaxing the cum from her body."
                    Melody80s.c "...almost... there... do it for me babe... give me that sweet release again..."
                    stop sound fadeout 2.0
                    scene vf438mel81 with dissolve
                    play sound "audio/sfx/kiss3.ogg"
                    n "With [Melody80s.c]'s whispered words already pushing her to the edge, the now familiar taste of her mouth and tongue prove too much to handle."
                    stop sound fadeout 2.0
                    call vvid34 from _call_vvid34_2
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    stop sound fadeout 2.0
                    scene vf438mel82 with dissolve
                    play sound "audio/sfx/squirt1.ogg"
                    Valeria80s.c "FUUUCCKKK MEEEEEE!!!!!"  #NO VOICE
                    n "Her cum coats her thighs and [Melody80s.short_name]'s hand and forearm. The remainder creates a small puddle on the ground beneath them."

                    scene vf438mel83 with dissolve
                    n "Rolling over, both girls quietly embrace each other. Once again, their touch, not their words were the only thing necessary."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1128.mp3")
                    Valeria80s.c "(whispering) I could stay like this forever."
                    Melody80s.c "(whispering) Me too babe... me too."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1129.mp3")
                    Valeria80s.tc "My hero."
                    scene vf438mel84 with dissolve
                    play sound "audio/sfx/grab1.ogg"
                    n "After a few quiet minutes in each other's arms, they both regain their composure and start gathering their clothes."
                    Melody80s.c "Come on sweetie... let's get outta here."
                    $ voice("<volume 1.32>audio/voice/v024/val/v1130.mp3")
                    Valeria80s.c "(smiling) Where to next, partner?"
                    Melody80s.c "Anywhere. As long as I'm with you."
    return