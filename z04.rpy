init python:
    renpy.music.register_channel("background", "sfx", loop=False)
    renpy.music.set_volume(0.7, channel="background")
default chocolate_choice = None

label z04:
    play music "audio/music/Demon Sound - Leaves on Our Skin V2.ogg" fadein 2.0
    call screen transition_screen(_("MORNING WOOD SUNRISE - EARLY AFTERNOON")) with dissolve

    scene r1 with dissolve
    play sound "audio/sfx/wind2.ogg" channel "background" loop fadein 2.0
    n "After helping out with the breakfast rush, [Zoey.c] finishes her shift at the restaurant and makes her way over to [Rachel.c]'s."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1.mp3")
    Zoey.tc "It's so beautiful out. I can't be a lazy slug today."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z2.mp3")
    Zoey.tc "Hope [Rachel.short_name]'s around and not busy for once."

    scene r2 with dissolve
    play sound "audio/sfx/footsteps2.ogg"
    n "Following the worn path of Morning Wood Trail, [Zoey.c] moves past half-collapsed trailers and piles of junk scattered under the trees. The smell of rust and old rain hangs in the air."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z3.mp3")
    Zoey.tc "Oh [Rachel.short_name], this place is a total disaster!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z4.mp3")
    Zoey.tc "Why would you want to stay here?"
    stop sound fadeout 2.0
    scene r3 with dissolve
    n "Stopping in front of [Rachel.c]'s trailer, [Zoey.c] takes a moment to look it over."
    n "The metal walls are dented and sun-faded, surrounded by tall weeds and scattered tools."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z5.mp3")
    Zoey.tc "Home sweet home, huh?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z6.mp3")
    Zoey.tc "Guess it suits her... messy, stubborn, and somehow still kinda cute."

    scene r4 with dissolve
    play sound "audio/sfx/knock.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z7.mp3")
    Zoey.c "[Rachel.short_name!u]!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z8.mp3")
    Zoey.c "HEY! YOU HOME?! IT'S [Zoey.c!u]!!"
    n "Only the rustle of leaves answers her. The trailer seems eerily quiet."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z9.mp3")
    Zoey.c "[Rachel.short_name!u]!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z10.mp3")
    Zoey.tc "Huh... that's weird. She said she'd be around today."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z11.mp3")
    Zoey.tc "Maybe she stepped out for a bit?"

    scene r5 with dissolve
    n "[Zoey.c] walks up to the window next to the trailer door and peeks inside, only to see it's empty."
    n "The keys weren't on the old car seats as usual."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z12.mp3")
    Zoey.tc "She must be inside taking a nap. I'm sure she won't mind me waking her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z13.mp3")
    Zoey.tc "I didn't come all this way for nothing."
    n "Still calling out, she bangs on the glass."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z14.mp3")
    Zoey.c "[Rachel.short_name!u]!! IT'S ME! WAKE UP SLEEPYHEAD!!"

    scene r6 with dissolve
    n "[Zoey.c] glances at the adjacent window, but the curtains are tightly drawn. No sign of movement or sound comes from inside."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z15.mp3")
    Zoey.tc "Hmm... where could this girl be?"
    call screen transition_screen(_("AFTER WALKING FOR A COUPLE OF MINUTES.")) with dissolve

    scene r7 with dissolve
    play sound "audio/sfx/wind1.ogg" channel "background" loop fadein 2.0
    play sound "audio/sfx/footsteps3.ogg"
    n "[Zoey.c] makes her way along the path, stepping over twisted roots and fallen leaves. Sunlight filters through the canopy, dappled patterns dancing across the ground."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z16.mp3")
    Zoey.tc "The place is quiet... too quiet, maybe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z17.mp3")
    Zoey.tc "Still, it's kinda nice. Gives me time to think... about her, and everything else."
    n "She hums softly to herself, letting the rustle of leaves fill the silence."
    stop sound fadeout 2.0
    scene r8 with dissolve
    n "With the wind at her back and a spring in her step, [Zoey.c] makes her way back to the Morning Wood trail." 
    n "Looking at the rough hand painted sign, she can't help but smirk at the child-like handwriting."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z18.mp3")
    Zoey.tc "Oh [Rachel.short_name], only you would be crazy enough to call a scrapyard home! hehe"
    n "Giggling to herself, her thoughts are interrupted by a loud cracking sound coming from Hardwood Rise."

    scene r9 with dissolve
    n "Unsure of what to expect, she silently makes her way closer to the sound."
    n "Through the late morning sunlight, a shadowy figure swings an axe. Pressing herself against the nearest tree, [Zoey.c] leans forward just enough to make out the silhouette."

    scene r10 with dissolve
    Rachel.tc "Holy fucking hell."
    Rachel.tc "Hotter than the devil's ass crack out here today."
    Rachel.tc "I'm gonna melt if I stay in this sun much longer..."

    scene r11 with dissolve
    n "In a display of raw strength, [Rachel.c] heaves another massive chunk of wood onto the block."
    Rachel.tc "Do it now, or freeze my ass off this winter. Simple as that."

    scene r12 with dissolve
    n "With one fluid, powerful motion, she lifts the hefty axe over her head."
    n "Every movement precise, each swing focused and controlled."
    scene r13 with dissolve
    play sound "audio/sfx/wood1.ogg"
    n "With precision and power, the silver head of the axe easily drives through the chunk of wood."
    n "Her perfect strike splitting it to pieces."
    Rachel.tc "Only 500 more to go. Fuck."
    stop sound fadeout 2.0
    scene r14 with dissolve
    n "With mischief in her mind and a grin on her face, [Zoey.c] creeps silently toward [Rachel.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z19.mp3")
    Zoey.tc "Activate ninja mode."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z20.mp3")
    Zoey.tc "Hehe. Got you now, bitch."

    scene r15 with dissolve
    n "Unknown to [Zoey.c], [Rachel.c] is fully aware of someone sneaking up from behind."
    n "She relaxes her grip on the axe, shoulders tensing as she listens to each soft footstep drawing closer."
    Rachel.tc "Three..."

    scene r16 with dissolve
    Rachel.tc "Two..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z21.mp3")
    Zoey.tc "Almost there... just a few more steps and-"

    scene r17 with hpunch
    play sound "audio/sfx/damage5.ogg"
    Rachel.tc "ONE!!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z22.mp3")
    Zoey.tc "Oww! Wha... why...?"

    scene r18 with dissolve
    play sound "audio/sfx/fall2.ogg"
    n "Instantly pivoting, she slams her opponent to the ground in the blink of an eye..."
    n "The axe in her right hand ready to deliver the unlucky fool to eternal darkness."

    scene r19 with dissolve
    n "Adrenaline clouds her vision as she stares down at [Zoey.c]'s bloodied face."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z23.mp3")
    Zoey.c "(whimpering) [Rachel.short_name]?"

    scene r20 with dissolve
    n "Slowly losing focus, she begins to black out."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z24.mp3")
    Zoey.c "(whimpering) ...it's... me."

    scene r21 with dissolve
    Rachel.c "[Zoey.short_name]?!?!"

    scene r22 with dissolve
    play sound "audio/sfx/drop1.ogg"
    Rachel.c "[Zoey.c!u]!!"

    scene r23 with dissolve
    Rachel.c "No, no, no..."
    Rachel.c "It's me babe."
    Rachel.c "It's me. I'm so sorry. It's me."

    scene r24 with dissolve
    play sound "audio/sfx/kiss5.ogg"
    n "She keeps apologizing while softly covering her face with kisses, her heart broken by what she's done." 
    Rachel.c "I'm so sorry, [Zoey.short_name]. It was an accident."
    Rachel.c "It was just instinct. I'm so sorry."
    stop sound fadeout 2.0
    scene r25 with dissolve
    n "Finally managing to sit up as the dizziness fades, [Zoey.c] groans and wipes at the blood trickling from her nose."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z25.mp3")
    Zoey.c "{i}(groaning){/i} Jesus, [Rachel.short_name]... you could've just said you weren't in the mood to hang out..."

    scene r26 with dissolve
    Rachel.c "I honestly didn't know it was you, babe."
    Rachel.c "You just surprised me, that's all."
    Rachel.c "You know I love seeing you."
    Rachel.c "Wait hold on, I've got a medkit in my backpack. Let me grab it."
    scene r27 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z26.mp3")
    Zoey.c "See me, or break my nose? Right now, I'm not too sure."

    scene r28 with dissolve
    play sound "audio/sfx/search1.ogg"
    Rachel.tc "Damn it... I didn't mean to hit her that hard."
    Rachel.tc "Nice job, genius. Real smooth way to greet your girl."
    Rachel.c "(whispers) I didn't mean to. It just happened."

    scene r29 with dissolve
    Rachel.c "Babe?"
    Rachel.c "You know I'd never hurt you right? It was an accident."

    scene r30 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z27.mp3")
    Zoey.c "Yeah, I know, [Rachel.short_name]."
    Rachel.c "I'll make it up to you. Swear on my damn boots."
    n 'Searching through her bottomless bag, her face lights up with a grin.'
    stop sound fadeout 2.0
    scene r31 with dissolve
    play sound "audio/sfx/vjuh3.ogg"
    Rachel.c "Yes! Finally found it!"
    Rachel.c "I'll fix you right up baby"

    scene r32 with dissolve
    Rachel.tc "I need to talk to her about Harmony... but now's not the right time... Fuck, I'm such an idiot."
    scene r33 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    Rachel.c "Now come here."
    Rachel.c "Let mamma take care of the rest of that blood."

    scene r34 with dissolve
    Rachel.c "This is going to sting a little bit."
    Rachel.c "Bite your lip if you have to. Won't take long."

    scene r35 with dissolve
    play sound "audio/sfx/rub1.ogg"
    n "[Zoey.c] simply stares at her as [Rachel.c] wipes away the last of the dried blood."
    n "Her mind is in turmoil as she battles the feelings brewing inside her."
    n "Part of her can't deny the pull she feels toward [Rachel.c]."
    n "But another part knows she'll never be able to change her."
    n "And maybe... she doesn't even want to."

    scene r36 with dissolve
    Rachel.c "There you go... good as new. Still the prettiest damn thing I've ever seen."
    Rachel.c "You know I'd do anything to keep you safe, right?"
    Rachel.c "I mean it, [Zoey.short_name]. I don't ever wanna lose you... not to this world, not to anyone."

    scene r37 with dissolve
    n "With a silent nod, [Zoey.c] grabs [Rachel.c]'s outstretched hand."
    Rachel.c "Let's get you up on your feet."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z28.mp3")
    Zoey.tc "Even after punching me in the face... she still makes my heart skip."

    scene r38 with dissolve
    Rachel.c "Since you went and scared the hell outta me, you're helpin' me finish this pile."
    Rachel.c "Wood ain't gonna chop itself, and I'd rather keep warm with you than freeze my ass off this winter."
    Rachel.c "We'll deal with the rest later."
    Rachel.c "But before we head back, there's a place I wanna stop by. Got somethin' to show you... and yeah, we need to talk. Just trust me, alright?"
    scene r39 with dissolve
    play sound "audio/sfx/search1.ogg"
    Rachel.c "Let me get changed and we'll hit the road."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z29.mp3")
    Zoey.c "Changed? Please tell me that means a clean shirt, not your murder flannel again."
    Rachel.c "Ha! You love that damn shirt. Smells like me, don't it?"
    stop sound fadeout 2.0
    scene r40 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z30.mp3")
    Zoey.c "If anything, [Rachel.short_name], I deserve a medal... or at least a free pass for you smashing my face."
    Rachel.c "Pfft, I barely grazed you. You're tougher than you look, sweetheart."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z31.mp3")
    Zoey.c "Flattery won't save you this time ma'am."

    scene r41 with dissolve
    Rachel.c "Alright, I'm ready. You up for an adventure? Just the two of us, conquering nature like a couple of badasses?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z32.mp3")
    Zoey.c "If by 'adventure' you mean watching you trip over roots again, then hell yeah, I'm in."
    Rachel.c "One time, [Zoey.c]. One damn time."

    scene r42 with dissolve
    Rachel.c "We'll go this way. Watch your step, though, spiders love this trail."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z33.mp3")
    Zoey.c "Spiders, huh? Cute. I think I should be more scared of you."
    Rachel.c "You should be. I bite harder."
    scene r43a with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z34.mp3")
    Zoey.c "Careful, I might start liking that."

    scene r43 with dissolve
    play sound "audio/sfx/slap1.ogg"
    Rachel.c "Oh please... I know you already do"

    scene r44 with dissolve
    n "Following the narrow trail, the girls soon stumble upon a smaller, half-forgotten path."
    n "Vines twist across the way like nature's own barricade, forcing them to slow down as they push through the thick brush side by side."
    n "Their laughter fades into soft grunts and sighs, the sound of leaves and snapping twigs filling the quiet woods."

    scene r45 with dissolve
    n "The deeper they go, the more the forest changes - the air thickens, the ground softens, and the scent of damp earth rises around them."
    n "The trees begin to bow and twist until the trail vanishes completely, swallowed by swamp and fading light."
    n "Breathless and muddy, the girls finally stop, their silence broken only by the distant hum of frogs and the rhythm of their own hearts."

    scene r46 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z35.mp3")
    Zoey.c "Um, [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z36.mp3")
    Zoey.c "Any idea where we're going?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z37.mp3")
    Zoey.c "Because right now there's literally a wall of trees in front of us, and your secret path has vanished."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z38.mp3")
    Zoey.c "And this humidity? It's turning me into a puddle!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z39.mp3")
    Zoey.c "If I wanted a workout this bad, I would've just hit the gym!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z40.mp3")
    Zoey.c "Seriously though, are we even going the right way, or are you just taking me on a nature tour of misery?"
    scene r47 with dissolve
    Rachel.c "Of COURSE I know where I'm going."
    Rachel.c "You need to trust me, babe. I've been through here a million times."
    Rachel.tc "She's being dramatic, but I can't blame her. It's a swamp... and I kinda love that she worries."

    scene r48 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z41.mp3")
    Zoey.c "Of course I trust you, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z42.mp3")
    Zoey.c "In case you haven't noticed though, the sun's going down, we're up to our tits in a steamy swamp, and realistically..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z43.mp3")
    Zoey.c "I'm pretty sure we're lost."

    scene r49 with dissolve
    n "Not waiting for a reply, [Zoey.c] turns and begins walking away."
    play sound "audio/sfx/footsteps3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z44.mp3")
    Zoey.c "Sorry, [Rachel.short_name]. I know you had the best intentions, but I'm getting out of here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z45.mp3")
    Zoey.c "Unless you want to sleep with the snakes, bugs, and whatever other bog monsters are out here, I suggest you come with me."
    Rachel.tc "You're impossible. But I'm not letting my troublemaker wander off alone."
    stop sound fadeout 2.0
    stop music fadeout 2.0
    scene r50 with dissolve
    play music "audio/music/Demon Sound - My Heart Lies (acoustic).ogg" fadein 2.0
    n "Reaching out for her, [Rachel.c] gently grabs [Zoey.c]'s hand and arm."
    n "Her mood suddenly darkens in the evening's fading light."
    Rachel.c "{i}(whispering){/i} Wait. Please."
  
    scene r51 with dissolve 
    n "Unable to look her in the eyes, [Rachel.c] continues, her voice tight with memories."
    Rachel.c "I'm going to tell you something. It's... something I never talk about."
    Rachel.c "As a kid, my folks would take me on weekend car rides a few miles away from where we are now."
    Rachel.c "Growing up, I ALWAYS loved cars. I used to tell Dad that I wanted to be a race car driver when I grew up."
    Rachel.c "He'd chuckle but would always let me sit up front in the car... let me pretend I was driving." 
    scene r52 with dissolve
    n "Trying to gather herself, she turns her back to [Zoey.c], voice trembling."
    Rachel.c "One day, mom wakes me up in the middle of the night and says we're going on a road trip. I was so excited."
    Rachel.c "As we drove through a winding section of the road, I jumped onto Dad's lap in the driver's seat."
    Rachel.c "{i}(whispering){/i} I just wanted to drive again." 
    Rachel.c "He wasn't ready for me to jump and he... he lost control of the car."
    Rachel.c "Everything seemed to move in slow motion."
    Rachel.c "I remember that even as we started to roll, Dad grabbed me and held me tightly against his body."
    Rachel.c "I guess to shield me from what he knew was coming."

    scene r53 with dissolve
    n "Wrapping her arms around her best friend, [Zoey.c] tries to comfort her, feeling the weight of [Rachel.c]'s memories pressing against them both."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z46.mp3")
    Zoey.c "Oh my god, [Rachel.short_name]. I had no idea."
    Rachel.c "We were spinning over and over for what seemed like hours, until we finally stopped."
    Rachel.c "There was broken glass and metal everywhere."
    Rachel.c "But it was the blood. The blood is what I'll always remember."
    Rachel.c "There was so much of it."
    Rachel.c "The worst was the smell, [Zoey.short_name]. I'll never forget the smell of the blood."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z47.mp3")
    Zoey.tc "I... I can almost feel it too. I have to stay here with her. I won't let her be alone."
    
    scene r54 with dissolve
    n "For a long moment, neither of them speaks. Only the sounds of the swamp and [Rachel.c]'s unsteady breathing fills the silence."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z48.mp3")
    Zoey.c "{i}(softly){/i} I'm so sorry, [Rachel.short_name]. It must be so hard to talk about it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z49.mp3")
    Zoey.c "You don't have to keep going, okay? Just breathe. I'm here now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z50.mp3")
    Zoey.c "Is there anything I can do for you?"
    n "[Rachel.c] doesn't pull away this time. Her forehead rests against [Zoey.c]'s, eyes glistening in the dim light."
    Rachel.c "(quietly) Just... don't leave me, [Zoey.short_name]."
    Rachel.c "You're all I have left."
    Rachel.c "I can't lose you like I've lost everyone else in my life."
    n "Their breath mingles, shallow, trembling, as if the world itself had gone still to listen."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z51.mp3")
    Zoey.c "{i}(whispering){/i} Shh... it's okay."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z52.mp3")
    Zoey.c "I'm right here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z53.mp3")
    Zoey.c "And I'm not going anywhere, you hear me?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z54.mp3")
    Zoey.c "I'll always be here for you."
    Rachel.c "When you snuck up on me earlier..."
    Rachel.c "{i}(sniff){/i} When I elbowed you like that..."
    Rachel.c "All I could think was 'You've done it again. You always hurt those who love you.'"

    scene r56 with dissolve
    play sound "audio/sfx/kiss3.ogg"
    n "The silence between them feels heavier than words could ever be."
    n "After everything they've shared, the pain, the memories, the fear of being alone, there's nothing left to hide."
    n "When [Zoey.c] meets [Rachel.c]'s eyes, she sees the same ache reflected back at her."
    n "No need for permission, no hesitation, just two hearts finding steady ground again."
    n "Their lips meet, soft and certain, carrying all the warmth their voices couldn't express."
    n "It isn't a first kiss, or even a sudden one, it's the kind that happens when words run out."
    n "Familiar. Needed. Real."
    stop sound fadeout 2.0
    stop music fadeout 2.0
    scene r57 with dissolve
    play music "audio/music/Demon Sound - Leaves on Our Skin V4.ogg" fadein 2.0
    n "After a few seconds, [Rachel.c] slowly pulls back, her breath still warm against [Zoey.c]'s lips."
    n "A faint smile tugs at the corner of her mouth before she looks away, pretending to focus on the path ahead."
    Rachel.c "Alright, come on, girlie. Let's keep moving before it gets dark."
    Rachel.c "{i}(grinning){/i} Or before I get any more ideas..."
    n "[Zoey.c] lets out a short laugh, brushing her hair back as she follows close behind, cheeks still flushed, heart still racing."

    scene r58 with dissolve
    Rachel.c "Careful now, babe. Keep your balance, the last thing we need is you face-first in the mud."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z54a.mp3")
    Zoey.c "I got it, I got it. Whoa!"

    scene r59 with vpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z55.mp3")
    Zoey.c "Okay, maybe not...!"
    Rachel.c "Shit, [Zoey.c]!"
    Rachel.c "Got you! Damn, girl, you trying to give me a heart attack?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z56.mp3")
    Zoey.c "Guess I just like falling for you."
    Rachel.c "Cute. But next time, try doing it somewhere less deadly."

    scene r60 with dissolve
    Rachel.c "I always knew you were a bit clumsy! hehe"
    Rachel.c "Stay close babe."
    stop sound channel "background" fadeout 2.0

    scene r61 with dissolve
    play sound "audio/sfx/wind3.ogg" channel "background" loop fadein 2.0
    n "After a couple more hours walking and few more close calls, [Rachel.c] points to a small grassy clearing a few feet away."
    Rachel.c "Over there. Finally. We're here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z57.mp3")
    Zoey.c "Here? Where's here [Rachel.short_name]?"
    Rachel.c "Our camp silly! We can't walk all night now, can we?"
    Rachel.c "Besides, who knows what kind of dangers are lurking around here."

    scene r62 with dissolve
    Rachel.c "Ta Da! Your palace awaits you my queen!"

    scene r63 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z58.mp3")
    Zoey.c "Wow... How did you know this was here?"
    Rachel.c "How did I know? It's mine babe. I've been hiking through here for the last couple of weeks. Figured it was just smarter to leave it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z59.mp3")
    Zoey.c "Okay, I'm officially impressed. Honestly, you never fail to surprise me [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z60.mp3")
    Zoey.c "I'm dead tired, but... not gonna lie, it actually looks pretty cozy."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z61.mp3")
    Zoey.c "Guess spending the night won't be so bad if this is our little hideout."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z62.mp3")
    Zoey.c "Now, food. I'm starving. Maybe some berries?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z63.mp3")
    Zoey.c "Or leaves? moss? Seriously, are we eating moss now?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z64.mp3")
    Zoey.tc "God, I hope [Rachel.c] has something better planned than just leaves..."

    scene r64 with dissolve
    play sound "audio/sfx/search1.ogg"
    Rachel.c "Oh, [Zoey.c]! What am I going to do with you?"  
    Rachel.c "You can eat all the moss and leaves you like."  
    Rachel.c "Just make sure you take off your shorts, 'cause you'll be shitting until sunrise!"
    stop sound fadeout 2.0
    scene r65 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    Rachel.c "No leaves or moss for us, [Zoey.short_name]!"
    n "She suddenly stands tall, holding up two chocolate bars like a prize, grinning from ear to ear."
    Rachel.c "Ta-daa! Only the best for my girl!"

    scene r66 with dissolve
    n "Continuing her light-hearted sales pitch, [Zoey.c] simply listens and smiles."
    Rachel.c "In my right hand we have the delectable 'Red Rocket'."
    Rachel.c "A delicious and nutritious raisin and chocolate medley, sure to satisfy any hunger."
    Rachel.c "In my left hand, we have the good old reliable 'Chocolate Dream' bar."
    Rachel.c "A smooth combination of chocolate and mousse on a light wafer bed."

    scene r67choice with dissolve
    n "Watching [Rachel.c]'s amusing efforts to make the best of a bad situation, the emptiness of her stomach battles the adoration she feels in her heart."
    menu:
        "Chocolate Dream":
            $ chocolate_choice = "chocolate_dream"
            $ Zoey.add_item("chocolatedream")
            scene r68brown1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z65.mp3")
            Zoey.c "I'm absolutely starving!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z66.mp3")
            Zoey.c "Raisins and chocolate together?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z67.mp3")
            Zoey.c "Even as hungry as I am, that's just nasty."
            scene r68brown2 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z68.mp3")
            Zoey.c "I'll take the 'Chocolate Dream' please!"
        "Red Rocket":
            $ chocolate_choice = "red_rocket"
            $ Zoey.add_item("redrocket")
            scene r68red1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z69.mp3")
            Zoey.c "I'm so hungry I could pass out!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z66.mp3")
            Zoey.c "Raisins and chocolate together?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z71.mp3")
            Zoey.c "Has there ever been a better food combination in history?"

            scene r68red2 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z72.mp3")
            Zoey.c "Hand it over babe."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z73.mp3")
            Zoey.c "I'm starving!"
        "[Rachel.c] ({color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            $ chocolate_choice = None
            $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, 1)])
            scene r68rachel1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z74.mp3")
            Zoey.c "Even though I'm absolutely starving, [Rachel.short_name]..."

            scene r68rachel3 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z75.mp3")
            Zoey.c "You forgot to mention the third option."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z76.mp3")
            Zoey.c "The one that's been looking at me with those lips for the past minutes."

            scene r68rachel2 with dissolve
            n "[Zoey.c] takes a slow step forward, her voice soft but heavy with intent."
            n "Her hands find [Rachel.c]'s face. Warm, comforting... real."
            n "Their breath mingles for a heartbeat before [Zoey.c] finally leans in, kissing her, slow at first, then deeper, needier."

            scene r68rachel4 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            n "[Rachel.c] exhales against her mouth, one hand instinctively gripping [Zoey.c]'s waist, pulling her closer."
            n "The chocolate in her other hand melts slightly, forgotten."

            scene r68rachel5 with dissolve
            n "When they finally part, [Rachel.c] lets out a shaky laugh, her forehead still resting against [Zoey.c]'s."
            Rachel.c "So... not only are you hungry, you're {b}really{/b} damn thirsty too."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z77.mp3")
            Zoey.c "Heh... guess I just wanted dessert first, babe."

    scene r73 with dissolve
    Rachel.c "As nice as this little break is, unless you wanna freeze your cute ass off tonight, we better get a fire going."
    Rachel.c "See if you can find some dry sticks and rocks around here. Pretty sure I saw a pile past those trees."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z78.mp3")
    Zoey.c "Got it. I'll go full survival mode. Wish me luck, [Rachel.short_name]."

    scene r74full with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z79.mp3")
    Zoey.tc "Alright, sticks and rocks... how hard can it be?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z80.mp3")
    Zoey.tc "If I come back with a snake instead, I'm blaming her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z81.mp3")
    Zoey.c "Well, no snakes. Just a bunch of rocks."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z82.mp3")
    Zoey.c "Could probably grab a few more though... y'know, so we don't end up roasting marshmallows over mud."

    scene r75 with dissolve
    n "[Zoey.c] keeps collecting rocks, mumbling to herself as she wanders further from camp completely unaware she's entering someone else's dinner zone."
    stop music fadeout 2.0
    scene r76 with dissolve
    play music "audio/music/comedy5.ogg" fadein 2.0
    play sound "audio/sfx/crocodile1.ogg"
    n "Too focused on finding the perfect stone, she doesn't notice the massive, scaly shape slowly slinking through the murky water behind her."

    scene r77 with dissolve
    n "The crocodile locks eyes on its target and by the looks of it, the creature clearly has a favorite cut of meat."

    scene r78 with dissolve
    n "The swamp falls dead silent, as if every living thing decided to watch what's about to go down."
    n "Sensing something off, [Zoey.c] straightens up slowly."

    scene r79 with vpunch
    play sound "audio/sfx/damage.ogg"
    n "A split second later... SNAP!"
    n "The crocodile's jaws clamp down, teeth sinking right into the waistband of her shorts, ripping them clean off as she yelps in shock."

    scene r80 with dissolve
    play sound "audio/sfx/crocodile1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z83.mp3")
    Zoey.c "What the fuck?! AHHH! [Rachel.short_name!u]!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z84.mp3")
    Zoey.c "HELP!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z85.mp3")
    Zoey.c "Oh my god!! IT'S A FUCKING DINOSAUR!!"

    scene r81 with dissolve
    n "Springing to her feet with speed she never thought possible, [Zoey.c] bolts through the swamp, her screams echoing through the trees."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z86.mp3")
    Zoey.c "[Rachel.short_name!u]!!"

    scene r82 with vpunch
    play sound "audio/sfx/fall2.ogg"
    n "Her feet catch in the thick mud, sending her tumbling forward."
    n "Her fall finally tears the shredded shorts free, leaving her scrambling in a mix of panic, mud, and disbelief."

    scene r82a with dissolve
    play sound "audio/sfx/run.ogg"
    Rachel.tc "*sigh* What now? Can't leave that girl alone for 2 seconds, I swear."
    stop sound fadeout 2.0
    scene r83 with dissolve
    n "Hearing the commotion and panicked screams, [Rachel.c] rushes over."
    n "She spots the crocodile just a few feet from [Zoey.c], closing in fast, and jumps into action."
    Rachel.c "HEY!! HANDBAG!! OVER HERE YOU NASTY FUCK!!"

    scene r84 with dissolve
    play sound "audio/sfx/crocodile1.ogg"
    n "The crocodile stops and glares at [Rachel.c], as if mocking her, [Zoey.c]'s shredded shorts dangling from its jaws."

    if chocolate_choice == "red_rocket":
        scene r85a with dissolve
        play sound "audio/sfx/damage.ogg"
        n "Left with no other choice, [Rachel.c] strikes the croc on the snout with the remaining piece of the 'Red Rocket' bar."
    else:
        scene r85 with dissolve
        play sound "audio/sfx/damage.ogg"
        n "Left with no other choice, [Rachel.c] strikes the croc on the snout with the remaining piece of the 'Chocolate Dream' bar."

    scene r86 with dissolve
    n "Startled by the impact and [Rachel.c]'s surprising aggression, the croc breaks off its pursuit and flees deeper into the swamp."

    scene r87 with dissolve
    Rachel.c "[Zoey.short_name]! You alright?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z87.mp3")
    Zoey.c "Other than nearly becoming crocodile chow, yeah... I'm surviving."
    Rachel.c "Well hey, at least you've got a new accessory now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z88.mp3")
    Zoey.c "Yeah, nothing says chic like a shredded shirt and a layer of fresh mud!"

    scene r88 with dissolve
    n "Helping her up, [Rachel.c] half drags, half carries [Zoey.c] back to their campsite."
    Rachel.c "Sorry, okay? I should've warned you... this place is crawling with crocodiles. There's a reason no one lives here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z89.mp3")
    Zoey.c "Oh yeah, about that... a warning would have been fuckin' brilliant. Pretty sure my ribs are broken. Can't wait to see what other crap's waiting for us..."
    stop sound fadeout 2.0
    stop music fadeout 2.0
    scene r89 with dissolve
    play music "audio/music/Demon Sound - Leaves on Our Skin V2.ogg" fadein 2.0
    play sound "audio/sfx/campfire2.ogg" channel "background" loop fadein 2.0

    n "Once ensuring [Zoey.c] was okay and comfortable, [Rachel.c] quickly sets up a blazing fire for the two."
    Rachel.c "This will help warm you up baby."
    Rachel.c "Pretty sure I've got some coffee, or hot chocolate in my bag."
    Rachel.c "Just gimme a second."
    
    scene r90 with dissolve
    Rachel.c "Here, take this. Nice and hot, just for you, my silly girl."
    Rachel.c "Hey, no worries, babe. I get it. You got scared... it's fine."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z90.mp3")
    Zoey.c "Thanks... oh wow, this feels amazing."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z91.mp3")
    Zoey.tc "Mmm... warm in my hands, warm in my chest... I love her so much."
    Rachel.c "See? Nothing like a little hot chocolate to fix a near-death panic attack, hehe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z93.mp3")
    Zoey.c "Haha, yeah... I'm feeling a lot better already, thanks to you, babe."

    scene r91 with dissolve
    Rachel.c "Here we are, deep in a dirty bug-infested swamp. Miles from home with no food or water."
    Rachel.c "Not going to lie. We might be in a bit of trouble."

    scene r92 with dissolve
    play sound "audio/sfx/slurp1.ogg"
    n "[Zoey.c] simply takes another sip while [Rachel.c] continues recounting their current misfortunes."
    n "Her head elsewhere, [Zoey.c] barely registers what's being said to her."

    scene r93a with vpunch
    Rachel.c "... water... maybe... river for a wash... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z94.mp3")
    Zoey.c "What? Wait a second."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z95.mp3")
    Zoey.c "The river? For a wash?"
    scene r93b with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z96.mp3")
    Zoey.c "You can't be fucking serious, [Rachel.short_name]?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z97.mp3")
    Zoey.c "That fucking croc probably lives in the river."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z98.mp3")
    Zoey.c "THAT river!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z99.mp3")
    Zoey.c "You really are trying to get me killed, aren't you? Or is this some twisted test of bravery?!"

    scene r94 with dissolve
    Rachel.c "Oh be quiet ya big baby. That croc's more scared of us than we are of him."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z100.mp3")
    Zoey.c "Easy for you to say, he wasn't trying to eat your ass!"
    Rachel.c "Babe, have you seen your ass? I can't really blame him for trying!"
    Rachel.c "Now come on. Grab that flashlight and follow me. And try not to scream like last time, alright?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z101.mp3")
    Zoey.c "No promises, babe. This is insane."
    stop sound channel "background" fadeout 2.0
    scene r95 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    Rachel.c "See? Told you. No croc, no monsters, just peace and quiet."
    Rachel.c "Water's nice and warm too, almost like it's trying to apologize for earlier."

    scene r96 with dissolve
    Rachel.c "Alright, keep that light on me while I get undressed."
    Rachel.c "I can't see a damn thing out here."
    Rachel.c "And if I trip and fall into the mud, you're the one washing my hair, deal?"

    scene r97 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z101a.mp3")
    Zoey.tc "Unbelievable. Even after all this, she still manages to smile."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z102.mp3")
    Zoey.tc "God, she's gorgeous... makes this whole swamp disaster seem a little less stupid."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z103.mp3")
    Zoey.tc "Okay... focus, [Zoey.c]. Don't drool... too much."

    scene r98 with dissolve
    Rachel.c "Come on babe. Your turn. The water is perfect."
    Rachel.c "You need to get that dirt off you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z104.mp3")
    Zoey.tc "Dirt? Pfft... I could watch her all day and still not care about mud."

    scene r99 with dissolve
    n "Silently [Rachel.c] disappears below the surface leaving [Zoey.c] pointing the flashlight where her best friend used to be."

    scene r100 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z105.mp3")
    Zoey.c "Are you sure the water's clean and there aren't any crocodiles?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z106.mp3")
    Zoey.c "Because last time I checked, that swamp had more surprises than a mystery box."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z107.mp3")
    Zoey.c "I swear if one tries to bite my ass again..."
 
    scene r101 with dissolve
    Rachel.c "There's nothing here, you chicken. Just get your cute ass over here, I'm waiting."
    Rachel.c "And if a croc shows up, I'll fight it for you... maybe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z108.mp3")
    Zoey.c "Haha, thanks babe... very relaxing..."

    scene r102 with dissolve
    n "Dropping the flashlight, she begins taking off the few remaining intact pieces of clothing still clinging to her body."

    scene r103 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z109.mp3")
    Zoey.c "Fine, fine. I'm coming."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z110.mp3")
    Zoey.c "I'm going to be really pissed off if Mr. Croc decides he's still hungry though."

    scene r104 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    n "Tossing her ripped shirt onto the riverbank, she gingerly steps into the dark water. The surface ripples around her legs, warm but eerily still beneath the moonlight."
    stop music fadeout 2.0
    scene r105 with dissolve
    play music "audio/music/horror.ogg" fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z111.mp3")
    Zoey.c "[Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z112.mp3")
    Zoey.c "Where are you?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z113.mp3")
    Zoey.c "Oh come on... not again."

    scene r106 with dissolve
    play sound "audio/sfx/swim1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z114.mp3")
    Zoey.c "[Rachel.c]!! Quit fucking around!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z115.mp3")
    Zoey.c "This isn't funny!! Come on!!"

    scene r107 with dissolve
    n "Her voice echoes through the trees, swallowed by the humid air. Only the quiet splash of water answers back."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z116.mp3")
    Zoey.c "[Rachel.c!u]!!!! Where the hell are you?!"

    scene r108 with dissolve
    n "The returning silence presses down on her chest like a weight. The air feels heavier, colder. Even the insects have gone quiet."

    scene r109 with dissolve
    play sound "audio/sfx/whispers.ogg"
    play audio "audio/sfx/valeria_gasp.ogg"
    n "A chill runs down her spine just before a hand, soft, cold, and unmistakably human slides over her mouth from behind."
    n "Her body freezes instantly. The scent faintly floral, impossibly familiar fills her lungs."
    Unknown.c "I love you."
    n "The whisper is almost tender... and yet it drips with something ancient and wrong."
    n "Those were the last words she heard before the world folded into shadow, and everything went silent."
    stop sound fadeout 2.0

    call screen transition_screen(_("MIDNIGHT AT THE CAMPSITE, \nSURROUNDED BY WHISPERS AND SHADOWS.")) with dissolve

    scene r110 with dissolve
    n "The night hums with an unnatural stillness. No crickets, no wind just the faint crackle of dying embers outside the tent."
    n "Mysteriously back at their campsite, [Zoey.c] shifts, her face tense and damp with sweat."
    n "Quiet moans and broken whimpers escape her lips, each breath heavier than the last."

    scene r111 with dissolve
   
    Zoey.c "(mumbling)... [Rachel.short_name]... where are... [Rachel.short_name]..." #NO VOICE
    n "Her fingers clutch the fabric beside her, as though searching for someone who isn't there."

    Zoey.c "(mumbling)... nnn... no... who... let... go..." #NO VOICE
    n "A faint whisper brushes against her ear soft, almost affectionate though no one is there to speak it."
    Unknown.c "{i}(whispering){/i} You can't run from me..."
  
    Zoey.c "{i}(softly){/i} ...No... please... no..." #NO VOICE
    n "Her breathing quickens. The air grows heavier. For a split second, she swears she feels a hand brushing her hair back... gentle, possessive, unreal."

    scene r112 with dissolve
    play sound "audio/sfx/valeria_gasp.ogg"
    n "Her eyes flash open and stare into the darkness of the tent."
    n "Moments pass as she tries to gather herself and make sense of where she is."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z120.mp3")
    Zoey.c "{i}(softly){/i} [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z121.mp3")
    Zoey.c "{i}(whispering){/i} Hello?"

    scene r113 with dissolve
    n "Staring into the now-cold ashes of their fire while pulling on her boots, she feels the confusion knot into a sharp, nervous anger as she tries to figure out what to do next."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z122.mp3")
    Zoey.tc "The fuck is going on here?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z123.mp3")
    Zoey.tc "Where the hell is [Rachel.c]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z124.mp3")
    Zoey.tc "How did I get back here?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z125.mp3")
    Zoey.tc "More importantly, whose fucking hand was that?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z126.mp3")
    Zoey.tc "I need to get my ass up and find her."

    scene r114 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z127.mp3")
    Zoey.c "[Rachel.c!u]!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z128.mp3")
    Zoey.c "[Rachel.c!u]!!!!"
    n "Only the faint rush of the river and the echo of her own voice fill the air."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z129.mp3")
    Zoey.c "WHERE ARE YOU?!"
    n "The forest doesn't answer. The water just keeps moving... like nothing ever happened."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z130.mp3")
    Zoey.c "This isn't funny anymore, babe! Come on!"
    n "A cold breeze brushes against her soaked clothes, sending a shiver down her spine."

    scene r115 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z131.mp3")
    Zoey.tc "Damn it, [Rachel.short_name]... where the hell did you go?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z132.mp3")
    Zoey.tc "I swear if you're messing with me again..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z133.mp3")
    Zoey.tc "No... no, she wouldn't just disappear like that."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z134.mp3")
    Zoey.tc "What if that croc... no. Stop it, [Zoey.c]. Stop thinking like that."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z135.mp3")
    Zoey.tc "She's fine. She has to be fine."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z136.mp3")
    Zoey.tc "I'll wait until sunrise... then I'll find her. I promise."
    
    scene r116 with hpunch
    play sound "audio/sfx/valeria_gasp.ogg"
    Soldier1.c "FREEZE!"
    Zoey.c "AAAAHHHHHHHH!!!" #NO VOICE

    scene r117 with dissolve
    Soldier1.c "Come in Delta base, this is Bravo 1"
    Soldier1.c "Repeat, this is Bravo 1"
    Soldier1.c "Found a bird in the wire. Bringing her back for questioning."
    Soldier1.c "Over." 

    scene r118 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    n "A second soldier approaches [Zoey.c] tying her hands behind her back."
    Hq.c "Roger Bravo 1. Good work."
    Hq.c "Finish your sweep and return to base."
    Soldier2.c "Sit tight little birdie. The more you struggle, the tighter it gets."
    Soldier1.c "Roger Delta base."
    Soldier1.c "Over and out."

    scene r119 with dissolve
    n "Once confirming [Zoey.c] was secure, the second soldier walks off continuing his patrol."
    Soldier2.c "I'm going to hit that tree line. Regroup in 20 and we'll head out of here."
    Soldier1.c "Yeah. Make it 10 would ya?"
    Soldier1.c "Something about this place doesn't feel right. It feels... off."
    Soldier2.c "Give it up ya pussy. I'll be back soon"
    n "[Zoey.c] remaining silent, listens to the soldiers and the radio chatter, trying to make sense of what's happening."

    scene r120 with dissolve
    play sound "audio/sfx/flashlight1.ogg"
    n "Placing a gloved hand on her head, the soldier forces [Zoey.c] to look him in the eyes." 
    n "His flashlight unexpectedly revealing determination in her face as opposed to fear."
    Soldier1.c "Easy there little birdie. No need for the death stare."
    Soldier1.c "Got a bit of fight in you eh?" 
    Soldier1.c "Don't worry. The guys back at base are great at changing bad attitudes."
    Soldier1.c "And I must say, seems like you have a VERY bad attitude. Hehe" 

    scene r121 with dissolve
    Soldier1.c "We've got a few minutes together birdie. Just you and me."
    Soldier1.c "Care to let me know what a pretty young thing like yourself is doing out here, half naked in the middle of the night?"
    n "Silently hanging her head, [Zoey.c] remains speechless, trying to figure a way out of the situation."
    Soldier1.c "Silent treatment? Not very wise. We've got ways to deal with that as well buttercup."

    scene r122 with dissolve
    n "Meanwhile, along the tree line, a silent shadow stalks her prey. Every step precise, every breath measured."
    n "The moonlight barely catches the glint of her knife as she moves closer."
    Soldier2.c "Delta base, this is Foxtrot 3. Area secure. Proceeding back to base."
    n "The soldier's voice crackles through his radio, unaware of the death creeping behind him."
    Rachel.tc "Area secure, huh? We'll see about that."
    n "A faint smirk crosses her lips as she crouches low, eyes locked on his silhouette."
    Rachel.tc "Sorry, pal... but you've got something I need."
    Rachel.tc "And I don't plan on asking nicely."
    n "Like a flash of lightning through the dark, she springs forward, swift and merciless."

    scene r123 with dissolve
    n "Silent as a spider moving along her web of death, [Rachel.c] grabs the nearest weapon available."
    n "Her focus razor sharp on the unfortunate soldier nearly within her grasp."

    scene r124 with dissolve
    play sound "audio/sfx/damage5.ogg"
    Rachel.c "Nighty night asshole."
    n "The blow, much more powerful than could be expected from someone her size, stuns the soldier, dropping him to the ground."
    n "Semi-conscious, he weakly attempts a mumbled cry for help."

    scene r125 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    Rachel.c "Oh come on. Play nice you fucking twat."
    n "Before he even hits the ground, [Rachel.c] drives herself down onto his face, her thighs clamping around his skull like a steel vice."
    n "She slams her full weight over his mouth and nose, leaving him breathless."
    Rachel.c "Time to shut you up, asshole!"

    scene r126 with dissolve
    n "Her prey falls silent within seconds. His body laying limp on the ground."
    n "Her senses now on high alert, she hears insects in the ground below her, the small animals in the swamp around her, the faint creaking of branches in the windless night."

    scene r127 with dissolve
    play sound "audio/sfx/clothtouch.ogg"
    Rachel.c "Hello? What do we have here?"
    Rachel.c "A few toys to play with?"
    Rachel.c "Looks like you won't be needing these anymore."
    stop sound fadeout 2.0
    scene r128 with dissolve
    play sound "audio/sfx/flashlight1.ogg"
    Soldier1.c "The fuck was that?"
    n "Shining his flashlight in the direction of his squad mate, he squints towards the tree line, hoping to discover the source of what sounded like a muffled scream."
    Soldier1.c "Pete?? That you, dude?"
    Soldier1.c "PETE!! Answer me, man."
    
    scene r129 with dissolve
    n "[Zoey.c] glances toward the dark, misty forest. Everything is eerily silent as a gentle breeze brushes past her, carrying the faint scent of danger."
    scene r129a with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z138.mp3")
    Zoey.c "Looks like someone ditched you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z139.mp3")
    Zoey.c "Thought you tough guys had each other's backs?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z140.mp3")
    Zoey.c "No man left behind, huh? Guess not."
    Soldier1.c "Watch yourself, little lady. I'm losing my patience."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z141.mp3")
    Zoey.c "Oh, I'm shaking. Really scared..."

    scene r130 with dissolve
    Rachel.tc "Finally... there she is. Sitting on that log... thank god."
    Rachel.tc "Hehe... maybe a little surprise for her, too."

    scene r131 with dissolve
    n "As if sensing her presence, [Zoey.c]'s eyes immediately focus on [Rachel.c] now crouched behind the nearest tree."
    n "Her relief and shock almost giving away the element of surprise."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z142.mp3")
    Zoey.tc "Oh my god! [Rachel.short_name]! She's alive!"
    n "..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z143.mp3")
    Zoey.tc "The fuck is she doing?"

    scene r132 with dissolve
    Rachel.tc "Okay... tongue, hand... heh... hope she gets it."

    scene r133 with dissolve
    Rachel.tc "Come on, [Zoey.c]... look at me... look! Yes! Get it now!"

    scene r134bchoice with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z144.mp3")
    Zoey.tc "Wait... what is she doing?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z145.mp3")
    Zoey.tc "No way... that's really her plan?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z146.mp3")
    Zoey.tc "Oh... right... of course it is. Only [Rachel.c] would think of that."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z147.mp3")
    Zoey.tc "Well... better than fighting with my hands tied. Not much of a choice, is it?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z148.mp3")
    Zoey.tc "Yeah... great fucking options."
    menu:
        "Blowjob ({color=8006d6}{i}+1 COR{/color}{/i})":
            call z04_1 from _call_z04_1
        "Fight ({color=e60712}{i}-1 COR{/i}{/color})":
            $ intro_apply_stats(cor=[(Zoey, -1)])
            play music "audio/music/Demon Sound - Shadows Fear the Spark - Rock.ogg" fadein 2.0
            scene r134esc1 with vpunch
            play sound "audio/sfx/damage5.ogg"
            n "As the guard looms over her, [Zoey.c]'s blood boils."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z185.mp3")
            Zoey.tc "No fucking way I'm doing that!"
            n "Summoning every ounce of her strength, she launches herself off the log, driving the top of her head straight into the guard's chin."
            n "Swamp water splashes around her as she lets out a fierce yell, fury fueling every motion."

            scene r134esc2 with dissolve
            play sound "audio/sfx/fall2.ogg"
            n "The impact is quick and brutal, leaving no time for the guard to react, sending him sprawling unconscious across the muddy ground."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z186.mp3")
            Zoey.tc "Take that, asshole. You're gonna have one hell of a headache when you wake up."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z187.mp3")
            Zoey.tc "No more games. Not today."
            n "Her heart races, limbs trembling with adrenaline as she scrambles to free herself completely, eyes scanning for the next threat."

            scene r134esc3 with dissolve
            play sound "audio/sfx/gunrifle.ogg"
            n "Hearing the chaos, the third guard emerges from the tree line, weapon raised."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z188.mp3")
            Zoey.tc "Shit! Now what?!"
            n "Bullets whizz past as she ducks instinctively, heart pounding like a drum in her chest."

            scene r134esc4 with dissolve
            play sound "audio/sfx/clothtight.ogg"
            Rachel.c "Wrong move, you piece of shit!"
            play sound "audio/sfx/choking1.ogg"
            n "With lightning speed, she snaps her wrists, catching him completely off guard."
            n "His eyes widen in shock, and before he can react, his body crumples forward."
            n "The brutal force of her strike almost dislocates his skull from his shoulders, leaving him motionless in the mud."

            scene r134esc5 with dissolve
            n "[Zoey.c], pumped with adrenaline, ducks behind the tree, heart racing, convinced the soldier is right behind her."
            n "Little does she know, [Rachel.c] has already handled him, leaving the coast clear."

            scene r134esc6 with dissolve
            play sound "audio/sfx/run.ogg"
            n "Summoning every ounce of strength and courage, [Zoey.c] lunges at the supposed assailant."
            stop sound fadeout 2.0
            scene r134esc7 with dissolve
            play sound "audio/sfx/fall2.ogg"
            n "Her target already out of the picture, she lands flat on the ground, chest heaving, muttering curses under her breath."

            scene r134esc8 with dissolve
            play sound "audio/sfx/ropecut1.ogg"
            Rachel.c "Whoa there, tiger. Slow down a sec, [Zoey.short_name]."
            Rachel.c "Let me untangle you before you start a one-woman war here."
            n "She gently removes the ties from [Zoey.c]'s wrists."
            Rachel.c "There we go... don't get yourself killed before I even get a chance to scold you properly."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z189.mp3")
            Zoey.c "Heh... you always have to be the hero, huh?"
            Rachel.c "Only for you, babe. Only for you."

            scene r134esc10 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z190.mp3")
            Zoey.c "I was so scared [Rachel.short_name]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z191.mp3")
            Zoey.c "I didn't think I was going to make it, especially after he started shooting."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z192.mp3")
            Zoey.c "Jesus [Rachel.c]. What are we into?"
            Rachel.c "Shh... it's okay. I got you."

            scene r134bj35andesc9 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z193.mp3")
            Zoey.c "At least it's over for now."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z183.mp3")
            Zoey.c "Thanks for coming back for me, [Rachel.short_name]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z184.mp3")
            Zoey.c "Let's just get the fuck out of here. Please."

    scene r135 with dissolve
    Rachel.c "Absolutely babe."
    Rachel.c "I couldn't have said it better."
    Rachel.c "Let's get the fuck out of here."
    n "With that, [Rachel.c] grabs [Zoey.c]'s hand and once again leads her back into the darkness of the swamp."
    stop music fadeout 2.0
    call screen transition_screen(_("UNKNOWN FOREST. 3:30 AM")) with dissolve
    scene r169 with dissolve
    play music "audio/music/Demon Sound - Neon City.ogg" fadein 2.0
    play sound "audio/sfx/footsteps3.ogg"
    n "The minutes quickly pass to hours as the girls continue to make their way through the maze of vegetation and brush."
    n "Their only guiding light now the faint glow of the ceiling of stars hanging above them."
    n "Eventually finding a path out of the swamp, they continue on their way."

    scene r171 with dissolve
    n "[Rachel.c] slows down, her breathing uneven as she pushes through the dim path."
    n "Her steps grow heavier... then suddenly, her body falters."
    n "She stumbles forward, catching herself against the side of a rusted bridge"
    n "A pained gasp escapes her lips."
    n "For a brief second, she tries to steady herself, but her knees give way."
    n "[Zoey.c], startled by the sound, immediately turns toward her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z196.mp3")
    Zoey.c "[Rachel.c]!"

    scene r172 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z86.mp3")
    Zoey.c "[Rachel.short_name]!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z198.mp3")
    Zoey.c "Hey—hey, easy! You're shaking. Come here, grab on to me."
    n "[Zoey.c] rushes to her side, sliding an arm around [Rachel.c]'s waist, feeling the tremor in her muscles."

    scene r173 with vpunch
    Rachel.c "NO!!"
    Rachel.c "No... I'm okay, babe. Don't worry."
    Rachel.c "Just... a little exhausted. You know how it is."
    n "[Rachel.c] forces a smirk, trying to look strong even as her legs threaten to give out."
    n "She pulls away gently, refusing the warmth of [Zoey.c]'s hold, even though part of her doesn't want to."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z199.mp3")
    Zoey.c "Um... okay...? But you're scaring me a little here."
    Rachel.tc "Fuck... not now. Not in front of her. She's not ready... she can't see me like this."

    scene r175 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    Rachel.c "Fucking FINALLY! Some kind of civilization!"
    n "Her voice cracks with relief as she collapses against a petrified wooden wall, dragging in a deep breath."
    Rachel.c "I think I saw some wood and an old barrel over there, [Zoey.short_name]."
    n "[Zoey.c] watches her, worry still heavy in her chest, but for now, she lets her breathe."
    scene r176 with dissolve
    Rachel.c "Why don't you see if you can light us a fire."
    Rachel.c "I'll scope things out inside."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z200.mp3")
    Zoey.c "Sure thing, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z201.mp3")
    Zoey.c "Call out if you need me."

    scene r177 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z202.mp3")
    Zoey.tc "What a fucking day..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z203.mp3")
    Zoey.tc "Kidnapped, chased, half-naked in a swamp."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z204.mp3")
    Zoey.tc "And somehow I'm still standing. Because of her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z205.mp3")
    Zoey.tc "God, [Rachel.c]... I swear, every time you show up, the whole world turns upside down."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z206.mp3")
    Zoey.tc "Heh. Figures."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z207.mp3")
    Zoey.tc "But that look on her face earlier... the way she nearly collapsed..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z208.mp3")
    Zoey.tc "She's hiding something. And I hate that I can feel it but can't reach her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z209.mp3")
    Zoey.tc "After everything she told me about her family... what else is she keeping buried?"
    stop sound fadeout 2.0
    scene r178 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z210.mp3")
    Zoey.tc "Gotta stay positive."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z211.mp3")
    Zoey.tc "We've made it this far, right?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z212.mp3")
    Zoey.tc "Still... if she wasn't here..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z213.mp3")
    Zoey.tc "Yeah, life would probably be pretty fucking dull without her around."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z214.mp3")
    Zoey.tc "She definitely makes everything an adventure."

    scene r179 with dissolve
    play sound "audio/sfx/drop2.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z215.mp3")
    Zoey.tc "I should light this fire and check on [Rachel.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z216.mp3")
    Zoey.tc "I'm glad I brought these matches with me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z217.mp3")
    Zoey.tc "Not exactly a survival kit, but hey... better than rubbing two sticks together."

    scene r180 with dissolve
    play sound "audio/sfx/matches1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z218.mp3")
    Zoey.tc "There. Finally."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z219.mp3")
    Zoey.tc "Fire: one. Nature: zero."

    scene r181 with dissolve
    play sound "audio/sfx/campfire.ogg" loop fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z220.mp3")
    Zoey.tc "I still can't believe how she handled those soldiers."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z221.mp3")
    Zoey.tc "One second they were barking orders, the next, she's turning them into modern art with just a tree branch."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z222.mp3")
    Zoey.tc "Guess I shouldn't be surprised. That's just [Rachel.short_name] being [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z223.mp3")
    Zoey.tc "Still... I wonder where the hell we even are."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z224.mp3")
    Zoey.tc "And what those guys wanted so badly they were willing to die for it."

    scene r182 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z225.mp3")
    Zoey.tc "Or maybe this is just a typical day with [Rachel.c]. Full of chaos, bruises, and about ten unanswered questions per hour."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z226.mp3")
    Zoey.tc "But hey, at least we've got a fire now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z227.mp3")
    Zoey.tc "Hopefully [Rachel.short_name] found something edible."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z228.mp3")
    Zoey.tc "I swear, if she comes back with another dead snake calling it dinner, I'm walking back to civilization myself."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z229.mp3")
    Zoey.tc "God, I'm starving..."

    scene r183 with hpunch
    play sound "audio/sfx/drop3.ogg"
    n "Out of nowhere, a heavy 'THUD' echoes through the yard deep, final, and far too human to mistake."
    n "The sound freezes [Zoey.c] mid-thought, her heart skipping a beat."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z86.mp3")
    Zoey.c "[Rachel.short_name!u]?!"
    scene r184 with dissolve
    n "Without thinking, [Zoey.c] sprints toward the cabin, boots splashing mud and ash as she bursts through the doorway."
    n "A wave of thick smoke greets her, stinging her eyes and choking her lungs."
    n "Through the haze, the faint outline of [Rachel.c] lies sprawled, unmoving across the floor.  Weak groans escape her lips."

    scene r185 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z231.mp3")
    Zoey.c "[Rachel.short_name!u]! Answer me!"

    scene r186 with dissolve
    play sound "audio/sfx/clothtouch.ogg"
    n "Dragging [Rachel.c] away from the smoke, [Zoey.c] throws a blanket over the dying flames, smothering the last embers."
    n "Her breathing comes in short bursts, every beat of her heart pounding louder than the crackle of the settling wood."
    n "With no time to waste, she rips her shirt off and uses it to douse the remaining sparks, leaving her bare as she works quickly."
    n "All she can think about now is the still, pale figure lying before her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z232.mp3")
    Zoey.tc "Please... please wake up, [Rachel.short_name]."

    scene r187 with dissolve
    n "She brushes a strand of soot-streaked hair from [Rachel.c]'s face, her hands trembling."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z233.mp3")
    Zoey.tc "Just stay with me, okay? You promised you wouldn't leave me again..."

    scene r188 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z234.mp3")
    Zoey.c "Babe? You in there?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z235.mp3")
    Zoey.c "It's me, [Zoey.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z236.mp3")
    Zoey.c "I'm right here... come back to me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z237.mp3")
    Zoey.c "Please. Just wake up."

    scene r189 with dissolve
    n "[Rachel.c]'s chest rises slightly. A shallow, uneven breath, just enough to send relief flooding through [Zoey.c]."
    n "A faint groan escapes her lips. Weak but alive."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z238.mp3")
    Zoey.c "You're okay... you're okay."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z239.mp3")
    Zoey.c "God, you scared the shit out of me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z240.mp3")
    Zoey.c "You're strong. You're fearless... you're so damn beautiful, inside and out."

    scene r190 with dissolve
    n "Exhaustion finally catches up to her. The adrenaline draining away."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z241.mp3")
    Zoey.c "...sleep, babe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z242.mp3")
    Zoey.c "Sleep is what we need right now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z243.mp3")
    Zoey.c "We'll just... rest... together."

    scene r191 with dissolve
    n "[Zoey.c] curls up beside her, one arm resting gently across [Rachel.c]'s stomach, feeling the soft rhythm of her breathing."
    n "The chaos outside fades into silence."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z244.mp3")
    Zoey.c "Just a couple minutes..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z245.mp3")
    Zoey.c "I... I love you..."
    stop sound channel "background" fadeout 2.0

    call screen transition_screen(_("CABIN. EARLY THE NEXT MORNING")) with dissolve

    play sound "audio/sfx/wind3.ogg" channel "background" loop fadein 2.0
    scene r192 with dissolve
    n "The faint chirping of birds filters through the cracked window, the first sound to pierce the quiet morning air."

    scene r193 with dissolve
    n "A warm ray of sunlight creeps across the wooden floorboards, climbing slowly toward the bed."

    scene r194 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z246.mp3")
    Zoey.c "Ugh... I feel like shit."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z247.mp3")
    Zoey.c "Everything hurts so damn much."

    scene r195 with dissolve
    n "Pushing herself upright, [Zoey.c] rubs her sore neck, her head still spinning from the chaos of the night before."
    n "Turning toward the corner of the room, she finds [Rachel.c] standing there, alive, awake, and smiling. Her chest swells with joy."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z248.mp3")
    Zoey.c "Morning, [Rachel.short_name]. How are you feeling?"

    scene r196 with dissolve
    play sound "audio/sfx/door7.ogg"
    Rachel.c "Feeling great! Never better."
    Rachel.c "I actually woke up early and checked the area a bit, this place is beautiful in the daylight."
    Rachel.c "Oh, and I found you some new clothes too."
    Rachel.c "{i}(grinning){/i} Not that I mind seeing you like that, but, you know... maybe it's better if you get dressed."

    scene r197 with dissolve
    n "[Zoey.c] rolls her eyes but can't hide the smile tugging at her lips."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z249.mp3")
    Zoey.c "You just can't help yourself, can you?"
    Rachel.c "{i}(softly){/i} Not when it comes to you."
    Rachel.c "But before that... I have to tell you something."
    Rachel.c "Something important."

    scene r198 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    Rachel.c "Right after this..."
    scene r198a1 with dissolve
    Rachel.c "Look, [Zoey.short_name]... What I told you about my parents and the car accident, isn't exactly the full story."
    Rachel.c "There's more to it. You'll probably think I'm crazy, maybe even hate me for the rest of your life, but I need you to hear this."
    Rachel.tc "Here we go..."
    Rachel.c "I have a sister, [Zoey.c]."
    Rachel.c "Before the accident happened... my mom was pregnant."
    Rachel.c "[Harmony.c]... That's her name."
    Rachel.c "You probably don't know this, but I moved around a lot my whole life."
    Rachel.c "But the moment I got here... I started seeing her in my dreams, like a faint echo calling for my help."
    Rachel.c "It sounds insane, I know."
    Rachel.c "I could hear her voice through the static... whispering my name..."
    Rachel.c "And the closer I got to this endless forest, the clearer it became."
    Rachel.c "It didn't take long to realize... this was the place where she and Mom... where they both died."

    scene r198a2 with dissolve
    n "[Rachel.c] can't hold back her tears, feeling [Zoey.c]'s warmth beside her. Fragile, human, real."
    scene r198a3 with dissolve
    Rachel.c "After I settled into this junkyard, [Harmony.c]'s voice grew louder, echoing in my mind."
    Rachel.c "She whispered stories about Mom, about another world I could barely imagine."
    Rachel.c "She spoke of the darkness, of her fear."
    Rachel.c "She said she's been trapped there... for so long."
    Rachel.c "She begged me for help, [Zoey.c]... and I can't turn my back on her."
    Rachel.c "I need you by my side... to make this right... to save her..."

    scene r198a4 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    n "[Zoey.c] leans closer, brushing away a stray tear from [Rachel.c]'s cheek before pressing a soft kiss right where it fell."
    n "The warmth lingers for a moment, a promise without words."

    scene r198a5 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z250.mp3")
    Zoey.c "Of course I'll help you... You really think I'd just let you go ghost-hunting through military land alone?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z251.mp3")
    Zoey.c "Next time, maybe just start with the part where you have a sister trapped in another dimension, yeah?"

    scene r198a6 with dissolve
    Rachel.c "Heh... fair point."
    Rachel.c "I've been sneaking into a hidden military camp for a while... let's just say I borrowed something from there to stay in touch with, [Harmony.c]."
    Rachel.c "Something that let me communicate with her in real time."
    Rachel.c "But lately, they've been on high alert. Someone's been tampering with their systems, and now soldiers patrol the whole area."
    Rachel.c "We have to get that device back, [Zoey.c]. I need you. I can't do this alone."
    stop music fadeout 2.0
    scene r198a7 with dissolve
    play music "audio/music/Demon Sound - Shadows Fear the Spark.ogg" fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z252.mp3")
    Zoey.c "Then you're stuck with me. I'll walk through hell with you if I have to."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z253.mp3")
    Zoey.c "Just... promise me one thing. No more secret alien radio adventures without me, deal?"

    scene r198a8 with dissolve
    Rachel.c "Deal."
    Rachel.c "And... thanks, [Zoey.c]. For not running away after all this."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z254.mp3")
    Zoey.c "Are you kidding? You'd have to kill me to get rid of me."

    scene r199 with dissolve
    Rachel.c "Alright, now get dressed and follow me."
    Rachel.c "You're not gonna believe what I found."
    Rachel.c "Come on, I swear you'll like it."

    scene r200 with dissolve
    n "[Zoey.c] slips into the clean clothes [Rachel.c] brought, her heart beating a little faster."
    n "She can't help but smile, feeling a strange warmth at the thought of seeing what [Rachel.short_name] is so excited about."

    scene r201 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z255.mp3")
    Zoey.c "You know, every time you say that, I get nervous."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z256.mp3")
    Zoey.c "Mostly because I never know {i}what kind{/i} of 'surprise' you mean."

    scene r202 with dissolve
    Rachel.c "Relax, [Zoey.short_name]."
    Rachel.c "No danger this time, I promise."
    Rachel.c "Just... something nice. Something I thought you'd appreciate."

    scene r203 with dissolve
    Rachel.c "TA-DAH!"
    Rachel.c "Well? What do you think?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z256a.mp3")
    Zoey.c "Um... wow?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z257.mp3")
    Zoey.c "That's a really... nice... dirty old couch?"
    Rachel.c "Hehe, okay, not {i}exactly{/i} the reaction I expected..."
    Rachel.c "But hold on, this couch is hiding something even better."

    scene r204 with dissolve
    play sound "audio/sfx/vjuh1.ogg"
    n "[Rachel.c] grins, reaching behind her back before pulling something heavy and cold into view."
    n "A gleaming revolver catches the dim light, its metal surface speckled with dust."
    Rachel.c "Now {i}this{/i} is the real treasure. Found it jammed between the cushions."
    Rachel.c "Guess some unlucky bastard forgot his toy."

    scene r205 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z258.mp3")
    Zoey.c "Jesus, [Rachel.short_name]!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z259.mp3")
    Zoey.c "Be careful with that thing!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z260.mp3")
    Zoey.c "Is it even real?"

    scene r206 with dissolve
    Rachel.c "Oh, it's real, babe. Real and loaded."
    Rachel.c "If those swamp psychos come sniffing around again, they'll think twice before fucking with us."

    scene r207 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z261.mp3")
    Zoey.tc "Why does she have to look {i}that{/i} hot while waving around a deadly weapon?"
    Rachel.c "Stand over there for a sec."
    Rachel.c "Let's get a few of these set up."
    Rachel.c "Target practice time, baby!"

    scene r208 with dissolve
    Rachel.c "Alright, first things first."
    Rachel.c "See this little honeycomb-looking thing right here?"
    Rachel.c "That's the chamber, the heart of the beast."

    scene r209 with dissolve
    play sound "audio/sfx/gunreload3.ogg"
    n "She opens the revolver with a metallic click, sliding in the bullets one by one with surprising grace."
    Rachel.c "This is where the magic happens."
    Rachel.c "Six rounds only, so every shot counts, got it?"
    Rachel.c "You miss too much, and the bad guys start laughing."

    scene r210choice with dissolve
    play sound "audio/sfx/gunreload4.ogg"
    Rachel.c "So... what do you say, sharpshooter?"
    Rachel.c "Wanna give it a try?"
    Rachel.c "Ready to show those cans who's the real boss around here?"
    n "Her smirk widens, the revolver spinning lazily around her finger as she teases [Zoey.c] with a wink."
    menu:
        "You go ahead, babe ({color=e60712}{i}-1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, -1)])
            scene r211rachel1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z262.mp3")
            Zoey.c "Um, no thanks [Rachel.short_name]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z263.mp3")
            Zoey.c "I'm not really a big fan of guns."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z264.mp3")
            Zoey.c "Be my guest, babe. All yours."

            scene r211rachel2 with dissolve
            Rachel.c "Alright. Suit yourself."
            Rachel.c "You're missing out on some fun though."

            scene r211rachel3 with dissolve
            play sound "audio/sfx/revolvercock.ogg"
            Rachel.c "It's also a fantastic way to blow off some steam."
            Rachel.c "Just line up the sight, take a breath..."
            Rachel.c "And poof, problems gone."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z265.mp3")
            Zoey.c "That's... both impressive and a little terrifying."
            Rachel.c "Heh. Guess that's part of my charm."

            scene r211rachel4 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z266.mp3")
            Zoey.c "Just be careful, [Rachel.short_name]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z267.mp3")
            Zoey.c "Please."

            scene r211rachel5 with dissolve
            n "Like the calm before a storm, [Rachel.c] lines up her first shot."
            Rachel.c "Top can."

            scene r211rachel6 with dissolve
            play sound "audio/sfx/gunshot2.ogg"
            n "The loud retort echoes throughout the yard."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z268.mp3")
            Zoey.c "JESUS!"

            scene r211rachel7 with dissolve
            n "The bullet flies true, knocking the topmost can clean off its short-lived perch."
            play sound "audio/sfx/gunhit.ogg"
            scene r211rachel8 with dissolve
            play sound "audio/sfx/drop4.ogg"
            n "As if fearing the same fate, the remaining cans clatter to the ground one after another."

            scene r211rachel9 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z269.mp3")
            Zoey.c "Woo-hoo!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z271.mp3")
            Zoey.c "What a shot!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z270.mp3")
            Zoey.c "Guess the others got too scared to stick around! Hehe!"
            stop sound channel "background" fadeout 2.0
            scene r211rachel10 with dissolve
            play sound "audio/sfx/rain2.ogg" fadein 2.0 channel "background" loop
            n "As if on cue, the heavens open up, drenching them in a sudden downpour of warm rain."
            Rachel.c "Just lovely."

            scene r211rachel11 with dissolve
            Rachel.c "Come on. Training time's over."

            scene r212both with dissolve
            Rachel.c "Let's head inside and get changed. We really should get moving and hit the road."
            Rachel.c "Or... we could stay a little longer."
            Rachel.c "I mean, I'm already dripping wet"
            Rachel.c "But I wouldn't mind seeing just how much wetter I can get..."
        "I've got this. Watch me. ({color=e809ce}{i}+1 [Rachel.c]{/color}{/i}, {color=E89323}+1 Gunslinger I{/color})":
            $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, 1)])
            $ Zoey.add_item("gunslinger")
            scene r211zoey1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z272.mp3")
            Zoey.c "[Rachel.short_name]!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z273.mp3")
            Zoey.c "Thanks for the lesson, but I got this."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z274.mp3")
            Zoey.c "Hand it over. I'll show you how it's done."

            scene r211zoey2 with dissolve
            Rachel.c "Oh really now?"
            Rachel.c "Alright, hotshot. Let's see what you've got."
            n "With a smirk, [Rachel.c] hands over the revolver."
            n "[Zoey.c] takes it, her fingers wrapping tightly around the handle as she lifts it with a bit more weight than expected." 

            scene r211zoey3 with dissolve
            Rachel.c "Hold up babe."
            Rachel.c "Don't shoot."

            scene r211zoey4 with dissolve
            Rachel.c "You should always use two hands when you shoot."
            Rachel.c "You'll have more control and the recoil won't be as strong."

            scene r211zoey6 with dissolve
            Rachel.c "Most importantly though, is that your aim will be much better."
            Rachel.c "People assume you should always aim for the head."
            Rachel.c "Totally wrong."
            Rachel.c "You want to aim for the middle of the chest."

            scene r211zoey7 with dissolve
            play sound "audio/sfx/revolvercock.ogg"
            Rachel.c "Right between the tit, [Zoey.short_name]."
            n "[Rachel.c] continues her lesson while slowly cocking back the hammer of the fully loaded revolver."
            Rachel.c "Always focus on the biggest available target."
            Rachel.c "A bullet to the chest can be just as effective as a bullet to the brain."

            scene r211zoey8 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z275.mp3")
            Zoey.c "{i}(nervously){/i} Right. Biggest target."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z276.mp3")
            Zoey.c "Got it."

            scene r211zoey9 with dissolve
            Rachel.c "Now. Aim."
            Rachel.c "Arms out with a little bend in your elbows."
            Rachel.c "There you go."
            Rachel.c "Looking good."

            scene r211zoey10 with dissolve
            play sound "audio/sfx/breath.ogg" loop
            Rachel.c "That's my girl. Deep breath now. Relax."
            n "[Rachel.c]'s hands slide down [Zoey.c]'s shoulders and wrap around her waist."
            n "[Zoey.c]'s heavy bust heaves as she draws in a lung full of air and slowly exhales."
            stop sound fadeout 2.0
            scene r211zoey11 with dissolve
            Rachel.c "Good. Now focus."
            Rachel.c "Breathe in. Breathe out."
            Rachel.c "Think of the gun as an extension of your arm and your eye."

            scene r211zoey12 with dissolve
            Rachel.c "Imagine the thing you fear most in the world."
            Rachel.c "That thing is now in front of you."
            Rachel.c "Finally in your sights."

            scene r211zoey13 with dissolve
            Rachel.c "When you're ready."
            Rachel.c "... "
            Rachel.c "Kill it."

            scene r211zoey14 with dissolve
            play sound "audio/sfx/gunshot2.ogg"
            n "Pulling the trigger, a burst of fire explodes from the barrel."
            n "The crack of gunfire echoes all around them."

            scene r211zoey15 with dissolve
            n "The cans remain standing."
            n "Unforgiving in their motionless silence."

            scene r211zoey16 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z277.mp3")
            Zoey.c "Oh for fuck sakes!"
            Rachel.c "That's alright babe. You need to squeeze the trigger, not pull it."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z278.mp3")
            Zoey.c "I know [Rachel.short_name]. My head's just all over the place."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z279.mp3")
            Zoey.c "Everything the last couple of days has just gone to shit."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z280.mp3")
            Zoey.c "At least it can't get much worse."
            stop sound channel "background" fadeout 2.0
            scene r211zoey17 with dissolve
            play sound "audio/sfx/rain2.ogg" channel "background" loop fadein 2.0
            $ voice("<volume 0.83>audio/voice/v024/zoey/z281.mp3")
            Zoey.c "Of. Fucking. COURSE!!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z282.mp3")
            Zoey.c "You've got to be kidding me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z283.mp3")
            Zoey.c "I need to start keeping my mouth shut."

            scene r211zoey18 with dissolve
            Rachel.c "Come here girlie."
            Rachel.c "Nothing that's happened is your fault."
            Rachel.c "It's all on me, [Zoey.short_name]."

            scene r211zoey19 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            Rachel.c "And I'm going to make every bit of it up to you."
            Rachel.c "I promise."

            scene r211zoey20 with dissolve
            Rachel.c "Now."
            Rachel.c "Focus."
            Rachel.c "Block out all the doubt."    

            scene r211zoey21 with dissolve
            Rachel.c "Shoot with your heart. Not with your eyes."
            Rachel.c "Your sheer will guides the bullet."
            Rachel.c "Trust the strength inside you."
            Rachel.c "It's always been there, [Zoey.c]."

            scene r211zoey22 with dissolve
            play sound "audio/sfx/gunshot2.ogg"
            n "The revolver angrily explodes to life again in her hands."
            n "Fire erupts once more from the black depths of the muzzle."
            n "It's pure violence finally unleashed by its new master."

            scene r211zoey23 with dissolve
            play sound "audio/sfx/gunhit.ogg"
            n "As if tied to a string, the bullet strikes her metal adversary dead center."
            n "Her aim so pure, so true, the remaining cans slightly quiver but remain standing."

            scene r211zoey24 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z284.mp3")
            Zoey.c "Boom!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z285.mp3")
            Zoey.c "See [Rachel.short_name]?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z286.mp3")
            Zoey.c "That's how a true gunslinger rolls baby!"

            scene r211zoey25 with dissolve
            Rachel.c "I knew you had it in you babe!"
            Rachel.c "I'm so proud of you... and kind of scared now to be honest."
            Rachel.c "You're officially one badass bitch hehe"
            Rachel.c "Come on. Training time is over."

            scene r212both with dissolve
            Rachel.c "Let's head inside and get changed. We really should get moving and hit the road."
            Rachel.c "Or, maybe we can stay for a little bit longer?"
            Rachel.c "I'm already pretty wet, but I bet I could get even wetter... "
    stop sound fadeout 2.0
    menu:
        "Try the luxury couch ({color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            call z04_2 from _call_z04_2
        "Better to stay dry":
            scene r212no1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z347.mp3")
            Zoey.c "It's tempting, but we better get changed before we get sick."
    stop sound fadeout 2.0
    scene r213 with dissolve
    $ Zoey.add_item("revolver")
    play music "audio/music/Demon Sound - Neon Heartbeat - A Song of Harmony (radio edit) v1.ogg" fadein 2.0
    n "The rain has finally stopped, leaving the air fresh and cool. The girls head back into the cabin, gathering dry clothes and whatever supplies they can scavenge."
    n "Every little task feels lighter now, the lingering warmth of the earlier moments making even mundane chores feel almost playful."

    scene r214 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z348.mp3")
    Zoey.c "As much as I love this cozy little 5-star cabin, [Rachel.short_name]..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z349.mp3")
    Zoey.c "I can't wait to get back to my own bed... though I wouldn't mind sharing it with you for a little while longer."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z350.mp3")
    Zoey.c "Just for, you know, quality control purposes."

    scene r215 with dissolve
    Rachel.c "Hehe, quality control huh? I can manage that."
    Rachel.c "Soon enough babe. Not much longer now. Then we can actually stretch out without worrying about mosquitoes or damp clothes."

    scene r216 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    n "They follow the river for a few miles, walking mostly in silence."
    n "The heat of the afternoon presses down on them, but the air between them is warm in a different way."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z351.mp3")
    Zoey.tc "Still feels a bit unreal... yesterday, today... everything."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z352.mp3") 
    Zoey.tc "I keep catching myself smiling whenever I glance at her. What is this feeling?"
    n "The shared rhythm of their steps, the subtle brush of shoulders, the faint scent of rain and each other, creates a quiet, comforting intimacy."

    scene r217 with dissolve
    n "Lost in thought, [Zoey.c]'s gaze stays glued to the ground just a few feet ahead as she drags herself through the seemingly endless fields."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z353.mp3")
    Zoey.tc "How much longer are we gonna be out here?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z354.mp3")
    Zoey.tc "My fucking feet hurt. I'm starving. I'm filthy. I'm exhausted."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z355.mp3")
    Zoey.tc "But I keep going for [Rachel.c]. Anyone else and I'd have bailed days ago."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z356.mp3")
    Zoey.tc "Still... she's hiding something. I can feel it. I need to know."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z357.mp3")
    Zoey.tc "Enough's enough. Time to get answers."
    n "Her patience snapping, [Zoey.c] comes to an abrupt halt and spins to confront [Rachel.c], ready to demand the truth."

    scene r218 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z358.mp3")
    Zoey.c "Alright, [Rachel.short_name], we stop here and you're going to... "

    scene r219 with dissolve
    play sound "audio/sfx/valeria_gasp.ogg"
    n "Before she can finish, [Rachel.c] clamps a hand over [Zoey.c]'s mouth, simultaneously shoving her toward the nearest cover."
    n "A flash of urgency in [Rachel.c]'s eyes tells [Zoey.c] this isn't a game anymore."

    scene r220 with dissolve
    play sound "audio/sfx/shush.ogg"
    Rachel.c "Shh."
    Rachel.c "We're here."
    Rachel.c "Take a slow look... but keep low. And absolutely no noise."

    scene r221 with dissolve
    play sound "audio/sfx/jeep1.ogg" fadein 2.0
    n "Peeking just over the edge of the boulder, [Zoey.c] finally sees the sprawling compound [Rachel.c] had warned her about."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z359.mp3")
    Zoey.c "Jesus, [Rachel.short_name]..."
    stop sound fadeout 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z360.mp3")
    Zoey.c "You weren't kidding. What the fuck is a military base doing out here in the middle of nowhere?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z361.mp3")
    Zoey.c "This is... unreal. How have they kept this hidden?"

    scene r222 with dissolve
    n "From behind the boulder, [Rachel.c]'s gaze hardens as two soldiers unload a heavy cargo crate from the back of their jeep."
    n "Her jaw tightens, eyes narrowing with a quiet fury that seems to simmer just beneath the surface."
    n "Pointing toward the cargo, she speaks through clenched teeth, her voice barely more than a growl."
    Rachel.c "I've been watching them for days."
    Rachel.c "They're digging in random spots, hauling things back here."
    Rachel.c "Most of it's old... relics... artifacts"
    Rachel.c "But they don't really know what they're actually looking for."

    scene r223 with dissolve
    Baker.c "Sargeant, you know as well as I do what's in that crate."
    Baker.c "The contents of that box are worth more than the lives of every single man out here in this godforsaken shit hole."
    Baker.c "If anything happens to it, you might as well shove that barrel in your mouth and give that trigger a pull."
    Baker.c "It'll be a much more pleasant death, compared to what the boss would have in store."
    Baker.c "Do I make myself clear son?"

    scene r224 with dissolve
    Sergeant.c "Sir! Yes sir!"
    Sergeant.c "Nothing gets past these doors! Sir!"
    Baker.c "Good to hear it soldier."
    Baker.c "At ease."

    scene r225 with dissolve
    play sound "audio/sfx/jeep1.ogg" fadein 2.0
    n "Saluting to the guard on duty, the Captain sets off in the waiting jeep."
    n "The remaining guard now the only obstacle in their way."
    stop sound fadeout 2.0
    scene r226 with dissolve
    play sound "audio/sfx/revolvercock.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z362.mp3")
    Zoey.c "Only one guy left, [Rachel.short_name]. Let's get this over with and get the fuck out of here!"
    n "Slowly rising from behind the boulder, [Zoey.c] levels the pistol, breath coming quick with adrenaline."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z363.mp3")
    Zoey.c "Bang, bang motherfucker. Let's go!"

    scene r227 with dissolve
    n "A firm hand clamps over [Zoey.c]'s on the grip; [Rachel.c] leans in, eyes hard as flint."
    Rachel.c "Easy there, cowboy."
    Rachel.c "Not so fast."

    scene r228 with dissolve
    Rachel.c "There's more than one way to skin a cat you know."
    Rachel.c "If there are more guards inside, they'll be out here the instant they hear the shot and then we're properly fucked."

    scene r229 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z364.mp3")
    Zoey.c "So what? We've got the jump on them. We'll take them by surprise. One by one."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z365.mp3")
    Zoey.c "This is our chance, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z366.mp3")
    Zoey.c "What other option do we have? 'Cause from my perspective... we have none."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z367.mp3")
    Zoey.c "It's now or never."

    scene r230 with dissolve
    play sound "audio/sfx/handdirt.ogg" fadein 0.2
    Rachel.c "Oh, my little gunslinger. Trust me on this one."
    Rachel.c "I have a fool-proof idea."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z368.mp3")
    Zoey.c "Right. Sorry, [Rachel.short_name], no offense, but look at where trusting you has got me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z369.mp3")
    Zoey.c "Crouched behind a rock, about to go toe-to-toe with some psycho private army."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z370.mp3")
    Zoey.c "Pretty sure this is the part where I die spectacularly."

    scene r231 with dissolve
    n "She rubs a smear of dirt across her cheek like war paint, the motion almost ritual."
    Rachel.c "Look, I know you. Hot-headed, big heart, fearless... all of it. Those bastards wouldn't last two minutes if you went full loose cannon."
    Rachel.c "But we only get one clean shot at this, alright?"
    Rachel.c "Brains over bullets this time, [Zoey.short_name]. Move quiet, move sharp, and follow my lead."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z371.mp3")
    Zoey.c "Fine. Brains it is. But if anyone sneezes at the wrong time, I can't promise I won't flip a table."
    Rachel.c "Then don't sneeze. Now breathe, and watch me."
    stop sound fadeout 2.0
    scene r232 with dissolve
    Rachel.c "Now, hard as you can, I want you to punch me in the face."

    scene r233choice with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z372.mp3")
    Zoey.c "You're joking right?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z373.mp3")
    Zoey.c "I could have sworn you just asked me to punch you in the face?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z374.mp3")
    Zoey.c "You can't be serious. THIS is your idea?"
    menu:
        "Punch her ({color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, 1)])
            play music "audio/music/Demon Sound - Neon Heartbeat - A Song of Harmony (radio edit) v1.ogg" fadein 2.0
            scene r233punch1 with dissolve
            Rachel.c "Yep. Fool-proof idea, [Zoey.short_name]... fool-proof."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z375.mp3")
            Zoey.c "Oh my god, I can't believe I'm actually considering this."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z376.mp3")
            Zoey.c "So, what happens after I deck you?"

            scene r233punch2 with dissolve
            n "Reaching up and gently touching [Rachel.c]'s cheek, [Zoey.c] continues."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z377.mp3")
            Zoey.c "Please don't tell me it gets crazier."
            Rachel.c "It's not crazy babe. It's necessary."
            Rachel.c "I'm going to distract mister army pants over there, while you sneak inside the compound and take back what's mine. Easy!"
            Rachel.c "Now stop whining and show me you mean it, give me something that looks real. Come on."

            scene r233punch3 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z378.mp3")
            Zoey.c "Oh, [Rachel.short_name]... I'm too tired to even argue with you anymore."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z379.mp3")
            Zoey.c "Fine. I'll do it. Just... give me a second to, you know, psych myself up."
            Rachel.c "Psych yourself up? What are you, in a beauty pageant?"
            Rachel.c "For fuck's sake, princess, just swing already! I'm the one getting hit here!!"

            scene r233punch4 with dissolve
            play sound "audio/sfx/damage4.ogg"
            n "Taking a deep breath, [Zoey.c] winds up her arm like she's seen in the movies and lets loose a surprisingly decent right hook, catching [Rachel.c] square on the cheek."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z380.mp3")
            Zoey.c "Oh my god, [Rachel.short_name]! I didn't mean... Are you okay?"

            scene r233punch5 with dissolve
            Rachel.c "Heh... I'm fine, sweetheart. Luckily you punch like a girl scout with a broken arm."
            Rachel.c "We're definitely gonna work on that form later."
            Rachel.c "Now focus. Wait for my signal, and when I say move, you move. Got it?"
            Rachel.c "Stay sharp, babe."

            scene r233punch6 with dissolve
            n "Steeling herself, [Rachel.c] drags her feet out from behind the boulder and stumbles into the open, arms hanging limp and face twisted in pain."
            scene r233punch7 with vpunch
            Sergeant.c "FREEZE!!"
            Sergeant.c "Stay where you are! Any sudden movements and I'll put a bullet in your skull!"

            scene r233punch8 with dissolve
            n "Continuing her performance [Rachel.c] collapses to the ground."
            Rachel.tc "Come on, you son of a bitch. Come closer get a good look."

            scene r233punch9 with dissolve
            Sergeant.c "Ma'am? Can you hear me?"
            n "Boots crunch against the dirt as the sergeant steps closer, rifle trained but cautious. He nudges [Rachel.c]'s shoulder with the tip of his boot."
            Sergeant.c "Hey, talk to me. You still breathing?"
            n "[Rachel.c] doesn't move. Her cheek rests against the cold ground, a faint trail of blood from her lip completing the illusion."

            scene r233punch10 with dissolve
            Sergeant.c "Damn... looks like you've been through hell."
            Sergeant.c "Still breathing, though. That's something."
            n "He lowers his weapon slightly, crouching beside her with a grunt."
            Sergeant.c "Alright, sweetheart. Let's wake you up and see what kind of story you've got for me, huh?"

            scene r233punch11 with dissolve
            play sound "audio/sfx/spell1.ogg"
            Rachel.c "Hnn...?"
            Rachel.c "I'm... awake. Thank you."
            Rachel.c "I'm so grateful you're here, sir. I... I went out to pick some berries and must've gotten lost."
            Rachel.c "Next thing I knew, I'd fallen into a ravine. I think I hit my head, everything's a blur after that."

            scene r233punch12 with dissolve
            n "The sergeant finally lowers his weapon, his voice softening as he crouches beside her."
            n "He offers a gloved hand, helping [Rachel.c] shakily to her feet."
            n "Pulling a cloth from his pocket, he starts wiping the dirt and dried blood from her cheek, unaware of her steady, calculating gaze beneath the act."
            Sergeant.c "You sure took a tumble, ma'am. Let's get that pretty face cleaned up before the bugs start biting."
            Sergeant.c "We'll get you back to base. You'll be safe there."

            scene r233punch13 with dissolve
            Rachel.c "Thank you so, so much, Sergeant."
            Rachel.c "I don't know what I would've done if you hadn't come along."
            Rachel.c "You don't mind if a helpless lady gives her hero a little hug, do you?"
            n "Embracing the soldier while keeping his back to [Zoey.c], [Rachel.c] gives the signal for her to make a run for the compound."

            scene r233punch14 with dissolve
            play sound "audio/sfx/footsteps3.ogg"
            n "Jumping to her feet, [Zoey.c] dashes across the clearing as [Rachel.c] continues her distraction."
            stop sound fadeout 2.0
            scene r233punch15 with dissolve
            n "Creeping towards the closest window, [Zoey.c] breathlessly thinks about her next move."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z381.mp3")
            Zoey.tc "Okay... just like she said. Quick and quiet."

            scene r233punch16choice with dissolve
            n "Despite the risky situation, a calmness washes over her."
            n "A feeling of control that she had never experienced before."
            n "Surprising even herself, she realized she wasn't scared."
            n "She was exhilarated."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z382.mp3")
            Zoey.tc "I'd better get inside before someone sees me... or I can help [Rachel.c]."
            stop sound fadeout 2.0
            menu:
                "Don't save ({color=8006d6}{i}+1 COR{/i}{/color}, {color=e60712}{i}-1 [Rachel.c]{/color}{/i})":
                    call z04_3 from _call_z04_3
                "Save ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
                    $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Rachel, CharacterType.ZOEY, 1)])
                    play music "audio/music/Demon Sound - Shadows Fear the Spark - Rock.ogg" fadein 2.0
                    scene r233punch16saveher1 with dissolve
                    n "The moment the guard unleashes his cock as [Rachel.c] drops to her knees, something inside [Zoey.c] snaps like a pulled trigger."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z405.mp3")
                    Zoey.tc "Oh for fuck's sake..."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z406.mp3")
                    Zoey.tc "Not with her. Not today. Not ever."
                    n "Snatching the nearest object, a jagged chunk of rock, she storms forward, eyes burning with a fury she didn't know she had."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z407.mp3")
                    Zoey.tc "Touch her like that again and I'll bury you."

                    scene r233punch16saveher2 with dissolve
                    play sound "audio/sfx/damage5.ogg"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z408.mp3")
                    Zoey.c "Get that filthy thing away from her!"
                    n "The sickening crack of the rock hitting his skull sounds disturbingly close to a watermelon bursting on concrete."
                    n "The guard collapses instantly, crumpled at [Zoey.c]'s feet silent and still."
                    Rachel.c "{i}(breathless whisper){/i} Damn, [Zoey.short_name]..."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z409.mp3")
                    Zoey.c "He doesn't get to put his hands or anything else on you. Not while I'm here."

                    scene r233punch16saveher3 with dissolve
                    Rachel.c "Jealous much?"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z410.mp3")
                    Zoey.c "Call it whatever you want. He crossed a line, I broke his head."

                    scene r233punch16saveher4 with dissolve
                    play sound "audio/sfx/kiss1.ogg"
                    Rachel.c "Haha... MWAH!... my hero!"

                    scene r233punch16saveher5 with dissolve
                    Rachel.c "I'm fine babe. Let's move."
                    Rachel.c "... and thanks."

                    scene r233punch16saveher6 with dissolve
                    Rachel.c "You know, you were really brave back there."
                    Rachel.c "Makes me kind of horny seeing you like that hehe"
                    Rachel.c "I'm starting to really enjoy this side of you!"

                    scene r233punch16dontsave27bothcontuniue with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z411.mp3")
                    Zoey.c "Alright, enough messing around. Focus [Rachel.short_name]."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z412.mp3")
                    Zoey.c "I thought I heard voices a couple minutes ago. Sounds like other side of this wall."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z413.mp3")
                    Zoey.c "If I was gonna guess, I'd say that's where your treasure is."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z414.mp3")
                    Rachel.c "Lead the way babe. Right behind you."

        "I've got this ({color=e60712}{i}-1 [Rachel.c]{/color}{/i})":
            call z04_4 from _call_z04_4
    stop music fadeout 2.0
    scene r233zoeytit29sexnosexend with dissolve
    play music "audio/music/Demon Sound - Neon City.ogg" fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z585.mp3")
    Zoey.c "What are we looking at?"
    
    scene r234 with dissolve
    Rachel.c "I'm not exactly sure."
    Rachel.c "Soldier boy there doesn't seem too happy about something."
    Rachel.c "Not sure what the deal with the other guy is."
    Rachel.c "Looks like he's about to shit his pants though."

    scene r235 with dissolve
    Baker.c "The boss's patience is wearing thin, Doctor [Mendes.c]."
    Baker.c "She expects results and expects them soon."
    Baker.c "We've retrieved everything you said you needed to make this work."
    Baker.c "... NOW MAKE IT WORK!!"

    scene r236 with dissolve
    Mendes.c "Make it work? Make it work?!"
    Mendes.c "Do you fools have any idea what you're even holding here?!"
    Mendes.c "This isn't fixing a busted radio, this is centuries of knowledge we barely understand!"
    Mendes.c "The artifacts arrived less than an hour ago and you already want answers?!"
    Mendes.c "I need time. Precision. One wrong interpretation and everything, YEARS of research goes up in flames!"
    Mendes.c "But of course, you wouldn't care. All you do is bark orders like a trained mutt."
    Baker.c "Not my concern, doc. We all have a job to do. I suggest you do yours."
    n "With that, [Baker.c] exits the tent, leaving the doctor trembling with fury, jaw clenched and eyes burning."

    scene r237 with dissolve
    Rachel.c "Hear that?"
    Rachel.c "The artifacts. THAT'S what we're after [Zoey.short_name]."
    Rachel.c "We're so close now. We can't let these motherfuckers succeed at whatever they're doing, trust me."        
    scene r238 with dissolve
    Rachel.c "Come on. Follow my lead."
    Rachel.c "Lay low and keep quiet."
        
    scene r239 with dissolve
    play sound "audio/sfx/crackling.ogg"
    n "Crawling inch by inch, the girls gradually close the distance between themselves and the remaining researcher."
    n "Daylight, now faded, providing the cover they needed as they approached their target."
        
    scene r240 with dissolve
    Rachel.c "You still with me back there?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z586.mp3")
    Zoey.c "Yeah. Of course."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z587.mp3")
    Zoey.c "What's the plan [Rachel.short_name]?"
        
    scene r241 with dissolve
    Rachel.c "I'm going to have a little chat with doctor nerd over there."
    Rachel.c "Hang tight. This won't take long."
        
    scene r242 with dissolve
    n "As light and quiet as a feather [Rachel.c] sneaks up behind the oblivious doctor."
    n "Her every move calculated and perfected."

    scene r243 with vpunch
    play sound "audio/sfx/damage.ogg"
    n "Slamming the radio into the back of his skull, the doctor stumbles forward, dazed at the sudden impact."

    scene r244 with dissolve
    n "Giving him no time to recover, [Rachel.c] spins him around, grabbing his throat with remarkable strength."
    Rachel.c "Not a fucking sound you piece of shit."
    Rachel.c "One little squeeze and I can pop your head off your shoulders. Understood?"
    Rachel.c "Now where are the artifacts?"
    Rachel.c "You've got about two seconds."

    scene r245 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z588.mp3")
    Zoey.c "Umm... [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z589.mp3")
    Zoey.c "These artifacts... look something like this?"

    scene r246 with dissolve
    Mendes.c "No! Don't touch that!"
    Mendes.c "You don't understand what you're dealing with!"
        
    scene r247 with dissolve
    $ Zoey.add_item("ancientmap")
    play sound "audio/sfx/grab3.ogg"
    Rachel.c "Grab it [Zoey.short_name]."
    Rachel.c "I don't think YOU understand what you're dealing with doc... more specifically, ME."
    Rachel.c "I'm looking for the ring, tell me where is it?"
    Rachel.c "I'm losing my patience here. Spit it out before I end your miserable existence."
        
    scene r248 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    Mendes.c "There! Over there in the tent!"
    Mendes.c "Please, just leave me be!"
        
    scene r249 with vpunch
    play sound "audio/sfx/damage.ogg"
    Rachel.c "You fucking coward."
    n "Striking the doctor with all her might, the crisp cracking sound of his now broken jaw a telling sign that he won't be waking up anytime soon."
        
    scene r250 with dissolve
    Rachel.c "Come on [Zoey.c]."
    Rachel.c "We got to do this fast."
        
    scene r251 with dissolve
    play sound "audio/sfx/search2.ogg" fadein 2.0
    n "[Rachel.c] immediately starts searching through the endless papers, maps and trinkets laying around the tent."
    n "An internal monologue ongoing with every item she sees."
    Rachel.c "Nope. Not it."
    Rachel.c "Not there... "
    Rachel.c "... junk... "
    n "[Zoey.c] scans the tent, trying to find anything out of place. Trying to help as best she can."
    stop sound fadeout 2.0
    scene r252 with dissolve
    n "Approaching a small desk against the wall, she spies a variety of documents and ledgers."
    n "Some of the papers look extremely old and weathered, while others, brand new and emblazoned with the words HedonTerra. PRIVATE."
    n "An older piece grabs her attention."

    scene r253 with dissolve
    $ Zoey.add_item("letter2")
    $ Zoey.add_item("manuscript")
    play sound "audio/sfx/paper.ogg"
    n "Though written in Spanish, [Mendes.c]'s hand written notes provide translation to a few of the entries."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z590.mp3")
    Zoey.tc "Ship's manifest... 1790... Captain Enrique Lopez."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z591.mp3")
    Zoey.tc "... orders to proceed with extreme prejudice..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z592.mp3")
    Zoey.tc "... all crew and passengers disposable..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z593.mp3")
    Zoey.tc "... treasure of our queen close at hand..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z594.mp3")
    Zoey.tc "... she must feed..."

    scene r254 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z594a.mp3")
    Zoey.tc "Treasure of our queen?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z595.mp3")
    Zoey.tc "The hell is going on here?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z596.mp3")
    Zoey.tc "All seems a bit of overkill for a treasure hunt."

    scene r255 with dissolve
    n "Searching the chest adjacent to [Rachel.c], she spies another older piece of parchment, gingerly unrolling and exposing its secrets."
        
    scene r256 with dissolve
    play sound "audio/sfx/grab2.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z597.mp3")
    Zoey.c "Umm... [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z598.mp3")
    Zoey.c "I don't see anything that looks like an artifact, but I'm pretty sure I found a treasure map!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z599.mp3")
    Zoey.c "There's even a key rolled up with it. Because of course there is."
        
    scene r256 with dissolve
    n "Completely consumed with her own search, [Rachel.c] simply grunts as she tosses papers and books aside."
    Rachel.c "Take both. Not what we're looking for though."
    Rachel.c "Keep looking."
        
    scene r257 with dissolve
    $ Zoey.add_item("bronze_key")
    $ voice("<volume 0.83>audio/voice/v024/zoey/z600.mp3")
    Zoey.tc "This better come in handy."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z601.mp3")
    Zoey.c "What EXACTLY are we looking for again?"
    Rachel.c "A ring, [Zoey.short_name]. A very important ring. Everything depends on us finding it."

    scene r257a with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z602.mp3")
    Zoey.c "Right. A ring. Because it's not like anything around here is clearly labeled 'Ancient World-Ending Artifact'."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z603.mp3")
    Zoey.c "You could at least pretend you hear me once in a while, y'know?"
    Rachel.c "Sorry, sorry. I'm focused. We don't have much time here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z604.mp3")
    Zoey.c "Yeah? Well I'm focused too. Focused on not getting shot while you ignore literally everything I say."
    Rachel.c "*sigh* Look just grab anything that looks remotely important. I'll take this side."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z605.mp3")
    Zoey.c "Fine. But if something jumps out at me again, I'm shoving YOU in front of it."
        
    scene r258 with dissolve
    play sound "audio/sfx/paper.ogg"
    n "Flipping through one of the journals, [Zoey.c] studies the pictures contained within."
    n "Though again written in Spanish, the terrible images before her required no translation."
    n "Pictures of tormented sailors, their skin appearing to be on fire."
    n "Images of men tearing their eyes out with bare hands."
    n "Page after page of twisted, tormented agony."
    n "A final picture of a woman standing in a pool of blood. A wicked smile on her face as she observes the bodies piled around her." 
        
    scene r259 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z606.mp3")
    Zoey.c "[Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z607.mp3")
    Zoey.c "There's some seriously messed up stuff in these books."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z608.mp3")
    Zoey.c "What are these guys after?" 
    Rachel.c "(under her breath) The same thing I'm after."

    scene r260 with dissolve
    n "[Rachel.c] notices a larger volume appearing to have been bookmarked."
    n "Flipping open the heavy tome, her eyes widen in anticipation."
    n "Reaching down, she tentatively moves her hand toward the small ring."

    scene r261 with dissolve
    play sound "audio/sfx/spell3.ogg"
    Rachel.tc "There it is."
    n "Lightly grabbing the ring between her thumb and finger, it immediately illuminates at her touch."
    n "It's warmth somehow providing a feeling of safety and comfort in the darkening night." 
    Rachel.tc "{i}(whispering){/i} Fucking finally."

    scene r262 with dissolve
    Rachel.tc "Welcome home baby sis."

    scene r263 with dissolve
    play sound "audio/sfx/jeep1.ogg"
    n "Arriving back at the compound and discovering the main gate empty."
    n "Realization quickly dawns on [Baker.c] that they've been compromised."
    stop sound fadeout 2.0
    scene r264 with dissolve
    Baker.c "Attention all squads!"
    Baker.c "Code Black! Repeat, code black!"
    Baker.c "Compound has been compromised."
    Baker.c "Find and secure the asset at all costs!"
    Baker.c "Move! Move! Move!"
        
    scene r265 with vpunch
    n "Hearing the commotion outside, [Zoey.c] grabs [Rachel.c] and urgently tries to pull her away."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z609.mp3")
    Zoey.c "[Rachel.short_name]! [Rachel.c]!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z610.mp3")
    Zoey.c "Come on! We gotta go!"

        
    scene r266 with dissolve
    n "[Zoey.c]'s voice cuts through the chaos like a blade, her tone dripping with frustration and exhaustion."
    n "But [Rachel.c] doesn't move, her glare locked on the frantic swarm of soldiers outside, fury boiling behind her eyes."
    n "Her body trembles, not from fear, but from barely contained violence, mind consumed by the hunger for revenge."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z611.mp3")
    Zoey.c "Seriously?! We don't have time for your revenge-fueled staring contest!"
    n "[Rachel.c] snaps out of the trance at last, casting one final murderous look into the distance."
    Rachel.tc "This is not over yet, you fucks."
    stop sound channel "background" fadeout 2.0
    scene r267 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    Rachel.c "Run [Zoey.c]... and don't look back!"
    play sound "audio/sfx/run.ogg"
    Rachel.c "GO!!"
    n "Branches whip past them as they sprint into the darkness, direction meaningless compared to the roar of panic behind them."
    n "The forest swallows their footsteps, adrenaline drowning out the burn in their lungs."
    Rachel.c "Move, move, move [Zoey.short_name]!"
    Rachel.c "Don't slow down now!"
    stop sound fadeout 2.0
    scene r268 with dissolve
    n "Finally, [Zoey.c]'s legs give a violent tremor, her body screaming for a break."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z612.mp3")
    Zoey.c "{i}(panting){/i} That's it [Rachel.c]... no more..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z613.mp3")
    Zoey.c "I'm fucking gassed."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z614.mp3")
    Zoey.c "Just a couple minutes. Let me catch my breath."

    scene r269 with dissolve
    Rachel.c "{i}(panting){/i} No, you're right [Zoey.short_name]..."
    Rachel.c "We should be good."
    Rachel.c "No way those assholes followed us through the dark. They're organized but not stupidly suicidal."

    scene r270 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z615.mp3")
    Zoey.c "Finally, a bit of good news."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z616.mp3")
    Zoey.c "Maybe we can finally go the hell home now, hey?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z617.mp3")
    Zoey.c "By the way, did you find whatever was so important back there?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z618.mp3")
    Zoey.c "Because honestly, babe, I'm sick of sprinting through forests like some wanted fugitive."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z619.mp3")
    Zoey.c "You're seriously testing how much I love you with this constant running."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z620.mp3")
    Zoey.c "Like, I get adventure and whatever, but this is insane."

    scene r271 with dissolve
    play sound "audio/sfx/gunshot3.ogg"
    n "The crack of gunfire explodes through the woods."
    n "A nearby tree erupts inches from [Zoey.c]'s face, showering her with splintered bark."

    scene r272 with dissolve
    play sound "audio/sfx/gunshot4.ogg"
    n "Two more blasts in quick succession strike precariously close to her head."
    Rachel.c "Down! Get down!"
    Rachel.c "They're still on us!"
        
    scene r273 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z621.mp3")
    Zoey.c "Jesus [Rachel.c]! What the fuck is going on?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z622.mp3")
    Zoey.c "These guys aren't looking to have a chat! They're out to fucking kill us!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z623.mp3")
    Zoey.c "What's so important? Why are they still after us?"
        
    scene r274 with dissolve
    Rachel.c "This. This ring. This is why they're after us."
    Rachel.c "Oh, and maybe because we just casually walked into their top-secret fortress and turned two of their guards into floor decorations."
    Rachel.c "When we get out of this and we will I'll explain everything."
    Rachel.c "Right now? I need you to dig deeper than you ever have and show these bastards they picked the wrong bitch to hunt."
        
    scene r275 with dissolve
    play sound "audio/sfx/gunshot4.ogg"
    n "Bullets shred the old bark around them, each impact sending splinters whipping through the air."
    n "[Zoey.c]'s chest heaves with adrenaline, fear, and irritation bleeding together."
    n "Her mind darkens, quieting into a cold, instinctual focus."

    scene r276 with dissolve
    play sound "audio/sfx/gunshot2.ogg" loop
    n "As the barrage pauses for a precious heartbeat, she bursts from cover and empties the revolver with ruthless precision."
    n "A shrill scream cuts through the night as one of her shots finds flesh."
    stop sound fadeout 2.0
    scene r277 with dissolve
    play sound "audio/sfx/run.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z624.mp3")
    Zoey.c "Now's our chance!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z625.mp3")
    Zoey.c "Let's go!!"
    stop sound fadeout 2.0
    scene r278 with dissolve
    play sound "audio/sfx/gunrifle.ogg"
    n "Muzzle flashes strobe between the trees as more fire erupts around them."
    n "The thick darkness of the forest turns every shot into guesswork and desperation."

    scene r279 with dissolve
    Global2.c "Base, this is [Global2.c]!"
    Hq.c "Go ahead [Global2.c]."
    Global2.c "We lost visual, Base. It's pitch black. Zero visibility."
    Global2.c "Target's armed. Global 4 is down. Repeat, Global 4 down."
    Hq.c "Roger. Relay your position and sweep the sector."
    Global2.c "They're south of the cave, heading north. Continuing pursuit."

    scene r280 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    n "Heartbeats hammering in sync, the two girls stumble through the riverbed, hand in hand."
    n "Breathless and shaking, the pitch-black forest swallows them whole."
    stop sound fadeout 2.0
    scene r281 with dissolve
    Rachel.c "You were so brave back there..."
    Rachel.c "Not just for yourself, but for me too."
    Rachel.c "Now... I know I can trust you with everything I've been holding inside..."        
    scene r282 with dissolve
    Rachel.c "Before that... we need to get a fire going. Just to breathe, feel a little safe."
    Rachel.c "I think we lost them... they're blind in this pitch-black forest."
    Rachel.c "I'm sorry... for dragging you into all this..."
        
    scene r283 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z626.mp3")
    Zoey.c "[Rachel.short_name]. Look at me."
        
    scene r284 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z627.mp3")
    Zoey.c "I swear, I can't believe I'm saying this..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z628.mp3")
    Zoey.c "Even if I had known about every headache, every bullet, every panic attack."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z629.mp3")
    Zoey.c "I STILL would've followed you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z630.mp3")
    Zoey.c "Don't ask me why... maybe I hate myself... or maybe I just stupidly love you THAT much."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z631.mp3")
    Zoey.c "Someone has to keep your reckless ass alive."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z632.mp3")
    Zoey.c "So shut up with the guilt."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z633.mp3")
    Zoey.c "You stay put. I'll get wood and stones before I start regretting this even more."

    scene r285 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    n "After a short walk, [Zoey.c] reaches a small clearing, perfect for gathering wood and stones."

    scene r286 with dissolve
    n "As she steps deeper inside, the humid air shifts into a sudden, unnatural chill."

    scene r287 with dissolve
    n "A strangely carved stone catches her eye, old, ancient, almost ritualistic."
  
    scene r288 with dissolve
    n "Passing beneath the stone's shadow, a prickle runs down her spine, as if unseen eyes are tracking her every move."

    scene r289 with dissolve
    n "[Zoey.c] shakes the feeling off and quickly starts gathering wood."

    scene r290 with dissolve
    n "A cold breeze sweeps through the forest, rustling the leaves as if the entire woods draw a breath."

    scene r291 with dissolve
    play sound "audio/sfx/damage4.ogg"
    Global3.c "Target secured."
    n "A blinding flash. A spike of pain. Then—nothing but darkness."
        
    scene r292 with dissolve
    Global3.c "Come in [Hq.c]. We found one just outside the cave."
    Global3.c "No sign of the other."
    Global3.c "She may not have made it after our first encounter."
    Global3.c "Please advise. Over."
    Hq.c "Good work [Global3.c]. Search the area for the asset then bring her back to camp."
    Hq.c "Double time."
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    scene r293 with dissolve
    play music "audio/music/horror.ogg" fadein 2.0
    play sound "audio/sfx/warehouse1.ogg" channel "background" loop fadein 2.0
    n "Oppressive silence lingered all around her."

    scene r294 with dissolve
    n "The rope around her wrists cuts off the circulation to her hands."

    scene r295 with dissolve
    n "The blow to her head left swirling patterns of stars behind her closed eyes."

    scene r296 with dissolve
    play sound "audio/sfx/lighton2.ogg"
    n "Even in her semi-conscious state, she sensed movement and light."

    scene r297 with dissolve
    n "A firm hand grabbed her chin, jerking her now throbbing head upwards."

    scene r298 with dissolve
    Baker.c "Wake up! Sleep time is over."
    Baker.c "Time for some answers."

    scene r299 with dissolve
    n "Whether from anger or fear, [Zoey.c] glared at her captor through hazy eyes."

    scene r300 with dissolve
    play sound "audio/sfx/taperemove.ogg"
    n "The soldier ripped the tape off her mouth in one painful motion."
    Baker.c "Let's get this over with."

    scene r301 with dissolve
    Baker.c "Looks like you took quite a hit."
    Baker.c "Not pleasant, huh?"

    scene r302 with dissolve
    Baker.c "Listen carefully. I don't say things twice."
    Baker.c "You're going to tell me what you took, where you hid it, and who else knows."
    Baker.c "If I get the sense you're holding something back, I promise... you'll regret ever being born."
    Baker.c "My men have been out here for weeks, tired, frustrated, on the edge of snapping."
    Baker.c "If they find out you made our job harder..."
    Baker.c "They won't ask questions. They won't bother with pleasantries."
    Baker.c "So open your mouth and start talking."
    stop sound channel "background" fadeout 2.0
    scene r303 with dissolve
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    Rachel.tc "She is inside... hurting. Because of them."
    Rachel.tc "Breathe... keep it together. Get in, get her out."
    Rachel.tc "Make them wish they never touched her."

    scene r304 with dissolve
    play sound "audio/sfx/crackling.ogg"
    Rachel.c "Hi boys."
    Rachel.c "Looking for me?"

    scene r305 with hpunch
    Soldier3.c "FREEZE!"
    Soldier3.c "Get down on your knees!"

    scene r306 with dissolve
    Rachel.c "Easy, easy there fellas."
    Rachel.c "Is that really how you..."

    scene r307 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "...talk to a lady?"
    scene r308 with dissolve
    Rachel.tc "Easy... focus. Don't blow their brains out by accident."
    Rachel.tc "Deep breath... aaand... mine."
    Rachel.c "Oh, look at that."
    Rachel.c "Two big, scary soldiers. Frozen like mannequins."
    Rachel.c "Adorable."

    scene r309 with dissolve
    Rachel.c "You really thought YOU were hunting someone, huh?"
    Rachel.c "Surprise. You're prey."
    stop sound fadeout 2.0
    scene r310 with dissolve
    Rachel.c "Guns, explosives, attitude... and yet here you are."
    Rachel.c "Drooling. Helpless."
    Rachel.c "Tell me, does the humiliation sting? I hope so."

    scene r311 with dissolve
    Rachel.c "And what do we usually do with troublemakers, boys?"
    Rachel.c "Anyone? No?"
    Rachel.c "That's alright..."
    Rachel.c "Because now..."
    Rachel.c "... you two belong to me. So I'll decide what we do."


    scene r312 with dissolve
    play sound "audio/sfx/fingersnap.ogg"
    Rachel.c "We."
    Rachel.c "..."
    Rachel.c "Shoot."
    stop sound channel "background" fadeout 2.0
    scene r313 with hpunch
    play sound "audio/sfx/warehouse1.ogg" channel "background" loop fadein 2.0
    n "From outside, [Baker.c] hears distant noises and tenses immediately."
    n "He draws his knife, ready to confront the source."
    Baker.c "What the... move, damn it!"


    scene r314 with dissolve
    n "Like statues in the park, neither trooper flinches at the barked command."
    n "Their eyes glow with an unnatural blue fire. Their fingers gingerly rest on their triggers."
    Baker.c "Goddamn it you two! Quick fucking around or I'll gut you myself!"

    scene r315 with dissolve
    Rachel.c "Well, well... fancy meeting you here, Captain."

    scene r316 with dissolve
    play sound "audio/sfx/fear.ogg"
    n "Still unable to properly focus, [Zoey.c] recognizes the voice, but can't fully comprehend what she's seeing."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z634.mp3")
    Zoey.c "(faintly) [Rachel.short_name]?"

    scene r317 with dissolve
    play sound "audio/sfx/fingersnap.ogg"
    Rachel.c "Light him up boys!"

    scene r318 with vpunch
    n "In one quick motion [Baker.c] shields himself behind [Zoey.c]. His knife pressing hard on her carotid artery."
    Baker.c "Not so fast, you freak. One wrong move and she'll be dead before you even blink."
    Baker.c "Think carefully about your next move."

    scene r319 with dissolve
    Rachel.c "You know what [Baker.c]?"
    Rachel.c "There's only one thing I hate more than a coward."

    scene r320 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "Actually... "

    scene r321 with dissolve
    Rachel.c "... there's nothing I hate more than a coward!"

    scene r322 with dissolve
    play sound "audio/sfx/drop1.ogg"
    n "With that, [Baker.c]'s knife flies from his hand as if magnetized. His body pushed away from where [Zoey.c] remains sitting."

    scene r323 with dissolve
    Rachel.c "(softly whispering) Hey. Easy cute eyes. I'm here."
    Rachel.c "Gimme a second. I need a little word with Captain [Baker.c] here."

    scene r324 with dissolve
    play sound "audio/sfx/clothtight.ogg"
    play audio "audio/sfx/choking1.ogg"
    Rachel.c "Now, you steamy bag of dog shit."
    Rachel.c "What to do with you."
    Rachel.c "I wouldn't be as angry as I am if you were just after me, but you had to go and bring my best girl into it as well."
    Rachel.c "And, to make the best of it, you had the audacity to put a knife to her throat!?"
    Rachel.c "Right in front of me... tsk tsk tsk Captain."
    Rachel.c "What were you thinking?"
    stop sound fadeout 2.0
    scene r325 with dissolve
    Baker.c "You don't scare me."
    Baker.c "Do your fucking worst!"

    scene r326 with dissolve
    Rachel.c "My worst?"
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "Hahaha Oh Captain, even a jar head like you should know better than to tell a... what was it?"
    Rachel.c "... a freak, to do her worst."
    Rachel.c "But seeing as you clearly have no idea what I'm capable of... I think I will do just that."
    stop sound fadeout 2.0
    scene r327 with dissolve
    play sound "audio/sfx/fall2.ogg"
    Rachel.c "It's really not nice to call people names, Captain [Baker.c]. Especially when you don't know who you're dealing with."

    scene r328 with dissolve
    n "Kneeling in front of [Zoey.c], [Rachel.c] enfolds her hands like an anchor, eyes glowing with a quiet, dangerous calm."
    Rachel.c "Stay with me. Breathe."

    scene r329 with dissolve
    play sound "audio/sfx/knife1.ogg"
    Rachel.c "Hold still, babe. This'll be over quick."
    Rachel.c "I won't let them touch you. Not tonight. Not ever."

    scene r330 with dissolve
    Rachel.c "Sorry I took so long. I had to deal with a few obstacles along the way."

    scene r331 with dissolve
    play sound "audio/sfx/ropecut1.ogg"
    Rachel.c "My turn to save your ass this time, huh?"
    Rachel.c "But remember this, if anyone thinks they can ever come between us again, they'll learn the cost of that mistake."
    Rachel.c "I don't just protect people I care about. I make sure nothing that hunts them ever stands up again."
    Rachel.c "Now let's get you out of those cuffs and the hell out of here."

    scene r332 with dissolve
    n "Staring silently at [Zoey.c], she waits for something, anything, from her shocked best friend."

    scene r333 with dissolve
    n "As if in a daze, [Zoey.c] looks down at [Rachel.c]."
    n "Not really looking at her, rather looking through her."

    scene r334 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z635.mp3")
    Zoey.c "I... I... where did you even learn to do all of this?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z636.mp3")
    Zoey.c "Those soldiers... they just stopped. Like puppets."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z637.mp3")
    Zoey.c "And you didn't even blink."

    scene r335 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z638.mp3")
    Zoey.c "I'm so confused..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z639.mp3")
    Zoey.c "You sound like you, but you don't feel like you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z640.mp3")
    Zoey.c "There's something... different. Something cold."

    scene r336 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z641.mp3")
    Zoey.c "I don't know what you are right now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z642.mp3")
    Zoey.c "You show up glowing, talking like you own the place, like you could snap those guys in half..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z643.mp3")
    Zoey.c "That's not the girl I know."
    scene r337 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z644.mp3")
    Zoey.c "I... don't know who you are."
    Rachel.c "...[Zoey.c]. It's still me. I swear."
    Rachel.c "I'm just... more than I was."
    Rachel.c "I told you I'd protect you. This is what that looks like."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z645.mp3")
    Zoey.c "You're scaring me..."
    Rachel.c "...Good. Let THEM be scared of me. But not you."
    Rachel.c "Never you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z646.mp3")
    Zoey.c "Then explain... before I can't look at you at all."

    scene r338 with dissolve
    n "Behind them, the two remaining soldiers collapse to the ground, unconscious as [Rachel.c] withdraws her power."
    n "A heavy silence settles over the room once again."

    scene r339 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    n "[Rachel.c] gently holds [Zoey.c]'s hand and places a warm kiss on it."

    scene r340 with dissolve
    Rachel.c "Yes you do. You know me."

    scene r341 with dissolve
    Rachel.c "It's me babe. [Rachel.c]."

    scene r342 with dissolve
    Rachel.c "And I promise that as long as there's breath in my body, I'll be here to protect you."

    scene r343 with dissolve
    Rachel.c "{i}(whispering){/i} Forever."

    scene r344 with dissolve
    play sound "audio/sfx/longkiss.ogg"
    Rachel.c "I love you [Zoey.c]."
    stop sound fadeout 2.0
    scene r345choice with dissolve
    n "With a seductive glint in her eyes, [Rachel.c] asks in a husky voice..."
    Rachel.c "So... maybe it's time for some payback?"
    Rachel.c "Captain [Baker.c] owes you an apology, maybe we can 'motivate' him to give one."
    Rachel.c "Or we can get the hell out of here."
    Rachel.c "I'm game for either option. What do you say?"
    stop music fadeout 2.0
    menu:
        "Get Out ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Rachel, CharacterType.ZOEY, 1)])
            play music "audio/music/Demon Sound - Leaves on Our Skin V2.ogg" fadein 2.0
            scene r345no1 with dissolve
            play sound "audio/sfx/hug1.ogg" fadeout 2.0
            $ voice("<volume 0.83>audio/voice/v024/zoey/z647.mp3")
            Zoey.c "{i}(exhales shakily){/i} Oh God..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z648.mp3")
            Zoey.c "[Rachel.short_name]... it's really you."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z649.mp3")
            Zoey.c "You came back. You actually came back for me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z650.mp3")
            Zoey.c "I thought I was done. I thought I'd never see you again."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z651.mp3")
            Zoey.c "{i}(laughs nervously){/i} My heart's still racing like crazy..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z652.mp3")
            Zoey.c "As for him?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z653.mp3")
            Zoey.c "Fuck him. Let him figure out his own mess."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z654.mp3")
            Zoey.c "Take me out of here. Please."

            scene r345no2 with dissolve
            Rachel.c "Anything you want, babe."
            Rachel.c "I'm not letting anyone touch you again."
            Rachel.c "You're safe now. With me."
            Rachel.c "Let's go."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z655.mp3")
            Zoey.c "Just... don't let go, okay?"
            Rachel.c "Not a chance."
            stop music fadeout 2.0
        "Demand Apology ({color=8006d6}{i}+1 COR{/color}{/i})":
            call z04_5 from _call_z04_5

    stop sound channel "background" fadeout 2.0
    scene r346 with dissolve
    play music "audio/music/Demon Sound - Leaves on Our Skin V2.ogg" fadein 2.0
    play sound "audio/sfx/wind4.ogg" channel "background" loop fadein 2.0
    n "[Zoey.c] steps out of the warehouse, pulling in the first breath of fresh air that doesn't sting or taste like fear."
    n "As her eyes adjust, something glints faintly in the dirt just ahead."

    scene r347 with dissolve
    play sound "audio/sfx/grab3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z664.mp3")
    Zoey.tc "...No way."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z665.mp3")
    Zoey.tc "My bracelet."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z666.mp3")
    Zoey.tc "Guess I dropped it when they hauled me in."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z667.mp3")
    Zoey.tc "Feels like forever since she gave me this..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z668.mp3")
    Zoey.tc "And now she has powers. Secrets."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z669.mp3")
    Zoey.tc "Just what else are you hiding from me, [Rachel.c]...?"

    scene r348 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    n "The girls slip back into the vast, pitch-black forest, quiet, armed, and alert. Every step careful."
    Rachel.c "The cave should be just north of here."

    scene r349 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z670.mp3")
    Zoey.c "Okay, hold up"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z671.mp3")
    Zoey.c "We seriously need to talk about what happened back there."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z672.mp3")
    Zoey.c "Your eyes, the static in the air... the soldiers freezing like puppets."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z673.mp3")
    Zoey.c "[Rachel.c], what the hell is going on?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z674.mp3")
    Zoey.c "Please tell me you're still... human."

    scene r350 with dissolve
    Rachel.c "I am. I swear."
    Rachel.c "But it's... complicated. A lot more complicated than I ever wanted."
    Rachel.c "When we find my sister, I'll explain everything. No secrets. I promise."

    scene r351 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z675.mp3")
    Zoey.c "[Rachel.short_name]!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z676.mp3")
    Zoey.c "What. The. Actual. Hell. Is. That?!"

    scene r352 with dissolve
    play sound "audio/sfx/crackling.ogg"
    Rachel.c "If I had to guess, I'd say it's a..."

    scene r353 with dissolve
    play sound "audio/sfx/gunhold.ogg"
    Rachel.c "Yep! Knew it."
    Rachel.c "An old Spanish flintlock."
    Rachel.c "This thing is ancient... but still loaded."
    Rachel.c "Check it out!"

    scene r354 with dissolve
    $ Zoey.add_item("spanishflintlock")
    $ voice("<volume 0.83>audio/voice/v024/zoey/z677.mp3")
    Zoey.c "Um... yeah. Ancient."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z678.mp3")
    Zoey.c "Don't you think it's even a little weird that an old Spanish gun is just lying in the dirt out here, in the middle of nowhere?"

    scene r355 with dissolve
    Rachel.c "Not just the gun, [Zoey.short_name]."
    Rachel.c "Come here, look at this."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z679.mp3")
    Zoey.c "Jesus— wait... Is that a... is it real?"

    scene r356 with dissolve
    play sound "audio/sfx/grab3.ogg"
    Rachel.c "Yeah... that's a real skeleton."
    Rachel.c "And judging by the decay, he's been here for a {i}very{/i} long time."
    Rachel.c "And apparently he was clinging to this letter like it mattered more than living."
    Rachel.c "Here. Take a look."

    scene r357 with dissolve
    $ Zoey.add_item("letter1")
    play sound "audio/sfx/paper.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z680.mp3")
    Zoey.c "It's all in Spanish. A bit different than the stuff we saw back in that tent."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z681.mp3")
    Zoey.c "I can probably translate some of it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z682.mp3")
    Zoey.c "... day after day... oppressive heat..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z683.mp3")
    Zoey.c "... restless crew, unhappy... strange noises at night..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z684.mp3")
    Zoey.c "... more men missing again this morning... fear spreading..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z685.mp3")
    Zoey.c "... captain forcing us... something unholy..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z686.mp3")
    Zoey.c "{i}(whispering){/i} ...We never should've come here..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z687.mp3")
    Zoey.c "Seriously, [Rachel.short_name]... what the hell is this?"

    scene r358 with dissolve
    Rachel.c "I'd say it's nothing. People back then were crazy superstitious."
    Rachel.c "A little wind and suddenly it's the devil haunting the shadows."
    Rachel.c "Could be your translation too. Remind me... when's the last time you read Spanish?"
    Rachel.c "High school?"

    scene r359 with dissolve
    play sound "audio/sfx/crackling.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z688.mp3")
    Zoey.c "Oh, bite me. I know what I read."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z689.mp3")
    Zoey.c "And it's weird as hell."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z690.mp3")
    Zoey.c "Whatever. Let's just keep moving."
    Rachel.c "Up we go!"
    Rachel.c "Almost there, I think."

    scene r360 with dissolve
    n "After walking a few more minutes, the girls arrive at the mouth of the cave."
    Rachel.c "Yep, finally we're here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z691.mp3")
    Zoey.c "I want to ask how you know this place, but something tells me I'm not gonna like the answer."
    Rachel.c "It was pretty easy, I just followed the soldiers. They're constantly coming and going."
    Rachel.c "This is only one of many caves in the area. The others all seem empty and abandoned, but this place is different."
    Rachel.c "I don't know why, but I can feel my sister nearby... it's like it's in my veins."

    scene r361 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z692.mp3")
    Zoey.c "Everything about this place feels wrong. If it's military property, why are there no fences... no warning signs?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z693.mp3")
    Zoey.c "They don't just leave creepy caves wide open for hikers to wander into."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z694.mp3")
    Zoey.c "Seriously, what the hell is this?"
    Rachel.c "Let's check those crates. Maybe we'll find something that explains all of this."

    scene r362 with dissolve
    n "[Zoey.c] approaches the nearest lockbox, her pulse climbing as the cave's air grows cold and heavy."
    n "An opened manila folder stamped 'CLASSIFIED' sits on top, edges torn and filthy."

    scene r363 with dissolve
    $ Zoey.add_item("classified")
    $ voice("<volume 0.83>audio/voice/v024/zoey/z695.mp3")
    Zoey.tc "Classified... great. Never a good sign."
    n "She pulls the papers free, scanning through the chaotic mess of typed pages."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z696.mp3")
    Zoey.tc "At least it's in English this time."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z697.mp3")
    Zoey.tc "'HedonTerra Project Analysis'..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z698.mp3")
    Zoey.tc "'It is with great disappointment that our initial hypothesis on the gate has proven incorrect...'"
    n "Dense pages of diagrams and jargon rush past her eyes, none of it comforting."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z699.mp3")
    Zoey.tc "'The disappearance of Bravo squad has caused widespread fear among personnel...'"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z700.mp3")
    Zoey.tc "'Men are terrified. Whispers... sightings... something watching from the dark...'"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z701.mp3")
    Zoey.tc "Okay, nope. Love that for us."

    scene r364 with dissolve
    Rachel.c "YO!"
    Rachel.c "You find anything that doesn't scream 'we're all gonna die'?"

    scene r365 with dissolve
    play sound "audio/sfx/paper.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z702.mp3")
    Zoey.c "Yeah. Maybe?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z703.mp3")
    Zoey.c "Listen to this..."
    n "[Zoey.c] proceeds to read the report aloud."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z704.mp3")
    Zoey.c "Finding the gateway is not as simple as we had thought."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z705.mp3")
    Zoey.c "It appears that the entrance is not stationary, nor easily found."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z706.mp3")
    Zoey.c "Bravo team reports strange, but similar 'shimmers' in various areas of the cave."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z707.mp3")
    Zoey.c "Perhaps exhaustion and superstition are more at play here than actual science."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z708.mp3")
    Zoey.c "It skips ahead a few days..."
    n "[Zoey.c] continues."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z709.mp3")
    Zoey.c "We managed to save one of Bravo Team's squad. Although the word 'save' should be used lightly."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z710.mp3")
    Zoey.c "He continually screamed 'Close the veil! Close the veil! Close the veil!' prior to what appeared to be a massive brain hemorrhage, leading to death."

    scene r366 with dissolve
    Rachel.c "Shimmers? Close the veil? Really [Zoey.short_name]?"
    Rachel.c "Don't go getting all freaked out now."
    Rachel.c "You read it yourself... exhaustion and superstition."
    Rachel.c "Most of these guys are kids babe. Probably roaming this cave for days."
    Rachel.c "Being in here too long would mess with anyone's head."

    scene r367 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z711.mp3")
    Zoey.c "That's not it and you know it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z712.mp3")
    Zoey.c "There's something in here [Rachel.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z713.mp3")
    Zoey.c "Something wrong. Something fucked up."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z714.mp3")
    Zoey.c "This has something to do with your ring doesn't it?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z715.mp3")
    Zoey.c "We don't have a choice do we?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z716.mp3")
    Zoey.c "We've got to go deeper right?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z717.mp3")
    Zoey.c "That's why we're here isn't it? Not for supplies."

    scene r368 with dissolve
    Rachel.c "(sighs)"
    Rachel.c "Ahh... you're right [Zoey.short_name]. It has everything to do with the ring."
    Rachel.c "We need to push deeper, babe."
    Rachel.c "I have no choice."
    Rachel.c "There's something... I have to do... I promise everything is going to be okay."
    stop sound channel "background" fadeout 2.0
    scene r369 with dissolve
    play sound "audio/sfx/cave1.ogg" channel "background" loop fadein 2.0
    n "Pushing deeper into the cave, the only sounds are the echoes of their steps and the steady drip of water down the walls."
    n "The oppressive heat increasing the already smothering element of fear in [Zoey.c]'s guts."

    scene r370 with dissolve
    play sound "audio/sfx/rat.ogg"
    n "An unexpected shrill squeal shakes her from her thoughts as dozens of rats emerge from a darkened corner."
    n "The two girls just another obstacle to avoid as they scurry towards the entrance."

    scene r371 with vpunch
    play sound "audio/sfx/fear.ogg"
    Zoey.c "AHHHH!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z718.mp3")
    Zoey.c "Fucking rats! Look at them all!!"

    scene r372 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z719.mp3")
    Zoey.c "You know I'm with you [Rachel.short_name], but they're goddamn little devils."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z720.mp3")
    Zoey.c "I fucking hate rats."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z721.mp3")
    Zoey.c "Seems like they're in an awful hurry to get out of here too."

    scene r373 with dissolve
    Rachel.c "Probably just feeding time babe."
    Rachel.c "Those furry buggers can get really hungry."
    Rachel.c "They're not so bad. People keep them as pets you know?"

    scene r374 with dissolve
    Rachel.c "Stick close now... this way."
    stop sound channel "background" fadeout 2.0
    scene r375 with dissolve
    play sound "audio/sfx/cave2.ogg" channel "background" loop fadein 2.0
    n "Pushing deeper into the cave they eventually come to what appears to be an underground lake blocking their path."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z722.mp3")
    Zoey.c "Looks like a dead end."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z723.mp3")
    Zoey.c "Nothing more to see here, I guess, huh?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z724.mp3")
    Zoey.c "Probably for the best too."

    scene r376 with dissolve
    play sound "audio/sfx/bathtub2.ogg"
    Rachel.c "Not yet... it's okay."
    Rachel.c "We can cross."
    Rachel.c "It's not too deep."
    Rachel.c "Jump in."

    scene r377 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z725.mp3")
    Zoey.c "We..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z726.mp3")
    Zoey.c "...we can cross??"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z727.mp3")
    Zoey.c "We can cross the murky, muddy, dark underground lake?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z728.mp3")
    Zoey.c "You gotta be fucking with me."

    scene r378 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z729.mp3")
    Zoey.tc "But I've come this far I guess."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z730.mp3")
    Zoey.tc "No turning back now."

    scene r379 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z731.mp3")
    Zoey.c "Fine... I'm coming."

    scene r380 with dissolve
    play sound "audio/sfx/swim1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z732.mp3")
    Zoey.c "Fuck that's cold!"
    n "Jumping into the murky waters, layers of silt and sludge accumulated over centuries immediately cover both girls."

    scene r381 with dissolve
    Rachel.c "Not so bad is it?"
    Rachel.c "Look at you! You look so great!"
    Rachel.c "Nothing like a mud bath for great skin right?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z733.mp3")
    Zoey.c "Not. Impressed."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z734.mp3")
    Zoey.c "You're a fucking riot [Rachel.short_name]."

    scene r382 with dissolve
    play sound "audio/sfx/earthquake.ogg" loop
    Rachel.c "Hold up."
    n "... "
    Rachel.c "You feel that?"
    scene r383 with dissolve
    Rachel.c "CAVE IN!!"
    Rachel.c "The ceiling's breaking apart!"
    Rachel.c "Swim, [Zoey.short_name]!! NOW!"

    scene r384 with dissolve
    play sound "audio/sfx/explosion2.ogg"
    n "The cave rumbles violently as chunks of rock slam into the filthy water around them, sending waves splashing into their faces."
    n "Mud, debris, and shards of stone churn beneath every stroke as they race forward, lungs burning and ears ringing."

    scene r385 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z735.mp3")
    Zoey.c "{i}(gasping){/i} That was way too close..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z736.mp3")
    Zoey.c "Ugh... gross... this water tastes like rot."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z737.mp3")
    Zoey.c "You alive, [Rachel.short_name]?"
    Rachel.c "{i}(coughing){/i} Yeah... yeah, I'm good."
    Rachel.c "Remind me to never take you swimming again."

    scene r386 with dissolve
    Rachel.c "But I think we're going to need another way out of here."
    Rachel.c "Guess those rats bailed for a reason."

    scene r387 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z738.mp3")
    Zoey.c "We're— we're fucking trapped?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z739.mp3")
    Zoey.c "No, no, no, no— this can't be happening!"
    scene r387a with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z740.mp3")
    Zoey.c "[Rachel.c], the ceiling's gone and we're boxed in!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z741.mp3")
    Zoey.c "We're gonna run out of air, or water's gonna rise, or—"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z742.mp3")
    Zoey.c "How the hell are we supposed to get out of here?!"

    scene r388 with dissolve
    Rachel.c "[Zoey.short_name]... look at me. Breathe."
    Rachel.c "We ARE getting out of here. I'm not dying in some moldy cave, and neither are you."
    Rachel.c "Places like this always have more than one tunnel. People get lost in them for a reason."
    Rachel.c "And you felt that current too, right?"
    Rachel.c "Water doesn't flow unless it's going somewhere..."
    Rachel.c "And right now, we're going with it."

    scene r389 with dissolve
    Rachel.c "Sit down for a minute. Catch your breath."
    Rachel.c "I'm gonna take a quick look around. Don't move."

    scene r390 with dissolve
    Rachel.tc "Hello?!?"

    scene r391 with dissolve
    Rachel.tc "Just great. Trapped in a cave and the first thing we find is a dried up skeleton."
    Rachel.tc "Not a great start to our escape plans."

    scene r392 with dissolve
    play sound "audio/sfx/grab3.ogg"
    Rachel.tc "What do we have here?"

    scene r393 with dissolve
    $ Zoey.add_item("letter1")
    play sound "audio/sfx/paper.ogg"
    Rachel.tc "It's written in English... "
    Rachel.tc "I have no strength to go further. Day after day we travel in circles. The walls appear to change by the hour."
    Rachel.tc "We have run out of supplies... and hope."
    Rachel.tc "One by one we have fallen. Some in our sleep. Some as we walk together side by side."
    Rachel.tc "There is a presence here. A presence beyond our worldly boundaries."
    Rachel.tc "I am a man of god, but I fear that not even god can save our souls from the darkness that hunts us."
    Rachel.tc "I only hope this letter will serve as a warning to other fools such as we."
    Rachel.tc "Jonathan Rosewell. Our Lady of Mercy Missionary"

    scene r394 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z743.mp3")
    Zoey.c "(breathing shaky) Oh great... fantastic. Another skeleton."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z744.mp3")
    Zoey.c "Love the décor down here. Really brightens the room."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z745.mp3")
    Zoey.c "And another creepy-ass letter? Because of course."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z746.mp3")
    Zoey.c "Well? Don't leave me hanging, what's it say?"
    Rachel.c "Looks like an English missionary. Probably part of the same doomed expedition as Señor Bones earlier."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z747.mp3")
    Zoey.c "And...?"
    Rachel.c "Aaand more 'shadow in the dark', 'we're being hunted', 'God abandoned us' kinda stuff."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z748.mp3")
    Zoey.c "Awesome. Comforting. Really puts me at ease."

    scene r395 with dissolve
    play sound "audio/sfx/gunhold.ogg"
    Rachel.c "Sounds like they got lost and cornered down here."
    Rachel.c "At least he left a little gift behind."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z749.mp3")
    Zoey.c "You mean the ancient museum piece rotting next to him?"
    Rachel.c "Mhm. That one."

    scene r396 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z750.mp3")
    Zoey.c "[Rachel.c], I'm pretty sure that thing is more rust than metal at this point."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z751.mp3")
    Zoey.c "One good sneeze and it'll turn into dust."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z752.mp3")
    Zoey.c "We're doomed."

    scene r397 with dissolve
    Rachel.c "Relax. It doesn't have to fire."
    Rachel.c "Old doesn't mean useless. You just gotta think outside the box, babe."

    scene r398 with dissolve
    play sound "audio/sfx/matches1.ogg"
    Rachel.c "There's still powder inside. A tiny pinch and a spark and—"


    scene r399 with dissolve
    play sound "audio/sfx/torch1.ogg"
    Rachel.c "VOILÁ!"
    Rachel.c "Let there be light!"

    scene r400 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z753.mp3")
    Zoey.c "Okay... okay, that's actually genius."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z754.mp3")
    Zoey.c "Please don't ever scare me like that again."
    Rachel.c "See? Not useless at all."
    Rachel.c "Take this one. There's another over here. We'll need all the light we can get."

    scene r401 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z755.mp3")
    Zoey.c "Somehow you never cease to amaze me [Rachel.short_name]."

    scene r402 with dissolve
    Rachel.c "Yep."
    Rachel.c "I'm pretty fucking awesome."
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    scene r403 with dissolve
    play music "audio/music/Demon Sound - My Heart Lies (acoustic).ogg" fadein 2.0
    play sound "audio/sfx/cave1.ogg" channel "background" loop fadein 2.0
    n "As they move deeper into the ever darkening cave, a heavy feeling of claustrophobia begins to set in."
    n "Shadows dancing on the walls play tricks with [Zoey.c]'s mind."
    n "Her unease shifting to overdrive."

    scene r404 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z756.mp3")
    Zoey.c "It's getting pretty tight in here [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z757.mp3")
    Zoey.c "Maybe we should turn around and look for another route?"
    Rachel.c "Not yet babe. Just a few more minutes."
    Rachel.c "Do you feel that breeze?"

    scene r405 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z758.mp3")
    Zoey.c "Look!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z759.mp3")
    Zoey.c "You seeing what I'm seeing?"

    scene r406 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z760.mp3")
    Zoey.c "Light!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z761.mp3")
    Zoey.c "It could be a way out!"

    scene r407 with dissolve
    n "Increasing their pace, the girls quickly make their way towards the eerie blue/green light in the distance."
    n "Emerging into a vast open cavern within the cave."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z762.mp3")
    Zoey.c "Oh my god. Look at the size of this place."

    scene r408 with dissolve
    Rachel.c "This is it."
    Rachel.c "This is the place."
    Rachel.c "Come on. Follow me."

    scene r409 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z763.mp3")
    Zoey.c "What do you mean 'This is the place'?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z764.mp3")
    Zoey.c "It looks the same as... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z765.mp3")
    Zoey.c "What. The. Fuck is that?"

    scene r410 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z766.mp3")
    Zoey.c "...That's a whole damn mountain of stones."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z767.mp3")
    Zoey.c "That used to be a door, right? Please tell me I'm wrong."

    scene r411 with dissolve
    Rachel.c "Nope. You're right."
    Rachel.c "And of course it's blocked. Because why would anything ever be easy."

    scene r412 with dissolve
    Rachel.c "...More skeletons, [Zoey.short_name]."
    Rachel.c "Same group as before. Missionary, soldiers, whatever expedition this was."
    Rachel.c "Guess they pushed further than the others."
    
    scene r413 with dissolve
    $ Zoey.add_item("letter1")
    play sound "audio/sfx/grab3.ogg"
    Rachel.c "Alright... let's see what we're dealing with."

    scene r414 with dissolve
    play sound "audio/sfx/paper.ogg"
    Rachel.c "...pushed as far as we possibly could..."
    Rachel.c "The map led us here. No doubt. This is the place described in the texts."
    Rachel.c "...the captain has changed... his eyes wild... blaming us with every look..."
    Rachel.c "Only now, at the end, do I understand the weight of our choices..."
    Rachel.c "...betrayal... the entire expedition was a trap..."
    Rachel.c "Like animals... locked in a cage..."
    Rachel.c "...she is pure evil... the devil given form..."
    Rachel.c "If anyone finds this, may God show the mercy we were never given."

    scene r415 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z768.mp3")
    Zoey.c "[Rachel.short_name]...?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z769.mp3")
    Zoey.c "I'm pretty sure this guy was the one calling the shots."

    scene r416 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z770.mp3")
    Zoey.c "Yeah. Fancy hat. Fancy coat."

    scene r417 with dissolve
    play sound "audio/sfx/drop3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z771.mp3")
    Zoey.c "Fancy... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z772.mp3")
    Zoey.c "SHIT!"

    scene r418 with dissolve
    Rachel.c "Captain. Definitely the captain, [Zoey.short_name]."
    Rachel.c "And he snapped."
    Rachel.c "He sacrificed everyone... for this."
    Rachel.c "Whatever the hell this place really is..."

    scene r419 with dissolve
    Rachel.c "FUUUUUCK!!!"
    Rachel.c "All of it... for nothing."
    Rachel.c "I'm so sorry, [Zoey.short_name]... this is all my fault."

    scene r419a with dissolve
    Rachel.tc "I dragged her into this nightmare... she'll never forgive me..."

    scene r420 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z773.mp3")
    Zoey.c "Hey, don't talk like that."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z774.mp3")
    Zoey.c "It's just another wall trying to scare us."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z775.mp3")
    Zoey.c "We'll get your sister back. Somehow. I don't know how yet, but we will."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z776.mp3")
    Zoey.c "I'm with you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z777.mp3")
    Zoey.c "Always."

    scene r421 with dissolve
    play sound "audio/sfx/hug1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z778.mp3")
    Zoey.tc "Please don't break... I can't lose you too..."
    Rachel.c "{i}(sobbing){/i}"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z779.mp3")
    Zoey.c "It's okay."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z780.mp3")
    Zoey.c "Everything's going to be okay."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z781.mp3")
    Zoey.tc "Even if I'm lying to myself... she needs hope more than I do..."

    scene r422 with dissolve
    Rachel.c "I love you, [Zoey.short_name]..."
    Rachel.c "And I'm so sorry..."

    scene r422a with dissolve
    Rachel.tc "If this place takes us... she deserved more than dying in the dark..."

    scene r422b with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z782.mp3")
    Zoey.tc "No. Not here. Not like this. I won't let it end."

    scene r423 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z783.mp3")
    Zoey.c "I love you, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z784.mp3")
    Zoey.c "Always."

    scene r423a with dissolve
    Rachel.c "... "

    scene r424 with hpunch
    play sound "audio/sfx/gunshot2.ogg"
    n "BANG!"

    scene r425 with dissolve
    n "The gunshot shatters the cave like glass. The echo ricochets, then collapses into a high, ringing silence that fills their skulls."

    scene r426 with dissolve

    Zoey.c "(weakly) ...Uh, [Rachel.short_name]?" #NO VOICE

    Zoey.c "What's... happening..." #NO VOICE

    Zoey.c "I... I can't feel my legs..." #NO VOICE

    scene r428 with dissolve
    Rachel.c "Shh. It's okay [Zoey.c]."
    Rachel.c "Let it go..."
    Rachel.tc "I told myself this would protect you. I told myself I'd do what needed to be done, no matter the cost."

    scene r429 with dissolve
    play sound "audio/sfx/fall2.ogg"
    Rachel.c "[Zoey.short_name]?"
    Rachel.c "I'll be with you. Always."
    Rachel.tc "Forgive me. One day you'll understand why I hid it from you, why I chose this. I hope you can."

    scene r430 with dissolve
    Rachel.tc "Oh my god what have I done?"

    scene r431 with dissolve
    Rachel.tc "I'm so sorry, [Zoey.c]...It had to be this way."

    scene r432 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    Rachel.tc "I'll make her pay. I promise... I swore I wouldn't let her hurt us like this."
    scene r433 with dissolve
    $ Celeste.unlock_profile()
    Celeste.c "So this is why you've been dodging my calls? You brought your little pet into my worksite like some careless child."
    Celeste.c "At least you're obedient where it counts. You haven't forgotten your duties entirely."

    scene r434 with dissolve
    Celeste.c "You know this won't go unpunished."
    Rachel.c "Fuck you."
    Celeste.c "Now, now. Is that how you speak to your mother?"
    Celeste.c "[Calysta.c] watches. She will not tolerate weakness... and she certainly will not tolerate disobedience."

    scene r436 with hpunch
    play sound "audio/sfx/gunshot2.ogg"
    n "Without blinking, [Celeste.c] raises her gun and fires. The shot tears a hole through [Rachel.c]'s shoulder."

    scene r437 with dissolve
    Rachel.c "GRAAAH!!"
    Rachel.c " ... hhhg... sh-shit..."
    Rachel.c "You're... *cough*... NOT... my mother!"
    Rachel.c "You're... nothing... but a monster..."
    Celeste.c "What were you thinking? Do you really believe those pretty little tricks of yours can touch me?"
    Celeste.c "You have those 'gifts' because I allowed [Calysta.c] to use you. Never forget who made you possible."

    scene r438 with dissolve
    Rachel.tc "She has the ring. It's your turn now, sis... please look after her. Promise me."

    scene r439 with dissolve
    Celeste.c "Look at me when I'm talking to you!"
    Celeste.c "I sacrificed everything to raise you alone. To make you strong."
    Celeste.c "Bringing your pathetic girlfriend here? That's weakness. And I don't raise weak girls."

    scene r440 with dissolve
    Rachel.c "Wake up, [Zoey.c]. Fight for me."

    scene r441 with dissolve
    Celeste.c "Do you really think your pretty words change anything?"

    scene r442 with dissolve
    Celeste.c "Maybe I should end it now, right here, next to your girlfriend."
    Celeste.c "Would that bring you peace? Is that what you want, child?"
    Rachel.c "Do it. I'm not scared of you."

    scene r443 with dissolve
    Celeste.c "No, I'm not heartless."
    Celeste.c "Look at this mess. You let your lover die at your feet. All because of YOUR secrets. YOUR disobedience."
    Celeste.c "Perhaps... finally... my lessons are sinking in. Pain is the only teacher you ever listened to."

    scene r444 with dissolve
    Celeste.c "Now move."
    Celeste.c "We're expected. Don't make me drag you."
    scene r445 with dissolve
    n "..."

    scene r446 with dissolve
    play sound "audio/sfx/gunshot2.ogg"
    n "A final gunshot cracks through the cavern, snuffing out the last echo of hope, followed by a heavy, consuming silence."
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    scene black with fade
    pause 1.0
    scene r447 with Dissolve(2.0)
    play music "audio/music/Demon Sound - Neon Heartbeat - A Song of Harmony (dark rage edit).ogg" fadein 2.0
    play sound "audio/sfx/horror1.ogg" channel "background" loop fadein 2.0
    n "Darkness. Cold. A silence so deep it screams."
    n "And then... something else. A flicker. A pulse."

    scene r448 with dissolve
    n "The air is thick, heavy with something unnameable. Distant moans echo from somewhere beyond the walls, inhuman and hollow."
    n "Footsteps. Slow at first, then closer. Each step deliberate, unhurried."
    n "Her eyes flutter open, but her body refuses to obey. She is somewhere else now. Somewhere dark."

    scene r449 with dissolve
    $ Zoey.add_item("postcardneoncity")
    play sound "audio/sfx/whistle.ogg"
    n "(soft whistling)"

    scene r450 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z788.mp3")
    Zoey.c "Huh...?"

    scene r451 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z789.mp3")
    Zoey.c "[Rachel.c]...?"

    scene r452 with dissolve
    $ Harmony.unlock_profile()
    Harmony.c "Oh! Look at that! The corpse finally revives!"
    Harmony.c "That's a very good sign."
    Harmony.c "Rise and shine, sleeping beauty!"
    Harmony.c "Morning, afternoon, midnight... time doesn't exactly behave around here anyway."
    Harmony.c "You were out cold. I honestly thought you'd kicked the bucket for good."
    Harmony.c "I mean, I know naps can fix a lot, but wow."
    Harmony.c "You might have set a world record for unconsciousness."

    scene r453 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z790.mp3")
    Zoey.c "Where... where the hell am I?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z791.mp3")
    Zoey.c "Who the fuck are you?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z792.mp3")
    Zoey.c "And where's [Rachel.c]!?"

    scene r454 with dissolve
    play audio "audio/sfx/fingersnap.ogg"
    n "With a soft snap, warm light blooms across the room, pushing the darkness away like fog."
    Harmony.c "Hey, hey... breathe."
    Harmony.c "I know everything hurts right now. I know your head is spinning."
    Harmony.c "You're safe here. Truly. I won't let anything happen to you."

    scene r455 with vpunch
    play sound "audio/sfx/lighton3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z793.mp3")
    Zoey.c "What the hell?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z794.mp3")
    Zoey.c "How did you do that?"
    Harmony.c "Let's just say I have a special connection to this... place."
    Harmony.c "And you're my special guest!"
    Harmony.c "Welcome! It's not much, but I like to call it home."

    scene r456 with dissolve
    Harmony.c "I'm [Harmony.c], by the way."
    Harmony.c "And you are [Zoey.c]. I've heard so much about you."
    scene r457 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z795.mp3")
    Zoey.c "Please... just tell me what's going on..."

    scene r458 with dissolve
    Harmony.c "Okay. Deep breath."
    Harmony.c "I'm not going to lie to you or tell you comforting stories."
    Harmony.c "You died, [Zoey.c]. Your body is gone. Your soul moved on."
    Harmony.c "And you woke up here, with me... on purpose."

    scene r459 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z796.mp3")
    Zoey.c "Dead...?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z797.mp3")
    Zoey.c "No... no, no, no..." #NO VOICE
    $ voice("<volume 0.83>audio/voice/v024/zoey/z798.mp3")
    Zoey.c "[Rachel.c]... [Rachel.c] needs me—"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z799.mp3")
    Zoey.c "Please... this can't be real..."

    scene r460 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z800.mp3")
    Zoey.c "It's not true!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z801.mp3")
    Zoey.c "I'm dreaming! It's just a bad dream, that's all!"

    scene r461 with dissolve
    Harmony.c "[Zoey.c]... hey. Look at me."
    Harmony.c "Feel your heartbeat. Feel the ground under you."
    Harmony.c "I know it's terrifying. I remember that panic."
    Harmony.c "But this isn't a dream."
    Harmony.c "Come here... it's alright."
    Harmony.c "Dry those tears. You're safe with me."

    scene r462 with dissolve
    Harmony.c "I've known you longer than you think, [Zoey.c]."
    Harmony.c "I heard you through my sister's memories... her heartbeat when you were near."
    Harmony.c "Every fear, every smile, every spark she carried because of you."
    Harmony.c "You were never alone."
    Harmony.c "I've always been watching from the quiet places."
    Harmony.c "I was the one alone."

    scene r463 with dissolve
    Harmony.c "Anyway, there's a lot to say about this place, but one thing's clear: once you go in, getting out isn't exactly straightforward."
    Harmony.c "Trust me, I've looked everywhere. This isn't where we were meant to end up."

    scene r464 with dissolve
    Harmony.c "One night I was just sitting on my bed when I started hearing echoes, far away, but weirdly close."
    Harmony.c "It felt like a piece of me was speaking, but it wasn't me at all."
    Harmony.c "I tried to reach through the static, to answer, but it was a one-way line."
    Harmony.c "I could feel her, but she couldn't hear me back."

    scene r465 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z802.mp3")
    Zoey.c "Wait, you're telling me we're stuck here forever... and I'm dead?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z803.mp3")
    Zoey.c "Does that mean I'll never see my mom again?"

    scene r466 with dissolve
    Harmony.c "'Forever' doesn't work the same way here. Time's slippery."
    Harmony.c "But hey, breathe. I have a plan to get us out of here... and to stop her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z804.mp3")
    Zoey.c "Stop who?" 

    scene r467 with dissolve
    play sound "audio/sfx/alarm2.ogg" loop
    n "Suddenly, the lights go out and the alarms start blaring."
    Harmony.c "Awesome. Just awesome."
    Harmony.c "Looks like we woke up the other residents."
    Harmony.c "Story time's over. On your feet."
    Harmony.c "We gotta move, now."

    scene r468 with dissolve
    Harmony.c "You're fresh meat around here, sweet cheeks."
    Harmony.c "And unless you feel like becoming the Queen's new toy... "
    Harmony.c "You really don't wanna stand still."

    scene r469 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z805.mp3")
    Zoey.c "Fresh meat?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z806.mp3")
    Zoey.c "The Queen? Queen of what?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z807.mp3")
    Zoey.c "What does that even mean?!"
    stop sound fadeout 2.0
    scene r470 with dissolve
    play sound "audio/sfx/gunreload3.ogg"
    Harmony.c "Queen of everything, [Zoey.c]."
    Harmony.c "She's hungry, and guess what? You're the meal."

    scene r471 with dissolve
    play sound "audio/sfx/gunreload4.ogg"
    Harmony.c "Here. I seriously hope you know how to use this."

    scene r472 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z808.mp3")
    Zoey.c "Don't worry about me."
    Harmony.c "Kind of hard not to. You're literally the only thing I'm worrying about right now."
    Harmony.c "We can't let her get to you."

    scene r473 with dissolve
    Harmony.c "Stay on my heels. Getting lost here is a nightmare you don't wake up from."
    Harmony.c "There are worse things than dying in this place. Way worse."

    scene r474 with dissolve
    Harmony.c "Almost there."
    Harmony.c "Just a little further and we might actually catch a break."

    scene r475 with dissolve
    Harmony.c "We've got a little problem. She's here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z809.mp3")
    Zoey.c "Who's here?"
    Harmony.c "The Queen and her pets."
    Harmony.c "I've got an idea. Just follow my lead."

    scene r476 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z810.mp3")
    Zoey.c "Wait, wait!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z812.mp3")
    Zoey.c "Where are you going?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z813.mp3")
    Zoey.c "[Harmony.c]!!"

    scene r477 with dissolve
    Harmony.c "Well, well... didn't take long for you to crawl out, Your Majesty."
    Harmony.c "Gotta say, for someone your age, the joints are holding up surprisingly well."
    Harmony.c "Tell me you brought more than two glorified guard dogs."

    scene r478 with dissolve
    $ Calysta.unlock_profile()
    Calysta.c "[Harmony.c], [Harmony.c]... Every soul here eventually bends to the dark."
    Calysta.c "Now be a good girl and hand over that treasure you're smuggling behind you."

    scene r479 with dissolve
    Harmony.c "I'll enjoy seeing your minions try. You'll never get her."  
    scene r480 with dissolve
    Calysta.c "Bring her to me."

    scene r481 with dissolve
    Harmony.c "{i}(whispering){/i} You ready? Deep breath. Eyes up."

    scene r482 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z814.mp3")
    Zoey.c "{i}(whispering){/i} Ready."

    scene r483 with dissolve
    Harmony.c "Good. Wait for it..."
    Harmony.c "Aim true. We only get one clean chance at this."
    scene r484shoot1 with dissolve
    n "Without warning, the two servants lunge forward, boots scraping stone as they rush in."
    scene r484shoot2 with dissolve
    Harmony.c "Hello boys."
    Harmony.c "Intimidating entrance and all, but I've got someone very unpleasant for you to meet."
    Harmony.c "[Zoey.c]... steady..."
    scene r484shoot3 with dissolve
    Harmony.c "NOW!"

    $ config.menu_include_disabled = True

    menu:
        "Shoot (REQ.{color=E89323}Gunslinger I{/color})" if Zoey.has_item("gunslinger"): 
                scene r484shoot4 with dissolve
                play sound "audio/sfx/gunshot2.ogg"
                Harmony.c "SHOOT!"
                n "Fire immediately erupts from the barrel."

                scene r484shoot5 with dissolve
                play sound "audio/sfx/gunhit2.ogg"
                n "The bullet flies true, shattering the sentinels skull."

                scene r484shoot6 with dissolve
                n "Collapsing to the ground in a pool of its own blood, a low guttural scream can be heard from [Calysta.c]."

                scene r484shoot7 with dissolve
                n "Turning its attention to [Zoey.c], the second sentinel wields his axe, prepared to cleave her in half."

                scene r484shoot8 with dissolve
                play sound "audio/sfx/gunshot2.ogg" loop
                $ voice("<volume 0.83>audio/voice/v024/zoey/z815.mp3")
                Zoey.c "Come on you nasty motherfucker!"
                play sound "audio/sfx/gunempty.ogg"
                n "click, click, click... empty"

                scene r484shoot9 with dissolve
                Harmony.c "When are you ugly buggers going to realize... "

                scene r484shoot10 with dissolve
                play sound "audio/sfx/damage4.ogg"
                Harmony.c "You don't. Mess. With [Harmony.c]!"

                scene r484shoot11 with dissolve
                play sound "audio/sfx/clothtight.ogg"
                n "Dropping him to the ground, [Harmony.c] grips his head between her thighs. Instantly crushing the bones between them."
                stop sound fadeout 2.0
                scene r484shoot12 with dissolve
                Harmony.c "Nice try you antique bag of bones!"
                Harmony.c "Better luck next time."
                Harmony.c "See you soon!"
        "Miss":
            scene r484shoot3miss1 with dissolve
            play sound "audio/sfx/gunshot2.ogg"
            n "The pistol's recoil takes her by surprise."
            n "Unprepared for the powerful kickback, her shot woefully misses its target."

            scene r484shoot3miss2 with dissolve
            n "The gun instantly bringing attention to herself, the servant breaks off and heads towards [Zoey.c]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z816.mp3")
            Zoey.c "Oh shit."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z817.mp3")
            Zoey.c "[Harmony.c]?"

            scene r484shoot3miss3 with dissolve
            play sound "audio/sfx/clothtight.ogg"
            n "Springing into action with uncanny speed, [Harmony.c] launches herself around the neck of the assailant."
            n "Her powerful thighs cracking it's neck like a dried twig in winter."
            stop sound fadeout 2.0
            scene r484shoot9 with dissolve
            Harmony.c "When are you ugly buggers going to realize... "

            scene r484shoot10 with dissolve
            play sound "audio/sfx/damage4.ogg"
            Harmony.c "You don't. Mess. With [Harmony.c]!"

            scene r484shoot11 with dissolve
            play sound "audio/sfx/clothtight.ogg"
            n "Dropping him to the ground, [Harmony.c] grips his head between her thighs. Instantly crushing the bones between them."

            scene r484shoot12 with dissolve
            Harmony.c "Nice try you antique bag of bones!"
            Harmony.c "Better luck next time."
            Harmony.c "See you soon!"

    
    scene r484shoot13 with dissolve
    Calysta.tc "..."

    scene r484shoot14 with dissolve
    Harmony.c "Up, up, up! MOVE!"
    Harmony.c "Nice job, by the way. Didn't think you had it in you."

    scene r484shoot15 with dissolve
    Harmony.c "Come on!"
    Harmony.c "Those drones were just a warm-up."
    Harmony.c "Her? We are absolutely not ready for her."
    Harmony.c "Not today anyway."

    scene r485 with dissolve
    n "Darting through a hidden doorway, the girls weave through narrow corridors, doors slamming shut behind them as distant footsteps echo in pursuit."
    Calysta.c "Go on, little one. Hide."
    Calysta.c "No door can keep me out. No prayer can save you."
    Calysta.c "In the end, everyone kneels."
    stop music fadeout 2.0
    scene r486 with dissolve
    play music "audio/music/Demon Sound - Neon City.ogg" fadein 2.0
    Harmony.c "Soooooo... THAT was [Calysta.c]. Lovely manners, right?"
    Harmony.c "Queen of this pit, ruler of everything, and the worst person to piss off."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z818.mp3")
    Zoey.c "Yeah. She seems delightful."
    Harmony.c "Come on, through here!"

    scene r487 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z819.mp3")
    Zoey.c "Just one quick question though."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z820.mp3")
    Zoey.c "WHY THE FUCK DOES SHE LOOK LIKE ME??"
    Harmony.c "Yeah... that's the part everyone freaks out at first."

    scene r488 with dissolve
    play sound "audio/sfx/stairs1.ogg"
    Harmony.c "Listen... there's a lot [Rachel.c] never told you."
    Harmony.c "That cave? It drags souls in and keeps them here. Forever."
    Harmony.c "When someone new arrives, she feels it instantly."
    Harmony.c "Then she... slips into your shape. Your voice. Your fears."
    Harmony.c "She gets close. Too close. Until your mind folds."
    Harmony.c "If I hadn't pulled you out, you'd already be a memory in her stomach."
    Harmony.c "You handled seeing yourself better than most. People usually shatter at the first reflection."
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene r489 with dissolve
    play sound "audio/sfx/basement1.ogg" channel "background" loop fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z821.mp3")
    Zoey.c "Thanks... I guess."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z822.mp3")
    Zoey.c "But why? What's the point? What does she want?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z823.mp3")
    Zoey.c "It can't just be random. There aren't that many people wandering through some cave in the middle of nowhere."
    Harmony.c "You'd be shocked how many souls have walked through caves like that across the centuries."
    Harmony.c "How many have disappeared. How many were devoured."
    Harmony.c "And that cave? Not the only one she's seeded."

    scene r490 with dissolve
    Harmony.c "Unfortunately, [Calysta.c] is climbing toward the peak of her power. Once she reaches it? Yeah... big trouble."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z824.mp3")
    Zoey.c "Big trouble how? What does she want?"
    Harmony.c "To walk the earth again. To feed, to spread, to erase. If she succeeds, there won't be a 'world' left to save."
    Harmony.c "But hey! Doom and gloom gives wrinkles. Let's shift gears."
    Harmony.c "We've got work to do."

    scene r491 with dissolve
    Harmony.c "If I know [Rachel.c], and trust me, I do, she's already in position."
    Harmony.c "But she's waiting on me. This part was always my move."
    Harmony.c "And lucky for you... I think I've found a way."

    scene r492 with dissolve
    n "[Zoey.c], lost in thought, tries to process everything [Harmony.c] has explained."

    scene r493 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z825.mp3")
    Zoey.c "So let me get this straight, because honestly... this is all kinds of fucked."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z826.mp3")
    Zoey.c "I'm dead, talking to my best friend's dead sister, being hunted by a soul-draining nightmare queen who wants to wipe out existence?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z827.mp3")
    Zoey.c "That cover the big bullet points?"

    scene r494 with dissolve
    Harmony.c "Aaaaaaand... nailed it."
    Harmony.c "Yep!"
    Harmony.c "You're a great listener, [Zoey.c]."
    Harmony.c "Has anyone ever told you that?"

    scene r495 with dissolve
    Harmony.c "Pass me over that test tube and the large jug next to it."
    Harmony.c "Like I said. Work to do. Got a potion to make."

    scene r496 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z828.mp3")
    Zoey.c "A potion?"
    Harmony.c "You got it."
    Harmony.c "Chop, chop. Hand it over."

    scene r497 with dissolve
    play sound "audio/sfx/cork.ogg"
    n "Popping the cork, she smells the dark red contents of the jug."

    scene r498 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z829.mp3")
    Zoey.c "Um, [Harmony.c], why does this smell like wine?"

    scene r499 with dissolve
    Harmony.c "Shh. Concentrating."

    scene r500 with dissolve
    play sound "audio/sfx/potion1.ogg"
    Harmony.c "Green bottle please."

    scene r501 with dissolve
    Harmony.c "A splash of this and a little extra of that."
    Harmony.c "Jug please."

    scene r502 with dissolve
    play sound "audio/sfx/cork.ogg"
    Harmony.c "It smells like wine, cause it IS wine you big silly."
    Harmony.c "Not for the potion though."
    Harmony.c "It's for me. Helps take the edge off hehe"

    scene r503 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z830.mp3")
    Zoey.c "Lovely."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z831.mp3")
    Zoey.c "Not hard to tell you're [Rachel.c]'s sister."

    scene r504 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z832.mp3")
    Zoey.c "So. This potion. Care to explain?"

    scene r505 with dissolve
    Harmony.c "Of course buttercup."
    Harmony.c "As you can probably tell by now, time really has no meaning here."
    Harmony.c "I don't know how long I've actually been here, but I do know that I've been working on this for ages."

    scene r506 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z833.mp3")
    Zoey.c "This? Like, this potion?"
    Harmony.c "The potion is part of it yeah, but not all."

    scene r507 with dissolve
    play sound "audio/sfx/shaking1.ogg"
    Harmony.c "I've got a surprise up my sleeve for our gracious host [Calysta.c]."
    Harmony.c "The fact that you're here now is hopefully the final piece of the puzzle."
    Harmony.c "I got to give [Rachel.c] credit. I can't imagine how hard it must've been on her, but she did it."
    Harmony.c "She's a darn genius if this ends up going down the way I think it will."
    
    scene r508 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z834.mp3")
    Zoey.c "What kind of surprise?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z835.mp3")
    Zoey.c "She doesn't exactly seem very receptive to presents."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z836.mp3")
    Zoey.c "Let me guess... we need to make her somehow drink it?"

    scene r509 with dissolve
    play sound "audio/sfx/cork.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z837.mp3")
    Harmony.c "You're a quick learner, [Zoey.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z838.mp3")
    Harmony.c "But no, not drink it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z839.mp3")
    Harmony.c "Think of it as a sneaky weapon we'll use to sort of trap her."

    scene r510 with dissolve
    Harmony.c "One of only two weapons that will work against her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z840.mp3")
    Zoey.c "Okay... so what's the other one? Please don't tell me it's the wine."

    scene r511 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 1.0
    Harmony.c "Haha I'm sure she's just lovely when she's drunk, but no... "
    Harmony.c "It's you."
    stop sound fadeout 2.0
    scene r512 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z841.mp3")
    Zoey.c "Why am I not surprised?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z842.mp3")
    Zoey.c "You can't be serious?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z843.mp3")
    Zoey.c "This keeps getting better and better."

    scene r513 with dissolve
    play sound "audio/sfx/spitting5.ogg"
    Harmony.c "Dead serious."
    Harmony.c "Get it? DEAD? Hehe"
    Harmony.c "Sorry... too soon?"
    Harmony.c "Wow. Tough crowd."
    Harmony.c "Anyway, there are two remaining ingredients necessary for this to work."
    Harmony.c "One is my DNA... "

    scene r514 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z844.mp3")
    Zoey.c "You don't even need to say it."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z845.mp3")
    Zoey.c "The other is hers?"

    scene r515 with dissolve
    Harmony.c "Brilliant!"
    Harmony.c "The other ingredient IS hers."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z846.mp3")
    Zoey.c "So, I walk up to her, hand her this mysterious potion and ask her to spit in it for me?"

    scene r516 with dissolve
    play sound "audio/sfx/potion1.ogg"
    Harmony.c "Sort of."
    Harmony.c "I'll get to that in a minute."
    Harmony.c "In the meantime, here."
    Harmony.c "For the plan to work properly, you'll need to drink."

    scene r517 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z847.mp3")
    Zoey.c "Great. Drink the mysterious, spit laced blue potion."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z848.mp3")
    Zoey.c "Nothing sketchy about this at all."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z849.mp3")
    Zoey.c "Seeing as I'm already dead..."

    scene r518 with dissolve
    play sound "audio/sfx/gulp3.ogg"
    Zoey.c "..."

    scene r519 with dissolve
    Harmony.c "Awesome [Zoey.short_name]!"
    Harmony.c "Here I was figuring I was going to have to bribe you. Maybe even threaten you a little bit hehe"
    Harmony.c "You really are cool-beans babe."
    Harmony.c "Come on. I'll explain the rest on the way."

    scene r520 with dissolve
    Harmony.c "Looks like the coast is clear."
    Harmony.c "Stay close, quiet, and don't wander. Eyes are everywhere here."

    scene r521 with dissolve
    Harmony.c "According to the texts I managed to salvage, when used properly, that potion works like a backdoor."
    Harmony.c "Problem is... the door's locked."
    Harmony.c "And I happen to be one of the keys."

    scene r522 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z850.mp3") 
    Zoey.c "And she's the other?"
    Harmony.c "Boom. Nailed it."
    Harmony.c "She's the other key, yeah."
    Harmony.c "She and I are tied to this place... and to each other."
    Harmony.c "Our energy unlocks the gate. Opposites in balance."
    Harmony.c "Light and dark. Sun and shadow. Order and chaos."
    Harmony.c "You get the idea."

    scene r523 with dissolve
    Harmony.c "Perfect."
    Harmony.c "Right here. This spot will do."

    scene r524 with dissolve
    n "[Harmony.c] closes her eyes, focusing deeply as energy gathers around her."
    n "The air grows tense, almost vibrating with unseen power."

    scene r525 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    n "The air crackles with that now-familiar electricity."
    n "[Harmony.c]'s focus narrows, her energy pulling toward the stall door before her."
    n "A low, vibrating hum fills the room, felt more in bone than in ear."

    scene r526 with dissolve
    n "Abruptly, the hum stops."
    n "A glowing blue sigil now marks the once-blank stone, its light gently pulsing like a heartbeat."
    Harmony.c "Look at that. Gorgeous."
    Harmony.c "First key's in place!"
    stop sound fadeout 2.0
    scene r527 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z851.mp3") 
    Zoey.c "Great, [Harmony.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z852.mp3") 
    Zoey.c "So what now? We drag her here and what... have her lick the symbol?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z853.mp3") 
    Zoey.c "Sounds insane."
    Harmony.c "Yeah... about that."
    Harmony.c "This is where things get a little more... complicated."
    Harmony.c "According to the spell, any form of {b}my{/b} energy will work as one half."

    scene r528 with dissolve
    Harmony.c "Here's the tricky part. Since she's literally the embodiment of corruption, the spell needs something that reflects her... nature."
    Harmony.c "Something tied directly to how she twists minds and bodies."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z854.mp3") 
    Zoey.c "You're losing me. Source of her power?"
    Harmony.c "Okay, so... how do I say this without dying of embarrassment?"
    Harmony.c "She seduces, tempts, and drains souls through... sexual domination. You've seen the corrupted you."
    Harmony.c "So we need her... um... essence, [Zoey.short_name]."
    Harmony.c "Her climax has to hit the symbol to open the gate."

    scene r529 with dissolve
    play sound "audio/sfx/gunhold.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z855.mp3") 
    Zoey.c "You're kidding. Please tell me you're kidding."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z856.mp3") 
    Zoey.c "Her... cum? That's what opens the gate?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z857.mp3") 
    Zoey.c "Let me guess, you already have some insane plan."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z858.mp3") 
    Zoey.c "And I'm involved, right?"
    Harmony.c "Oh, you're very involved, you adorable disaster."

    scene r530 with dissolve
    Harmony.c "You are going to take this and stay right here."
    Harmony.c "Hidden. Quiet. Safe."
    Harmony.c "While I go get her, bring her back and... collect what we need."

    scene r531 with dissolve
    play sound "audio/sfx/hug1.ogg"
    Harmony.c "Everything's moving according to plan."
    Harmony.c "If it works, she won't suspect a thing."
    Harmony.c "And then... the gate opens. Hehe."

    scene r532 with dissolve
    Harmony.c "[Calysta.c] has always wanted to destroy me [Zoey.c]."
    Harmony.c "She's close now. Way too close. Just a few more souls and she breaks free."
    Harmony.c "I'm almost certain that's why you were shot in that cave."
    Harmony.c "Another soul for her collection... totally harsh, I know, but true."
    Harmony.c "But I'm done letting her pick people off."
    Harmony.c "This ends now. With her."

    scene r533 with dissolve
    Harmony.c "I'll be back soon."
    Harmony.c "Stay out of trouble, okay?"
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    scene r534 with dissolve
    play music "audio/music/Demon Sound - I Knew You Before We Met (Cinematic Synthwave with Rock Edge Edit).ogg" fadein 2.0
    play sound "audio/sfx/horror1.ogg" channel "background" loop fadein 2.0
    n "Leaving [Zoey.c] to her thoughts, [Harmony.c] slips into the rotting corridors, her purpose sharp, her resolve unshakable."

    scene r535 with dissolve
    Harmony.tc "Ugh. You disgusting things again."
    Harmony.tc "Can't wait to wipe you rotting freaks off the map for good."

    scene r536 with dissolve
    Harmony.tc "Here, kitty kitty..."

    scene r537 with dissolve
    Harmony.tc "That's it... good boy... nice and slow..."

    scene r538 with dissolve
    play sound "audio/sfx/spell1.ogg"
    Harmony.c "Sleep time!"
    stop sound fadeout 2.0
    scene r539 with dissolve
    play sound "audio/sfx/footsteps4.ogg"
    Harmony.c "May your soul finally get the rest it deserves."
    Harmony.c "Now. Where's your nasty momma?"
    stop sound fadeout 2.0
    scene r540 with dissolve
    Harmony.c "Well, well, well..."
    Harmony.c "Started the party without me?"

    scene r541 with dissolve
    play sound "audio/sfx/drop5.ogg"
    Harmony.c "Hope I'm not too late for gifts."

    scene r542 with dissolve
    Calysta.c "You make this far too easy, little girl."
    Calysta.c "I expected so much more from you."
    Calysta.c "How disappointing."
    Harmony.c "The only disappointing thing here are those filthy rags you're wearing! Call the fashion police! Damn!"
    
    scene r543 with dissolve
    play sound "audio/sfx/grenade.ogg"
    Calysta.c "ENOUGH!! Bring her to me."

    scene r544 with dissolve
    play sound "audio/sfx/smokebomb.ogg"
    Harmony.c "Aw, is the old age hitting you hard?"
    Harmony.c "Turn up the volume on that hearing aid, grandma."
    Harmony.c "'Cause this dance is just getting started."

    scene r545 with dissolve
    n "With the smoke grenade providing a few seconds of cover, [Harmony.c] quickly dashes out of sight."
    n "Pinning her back against the wall, she listens as the heavy, dragging footfalls approach."
    n "Fitting for the huntress she's become, she patiently waits... "
    Harmony.tc "{i}(whispering){/i} Just... a little..."

    scene r546 with dissolve
    play sound "audio/sfx/stab1.ogg"
    Harmony.c "Closer!"
    Harmony.c "One down."

    scene r547 with dissolve
    n "As she's done an untold number of times, her blade once again tastes the undead flesh of her adversary. It's festering body crumbles to the ground, never to rise again."
    n "Allowing herself a brief moment of peace, [Harmony.c] lowers her guard. Her breath, quick and ragged, now slowing as she focuses on the battle she must continue to wage."
    n "The unseen, lumbering monstrosity behind her silently approaches. It's intent obvious in its merciless eyes."

    scene r548 with dissolve
    Harmony.c "Argh!!"
    Harmony.c "..."

    scene r549 with dissolve
    play sound "audio/sfx/stab1.ogg"
    Harmony.c "Not nice to sneak up on a lady!"

    scene r550 with dissolve
    play sound "audio/sfx/fall1.ogg"
    Harmony.tc "Damn! That was too close."
    Harmony.tc "I've got to be more careful. I'm getting sloppy."

    scene r551 with dissolve
    Harmony.c "Game over hag."
    Harmony.c "Time to end this once and for all."

    scene r552 with dissolve
    play sound "audio/sfx/boots1.ogg"
    Harmony.c "You'll answer for everything you've done."
    stop sound fadeout 2.0
    scene r553 with dissolve
    Harmony.c "Every soul you've destroyed."
    Harmony.c "Every century of torment you've fed on."

    scene r554 with vpunch
    play sound "audio/sfx/stab1.ogg"
    Harmony.c "For everything you did to my mom!"
    stop music fadeout 2.0
    
    call z04_6 from _call_z04_6

    scene black with fade
    pause 1.0
    stop music fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene r643 with Dissolve(2.0)
    play music "audio/music/Demon Sound - Shadows Fear the Spark - Rock.ogg" fadein 2.0
    play sound "audio/sfx/lake1.ogg" channel "background" loop fadein 2.0
    play audio "audio/sfx/spell7.ogg"
    n "(birds chirping)"
    n "The sound of running water begins to stir [Zoey.c] from her slumber."

    scene r644 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z912.mp3")
    Zoey.tc "What. The. Fuck."

    scene r645 with hpunch
    n "Abruptly sitting up, she takes a quick look around at her surroundings."
    n "The smell of the air around her. The feel of the wind on her naked skin all tell her that she somehow made it out."
    call zvid39 from _call_zvid39
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r646 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z913.mp3")
    Zoey.tc "Okay [Zoey.c]. Just stay calm."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z914.mp3")
    Zoey.tc "Maybe it was all a dream?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z915.mp3")
    Zoey.tc "A rock hit me when the cave collapsed."

    scene r647 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z916.mp3")
    Zoey.tc "That makes the most sense."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z917.mp3")
    Zoey.tc "That water was so dirty and I'm still covered in it."

    scene r648 with dissolve
    play sound "audio/sfx/swim1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z918.mp3")
    Zoey.tc "Just clean myself up... "
    stop sound fadeout 2.0
    scene r649 with dissolve
    play sound "audio/sfx/swim2.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z919.mp3")
    Zoey.tc "Feels so nice... "
    stop sound fadeout 2.0
    scene r650 with dissolve
    play sound "audio/sfx/swim3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z920.mp3")
    Zoey.tc "How long have I been out here? Hours? Days? Weeks?"
    stop sound fadeout 2.0
    scene r651 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z921.mp3")
    Zoey.tc "I'm so confused."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z922.mp3")
    Zoey.tc "Just need to start walking. I've got to get back to civilization."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z923.mp3")
    Zoey.tc "Somehow."

    scene r652 with dissolve
    play sound"audio/sfx/footsteps5.ogg"
    n "After walking a few minutes, the sound of two women arguing grabs her attention."
    stop sound fadeout 2.0
    scene r653 with dissolve
    Calysta.c "You little fucking skank!"
    Calysta.c "Where the fuck are we?"
    Calysta.c "What the fuck have you done!!"

    scene r654 with dissolve
    Calysta.c "I had everything under control!"
    Calysta.c "How are you even here?"
    Calysta.c "YOU'RE SUPPOSED TO BE DEAD!!"

    scene r655 with dissolve
    Harmony.c "{i}(coughing){/i}... too bad, {i}(cough){/i} so sad moth-ball...{i}(cough){/i}... "
    Harmony.c "...can't {i}(cough){/i}... kill us {i}(cough){/i}... [Harmony.last_name]'s that easy... "
    Harmony.c "... the joke's {i}(cough){/i}... on you... hehe... {i}(cough){/i} hehe... "

    scene r656 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z924.mp3")
    Zoey.c "STOP!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z925.mp3")
    Zoey.c "You're choking her!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z926.mp3")
    Zoey.c "You're going to kill her!!"

    scene r657 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z927.mp3")
    Zoey.tc "Oh... my head... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z928.mp3")
    Zoey.tc "What's going on..."
    Harmony.c "(muffled) she can't kill me here, [Zoey.short_name]."
    Harmony.c "(muffled)... can't kill anyone anymore... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z929.mp3")
    Zoey.tc "Ahh... so dizzy."
    Harmony.c "(muffled) Welcome back by the way... "
    Harmony.c "(muffled)... you did it. The spell worked!"

    scene r658 with dissolve
    play sound "audio/sfx/fall2.ogg"
    n "With those last words of victory in her head, [Zoey.c] passes out in a naked pile on the forest floor."

    scene r659 with dissolve
    Harmony.c "Hello??"
    Harmony.c "Helloooooo?"
    Harmony.c "You still with me champ?"
    Harmony.c "Come on. Open them eyes."
    Harmony.c "Ground control to Major [Zoey.c]."
    Harmony.c "(snapping her fingers) Right here babe. Hello."

    scene r660 with dissolve
    Harmony.c "Hooray! There you are!"
    Harmony.c "Nice to see you awake!"
    Harmony.c "We were starting to get worried."
    Calysta.c "humphf... speak for yourself."

    scene r661 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z930.mp3")
    Zoey.c "What's going on?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z931.mp3")
    Zoey.c "How? I thought you were a goner?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z932.mp3")
    Zoey.c "How are you here?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z933.mp3")
    Zoey.c "Who... who is this?"

    scene r662 with dissolve
    Harmony.c "Oh! I'm sorry!"
    Harmony.c "Where are my manners?"
    Harmony.c "[Zoey.c], this is [Calysta.c]."
    Harmony.c "I know, I know. She looks a lot different than what you're used to."
    Harmony.c "This is her true form. The way she really looks when she's not trying to be all mean and scary."

    scene r663 with dissolve
    Calysta.c "I'd say it's a pleasure, but I'd be lying."

    scene r664 with dissolve
    Harmony.c "Don't mind her grouchy old attitude."
    Harmony.c "I bet that under all that anger, she's a real sweet cookie."
    Harmony.c "Isn't that right you stinky old cutie-pie?"

    scene r665 with dissolve
    play sound "audio/sfx/crackling.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z934.mp3")
    Zoey.c "Okay, so she was about to kill me back there. Wherever, there was."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z935.mp3")
    Zoey.c "What's stopping her from trying again?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z936.mp3")
    Zoey.c "Kind of feel like I want to continuing living. Know what I mean?"

    scene r666 with dissolve
    Harmony.c "That's the best part, [Zoey.short_name]!"
    Harmony.c "She's trapped in your body... actually, we both are!"
    Harmony.c "It was the potion, [Zoey.c]. That's why you had to drink it. It bonded the three of us together!"
    Harmony.c "When you drank it, you became a vessel for both HER and I!! We're the keys remember?"
    Harmony.c "With both keys inside you, you were able to pass through the veil between the worlds."
    Harmony.c "AND... as an added bonus... SHE'S POWERLESS HERE!!" 
    Harmony.c "Super friggin' cool if you ask me... sorry for swearing. I'm just excited! hehe"
    Harmony.c "Girl party all day, everyday!"

    scene r667 with dissolve
    Harmony.c "Never mind that right now though. I can explain it all later."
    Harmony.c "There's a cabin just over that ridge there."
    Harmony.c "Let's check it out. Hopefully there's some clothes and a bit of food for you there."

    scene r668 with dissolve
    Calysta.c "Enjoy this while you can my pet."
    Calysta.c "You and that bubble-headed tart over there got lucky."
    Calysta.c "The first opportunity I get, you will both suffer."
    n "With that, [Calysta.c]'s turns around and makes her way towards the cabin."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z937.mp3")
    Zoey.c "Charming lady."
    scene r669 with dissolve
    play sound "audio/sfx/footsteps5.ogg"
    n "Not recognizing the cabin, [Zoey.c] cautiously makes her way around the side. Careful to not draw any unwanted attention."
    stop sound fadeout 2.0
    scene r670 with dissolve
    Harmony.c "I don't think there's anyone here right now [Zoey.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z938.mp3")
    Zoey.c "You can't be too sure."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z939.mp3")
    Zoey.c "I've had some pretty bad luck these last few days." 

    scene r671 with dissolve
    Calysta.c "She's sure."
    Calysta.c "It belongs to some old-timer. We saw him leave a while ago."
    Harmony.c "That's right! He's been going back and forth between the cave and the cabin."
    Harmony.c "I think he's a bit of a scavenger. He's been bringing clothing and bits of equipment back all day."
    Harmony.c "Let's pop in and see what's on the menu shall we?"
    stop sound fadeout 2.0
    scene r672 with dissolve
    play music "audio/music/Demon Sound - Leaves on Our Skin V2.ogg" fadein 2.0
    play sound "audio/sfx/door7.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z940.mp3")
    Zoey.c "Coast is clear."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z941.mp3")
    Zoey.c "Let's do this quickly."

    scene r673 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z942.mp3")
    Zoey.c "Wait a second!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z943.mp3")
    Zoey.c "Some of this is our stuff!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z944.mp3")
    Zoey.c "The old Spanish map. The sailors diary..."

    scene r674 with dissolve
    $ Zoey.add_item("rachelbracelet")
    play sound "audio/sfx/grab3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z945.mp3")
    Zoey.c "... [Rachel.c]'s... bracelet... "
    $ voice("<volume 0.83>audio/voice/v024/zoey/z946.mp3")
    Zoey.c "She... didn't make it. Did she?"

    scene r675 with dissolve
    Harmony.c "Don't worry about [Rachel.c]. She's tough as nails, [Zoey.c]."
    Harmony.c "We'll find her."
    Harmony.c "I promise."

    scene r676 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z947.mp3")
    Zoey.c "You're right."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z948.mp3")
    Zoey.c "No time for tears. I'll gather up whatever I can and we'll get out of here."

    scene r677 with dissolve
    Calysta.c "You know, there's something strangely arousing about being in this body."
    Calysta.c "Being in this realm."
    Calysta.c "Everything is extra... sensitive."

    scene r678 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z949.mp3")
    Zoey.c "Uh huh. Sensitive like how?"

    scene r679 with dissolve
    play sound "audio/sfx/dressup.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z950.mp3")
    Zoey.c "Like, are you feeling emotional?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z951.mp3")
    Zoey.c "Scared?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z952.mp3")
    Zoey.c "Need a good cry maybe?"

    scene r680 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z953.mp3")
    Zoey.c "Sensitive can mean a LOT of different things, you know?"

    scene r681 with dissolve
    Calysta.c "My pussy is sensitive you nitwit."
    Calysta.c "I'm the goddess of corruption, [Zoey.c]."
    Calysta.c "Every step I take, my pussy leaks more and more."
    Calysta.c "The wind blowing across my chest makes my nipples so hard."
    Calysta.c "Everything makes me horny."

    scene r682 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z954.mp3")
    Zoey.c "Bit more info than I really wanted there, [Calysta.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z955.mp3")
    Zoey.c "Not even sure what to say."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z956.mp3")
    Zoey.c "Not much I can do for you, sorry."

    scene r683 with dissolve
    Calysta.c "That's where you're wrong."
    Calysta.c "I can think of a number of things you can do to help."

    scene r684 with dissolve
    Calysta.c "We can start with you putting those sweet lips on my swollen clit."
    Calysta.c "Seems like a wonderful solution to me."

    scene r685 with hpunch
    Harmony.c "Hey! Hands off!"
    Harmony.c "Don't be such a perv. JEEZ!"
    Harmony.c "You're only here a few hours and you're already acting like a total whore."
    Calysta.c "You forget so soon... that IS what I am."

    scene r686 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z957.mp3")
    Zoey.c "Enough. No one's eating anyone's pussy right now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z958.mp3")
    Zoey.c "I'm getting out of here and heading home."
    scene r687 with dissolve
    play sound "audio/sfx/footsteps3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z959.mp3")
    Zoey.tc "Home. I feel like I've been gone forever."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z960.mp3")
    Zoey.tc "What am I even going to say?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z961.mp3")
    Zoey.tc "Sorry I've been gone so long. By the way, what day is it?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z962.mp3")
    Zoey.tc "Yeah, great thinking [Zoey.c]. That's not suspicious at all."
    stop sound fadeout 2.0
    scene r688 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z963.mp3")
    Zoey.tc "On top of that, I need to think of something for [Rachel.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z964.mp3")
    Zoey.tc "She pretty much just vanished."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z965.mp3")
    Zoey.tc "People are going to ask questions."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z966.mp3")
    Zoey.tc "I'll figure something out. The truth is definitely NOT an option though."

    scene r689 with dissolve
    play sound "audio/sfx/truck1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z967.mp3")
    Zoey.tc "Argh... I've been walking forever."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z968.mp3")
    Zoey.tc "At this rate I might make it home for Christmas."
    n "No sooner had the thought gone through her head, a tractor trailer rolled down the road from behind her, slowing down and pulling up beside her."
    stop sound fadeout 2.0
    scene r690 with dissolve
    play sound "audio/sfx/brake.ogg"
    n "Popping the passenger door open, the driver gives [Zoey.c] a friendly greeting."
    Cletus.c "Well, hot diggity damn! Nearly choked on a rib bone seein' you out here!"
    n "[Cletus.c] takes a good look at [Zoey.c]"
    Cletus.c "You doin' alright there, little lady? You look like you been dragged through a knothole backwards."

    scene r691 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z969.mp3")
    Zoey.c "Hi Mister."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z970.mp3")
    Zoey.c "Awfully glad to see you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z971.mp3")
    Zoey.c "Don't suppose you have room for one more?"

    scene r692 with dissolve
    Cletus.c "Well, shoot! 'Course ya can!"
    play sound "audio/sfx/chips.ogg"
    n "[Cletus.c] leans over and violently shoves a pile of empty burger wrappers and a stack of 'Trucker Hotties' magazines onto the floor."
    Cletus.c "Don't mind the mess none, that's just my filin' cabinet. Hop on up, darlin'!"

    scene r693 with dissolve
    play sound "audio/sfx/door8.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z972.mp3")
    Zoey.c "Thanks a million. I feel like I've been walking for days."
    n "The cab smells strongly of diesel, pine air freshener, and spicy beef jerky."
    Cletus.c "I hear ya. My dogs get to barkin' if I walk further than the buffet line."
    Cletus.c "So, where ya headed?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z973.mp3")
    Zoey.c "Heading to the city. Back home."

    scene r694 with dissolve
    Cletus.c "Hoo-wee. You're a long ways from civilization, sugar-cube."
    Cletus.c "Well, ain't that somethin'! Just so happens I'm headin' that way my own self!"
    Cletus.c "How'd a city gal end up out here in the sticks anyways?"
    stop sound channel "background" fadeout 2.0

    scene r695 with dissolve
    play sound "audio/sfx/driving.ogg" channel "background" loop fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z974.mp3")
    Zoey.c "I, uh... well, I went for a hike yesterday morning, like I always do."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z975.mp3")
    Zoey.c "I guess I got a bit turned around and didn't really realize I was lost until it was too late."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z976.mp3")
    Zoey.c "I walked around for a bit, trying to retrace my steps, but it was getting late and couldn't really see anything."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z977.mp3")
    Zoey.c "I ended up sleeping in a little cave."
    Cletus.c "A cave?! Lord have mercy."
    n "[Cletus.c] reaches into a bag on the dash and holds out a dark, shriveled piece of meat."
    Cletus.c "You want a spicy pickled gizzard? It'll put the color back in yer cheeks."
    n " Disgust ran across [Zoey.c]'s face but she hid it, trying not to offend her host."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z978.mp3")
    Zoey.c "Oh, uh, no thank you. I just need the ride."
    scene r696 with dissolve
    Cletus.c "Suit yerself. More for me."
    n "He pops the whole thing in his mouth and chews loudly."
    Cletus.c "Well, ain't that quite the adventure!"
    Cletus.c "You must've been born under a lucky star, I reckon! Or maybe the right side of the chicken coop!"
    Cletus.c "These woods go on and on for days."
    Cletus.c "This road's like a needle in a haystack."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z979.mp3")
    Zoey.c "Yeah... pretty lucky I guess."
    Cletus.c "Why don't ya rest them pretty eyes? I gotta listen to my talk radio show anyways. It's about aliens stealin' cattle."
    Cletus.c "Don't ya worry. I'll lower the volume, you won't hear a thing. Unless you want to?"
    Cletus.c "We got a ways to go."

    scene r697 with dissolve
    n "Despite the smell of beef jerky and the faint sound of radio, exhaustion takes its toll."
    n "[Zoey.c] closes her eyes and within seconds is sleeping soundly."
    stop sound channel "background" fadeout 2.0

    scene r968 with dissolve
    play sound "audio/sfx/wind5.ogg" channel "background" loop fadein 2.0
    n "A couple uneventful hours pass, allowing [Zoey.c] some much needed rest."
    play sound "audio/sfx/brake.ogg"
    n "An abrupt stop and the hiss of air brakes wakes her from her slumber."
    scene r969 with dissolve
    Cletus.c "Rise and shine, sleeping beauty! Time to put yer boots on the gravel."
    Cletus.c "End of the line."

    scene r970 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z980.mp3")
    Zoey.c "End of the road?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z981.mp3")
    Zoey.c "I thought you said you were heading back to the city?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z982.mp3")
    Zoey.c "Where are we?" 

    scene r971 with dissolve
    Cletus.c "My bad princess."
    Cletus.c "Boss-man called me on the box. Said change of plans."
    Cletus.c "Got a delivery to pick up at this here depot."
    Cletus.c "This is as far as I can get ya. Gotta obey the bigman, ya know?"

    scene r972 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z983.mp3")
    Zoey.c "You can't be serious??"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z984.mp3")
    Zoey.c "Are we even close?"
    Cletus.c "Still a few hours drivin'... on foot? Shoot, you lookin' at a day and a half hike."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z985.mp3")
    Zoey.c "This can't be happening..."

    scene r973 with dissolve
    Calysta.c "What are you worried about?"
    Calysta.c "Don't go getting yourself all worked up."

    scene r974 with dissolve
    Calysta.c "There's a very simple solution to your little problem."
    Calysta.c "One that we can all enjoy."

    scene r975 with dissolve
    Calysta.c "Our driver here obviously thinks you're... how would he say?"
    Calysta.c "Pretty as a mess of fried catfish?"
    Calysta.c "Use that to your advantage."
    Calysta.c "Make the drive worth his time."

    scene r976 with dissolve
    play sound "audio/sfx/touch1.ogg"
    Calysta.c "Pull out his redneck cock... "
    Calysta.c "And slide it nice and deep down your throat."
    Calysta.c "Make it nice and sloppy. Gag and drool on it a little bit."
    Calysta.c "I promise. He'll do whatever you ask."

    scene r977 with hpunch
    Harmony.c "Whoa! Whoa! Gross!"
    Harmony.c "Get your nasty finger out of my mouth."
    Harmony.c "I can only imagine the dirty places that thing has been."
    Calysta.c "Tight, hot, dirty places my dear... and lots of them."
    Harmony.c "Oh my god. That's just nasty. Now I need to brush my teeth... and rip out my tongue."

    scene r978 with dissolve
    Harmony.c "Anyway. Back to the issue."
    Harmony.c "You don't need to whore yourself out like this tart suggested."
    Harmony.c "Just be straightforward and honest with him."
    Harmony.c "I've got a good feeling about him."
    Harmony.c "I think he'll help you out of the goodness of his heart"
    Calysta.c "{i}(scoffs){/i}"
   
    scene r979choice with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z986.mp3")
    Zoey.tc "There's no way I can walk back to the city. It's just too far."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z987.mp3")
    Zoey.tc "[Harmony.c] is right. He seems like a nice guy."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z988.mp3")
    Zoey.tc "But at the same time, he's a trucker and got a job to do."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z989.mp3")
    Zoey.tc "Probably horny as hell too. Of course."
    menu:
        "Convince him ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Harmony.c]{/color}{/i}, {color=e60712}{i}-1 [Calysta.c]{/color}{/i}) ":
            $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Harmony, CharacterType.ZOEY, 1), (Calysta, CharacterType.ZOEY, -1)])
            scene r980no1 with dissolve
            n "Overwhelmed with emotion, [Zoey.c] can't help but to begin quietly sobbing."
            Cletus.c "Whoa now, turn off the waterworks, darlin'! Ain't no reason to spring a leak."
            Cletus.c "Hell, I'm sure you can stick a thumb out and catch another ride in no time."

            scene r980no2 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z990.mp3")
            Zoey.c "No. No, it's not that."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z991.mp3")
            Zoey.c "I'm just thinking about someone. Someone I really cared for."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z992.mp3")
            Zoey.c "Thinking what she would do in my shoes."
            Cletus.c "Well then? What WOULD she do?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z993.mp3")
            Zoey.c "It doesn't matter anymore what she'd do."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z994.mp3")
            Zoey.c "She's gone."

            scene r980no3 with dissolve
            Cletus.c "I sure am sorry to hear that. Passed on did she?"
            Cletus.c "Always difficult to lose a loved one."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z995.mp3")
            Zoey.c "Yeah... you could say that."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z996.mp3")
            Zoey.c "I'm just so lost without her sometimes."
            Cletus.c "Tell ya what. Dry them eyes."
            Cletus.c "To hell with the boss-man. I'll get ya home. Just a few extra miles won't kill nobody."

            scene r980no4 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z997.mp3")
            Zoey.c "Really?!?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z998.mp3")
            Zoey.c "You will?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z999.mp3")
            Zoey.c "Oh, [Cletus.c]. I don't know what to say!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1000.mp3")
            Zoey.c "Thank you so much!"

            scene r980no5 with dissolve
            Harmony.c "See [Zoey.c]?"
            Harmony.c "Honesty and kindness always go hand in hand."
            Harmony.c "You don't always have to spread your legs like slut-chops back there."

            scene r980no6 with dissolve
            Harmony.c "{i}(whispering){/i} And we will find [Rachel.c]."
            Harmony.c "I haven't felt her presence in a while, but I know she's still alive."
            Harmony.c "If she had died, I think I'd feel an... emptiness."
            Harmony.c "I don't feel empty. I feel hopeful."

            scene r980no7 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            Harmony.c "Hopeful and happy."
            Harmony.c "Happy to be a part of your life, [Zoey.c]."
            Harmony.c "Just remember how much [Rachel.c] loves you."
            Harmony.c "And that I love you too."
            call zvid27 from _call_zvid27
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene r980no8 with dissolve
            Harmony.c "Now, turn that frown upside down and give me a big smile!"
            stop music fadeout 2.0

         

        "'Convince him'({color=8006d6}{i}+1 COR{/color}{/i}, {color=e809ce}{i}+1 [Calysta.c]{/color}{/i}, {color=e60712}{i}-1 [Harmony.c]{/color}{/i})":
            call z04_7 from _call_z04_7
            
    stop music fadeout 2.0
    stop sound channel "background" fadeout 2.0
    call screen transition_screen(_("SEVERAL HOURS LATER...")) with dissolve
    scene r982 with dissolve
    play music "audio/music/Demon Sound - Leaves on Our Skin V4.ogg" fadein 2.0
    play sound "audio/sfx/map.ogg" channel "background" loop fadein 2.0
    play audio "audio/sfx/brake.ogg"
    n "Finally arriving home, her ride becomes nothing but a memory as he drives away."
    n "A warm feeling of nostalgia fills her, but also something deeper."
    n "A sadness that hurts more than any physical pain would ever."
    stop sound channel "background" fadeout 2.0
    stop sound fadeout 2.0
    scene r983 with dissolve
    play sound "audio/sfx/knock1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1055.mp3")
    Zoey.tc "Just breathe. Just walk inside. Don't break now... not here."

    scene r984 with hpunch
    play sound "audio/sfx/door2.ogg"
    n "The door bursts open before her hand even reaches the knob."
    n "[Valeria.c] stands there, eyes wide, trembling, equal parts fury and overwhelming relief."
    $ voice("audio/voice/v024/val/v1.mp3")
    Valeria.c "Where in the name of all that's good and holy have you been, young lady?!"
    $ voice("audio/voice/v024/val/v2.mp3")
    Valeria.c "Do you have any idea how worried I've been?!"

    scene r985 with dissolve
    play sound "audio/sfx/hug1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1056.mp3")
    Zoey.tc "Don't cry. Hold it together. Don't fall apart in front of her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1057.mp3")
    Zoey.c "I'm so, so sorry, mom."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1058.mp3")
    Zoey.c "I never wanted to scare you."

    scene r986 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1059.mp3")
    Zoey.tc "Just say it. Say the lie. Get through this without breaking."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1060.mp3")
    Zoey.c "I was helping [Rachel.c] at her place, and the phone reception there was awful."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1061.mp3")
    Zoey.c "I tried calling. I swear I did. Nothing went through."

    scene r987 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1062.mp3")
    Zoey.c "I'm just... really happy to be home."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1063.mp3")
    Zoey.c "Love you, mom."

    scene r988 with dissolve
    n "She slips past her before her voice cracks, heading straight for her room."
    n "[Valeria.c] watches her go, breath caught in her throat."
    $ voice("audio/voice/v024/val/v3.mp3")
    Valeria.c "Love you too, cupcake..."
    $ voice("audio/voice/v024/val/v4.mp3")
    Valeria.tc "Something's off. I can feel it in my bones."

    scene r990 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1064.mp3")
    Zoey.tc "Home..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1065.mp3")
    Zoey.tc "I didn't think I'd ever make it back."

    scene r991 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1066.mp3")
    Zoey.tc "How am I supposed to find you, [Rachel.c]...?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1067.mp3")
    Zoey.tc "Where do I even begin...?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1068.mp3")
    Zoey.tc "Even if I got back to the cave, everything collapsed. There's no way in."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1069.mp3")
    Zoey.tc "Are you still there... trapped... hurt... alone?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1070.mp3")
    Zoey.tc "I'm so tired. None of this makes any sense..."

    scene r992 with dissolve
    play sound "audio/sfx/paper.ogg"
    Harmony.c "Hey… breathe, okay?"
    Harmony.c "We still have a place to start, this list."
    Harmony.c "One of you grabbed it when you took my ring. Smart move."

    scene r993 with dissolve
    Harmony.c "Someone on here knows something."
    Harmony.c "Who shot you."
    Harmony.c "Where [Rachel.c] went."
    Harmony.c "What really happened in that cave."

    scene r994 with dissolve
    Harmony.c "And no matter how dark it gets... "
    Harmony.c "I'm not leaving you alone in this."
    Harmony.c "We'll uncover the truth. Every last piece."

    scene r995 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1071.mp3")
    Zoey.c "I don't care about any of that, [Harmony.c]..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1072.mp3")
    Zoey.c "I just want to find her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1073.mp3")
    Zoey.c "I need to know she's safe."

    scene r996 with dissolve
    Harmony.c "I know, [Zoey.short_name]."
    Harmony.c "I know. And we will."
    Harmony.c "Together. Every step."
    Harmony.c "But for now... rest."
    Harmony.c "Please. You've earned that much."
    stop sound fadeout 2.0
    call screen transition_screen(_("LATER THAT NIGHT...")) with dissolve
    scene r997 with dissolve
    play music "audio/music/horror.ogg" fadein 2.0
    play sound "audio/sfx/horror1.ogg" channel "background" loop fadein 2.0
    n "... "

    scene r998 with dissolve
    Calysta.c "Precious, precious [Zoey.c]."
    Calysta.c "So peaceful and unaware."

    scene r999 with dissolve
    Calysta.c "Things are only just beginning my dear."
    Calysta.c "Rest while you can."
    Calysta.c "Soon, you may never have the chance again."

    scene r1000 with dissolve
    Calysta.c "So young."

    scene r1001 with dissolve
    Calysta.c "So very innocent."

    scene r1002 with dissolve
    play sound "audio/sfx/kiss3.ogg"
    Calysta.c "The ignorance and vigor of your youth will give me what I desire."

    scene r1003 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1074.mp3")
    Zoey.c "Hmm?!?!"

    scene r1004 with dissolve
    Calysta.c "Fear not my dear."
    Calysta.c "What you see is what's already in your mind."

    scene r1005 with dissolve
    Calysta.c "I have no power over you here."
    Calysta.c "I can only try and guide you through what your future holds."
    
    scene r1006 with dissolve
    Calysta.c "What the future holds... "
    Calysta.c "For all of you."

    scene r1007 with dissolve
    Calysta.c "Search deep within your soul."
    Calysta.c "Difficult choices will have to be made. Choices that will shape the future of all you hold dear in this life."
    Calysta.c "The time to be true to yourself is fast approaching."
    stop music fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene r1008 with dissolve
    play music "audio/music/regularday4.ogg" fadein 2.0
    play sound "audio/sfx/fear.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1075.mp3")
    Zoey.c "WHAT THE FUCK?!?!"

    scene r1009 with dissolve
    $ voice("audio/voice/v024/val/v5.mp3")
    Valeria.c "Oh! Good!"
    $ voice("audio/voice/v024/val/v6.mp3")
    Valeria.c "You're up."

    scene r1010 with dissolve
    $ voice("audio/voice/v024/val/v7.mp3")
    Valeria.c "You coming to breakfast?"
    Calysta.c "I'm sure there's lots of tasty things to eat [Zoey.c] hehe"

    scene r1011 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1076.mp3")
    Zoey.c "Um, yeah. Sure mom."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1077.mp3")
    Zoey.c "I'll join you guys soon."

    scene r1012 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1078.mp3")
    Zoey.c "Just give me a second." 
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1079.mp3")
    Zoey.c "I'm still pretty tired."

    scene r1013 with dissolve
    $ voice("audio/voice/v024/val/v8.mp3")
    Valeria.c "Sounds great sweetie."
    $ voice("audio/voice/v024/val/v9.mp3")
    Valeria.c "Don't take too long."
    $ voice("audio/voice/v024/val/v10.mp3")
    Valeria.c "You don't want it to get cold."

    scene r1014 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1080.mp3")
    Zoey.c "The hell is wrong with me?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1081.mp3")
    Zoey.c "That dream... what did she mean, 'true to myself'?"
    stop music fadeout 2.0
    call screen transition_screen(_("A PLACE FORGOTTEN BY TIME.")) with dissolve
    scene r1015 with dissolve
    play music "audio/music/Demon Sound - Neon City.ogg" fadein 2.0
    play sound "audio/sfx/warehouse1.ogg" channel "background" loop fadein 2.0
    Celeste.c "[Rachel.c]... Oh, [Rachel.c]..."

    scene r1016 with dissolve
    Celeste.c "You still with us?"
    Celeste.c "Still hanging in there?"

    scene r1017 with dissolve
    Celeste.c "Not too cold are you?"
    Celeste.c "It IS a bit damp in here though isn't it?"
    Celeste.c "You'll catch your death in these kind of conditions."

    scene r1018 with dissolve
    Celeste.c "Not that I'd have a problem with that. YOU have been a bad girl."
    Celeste.c "The sooner I can be rid of you for good, the better."
    Celeste.c "But that's going to have to wait for the time being."

    scene r1019 with dissolve
    Celeste.c "Fortunately for you, I can't kill you just yet."
    Celeste.c "You have something very important to me."
    Celeste.c "Now let's try this again... where is the FUCKING RING!!??"

    scene r1020 with dissolve
    play sound "audio/sfx/taperemove.ogg"
    Celeste.c "Still silence?"
    Celeste.c "Oh [Rachel.c]. Still nothing? If I didn't know better, I'd almost think you enjoy being tortured."
    Celeste.c "I've clearly trained you too well! Haha!"
    Celeste.c "No matter. I'll get it out of you. We have all the time in the world."
    Celeste.c "Every finger nail I pull. Every toe I cut off. Every bone I break."
    Celeste.c "You'll pray for death, but it will never come."
    Celeste.c "And know why it won't come. Don't you?"
    Celeste.c "You're hers now."
    Celeste.c "You'll be nothing but an empty husk. A vessel to be filled."

    scene r1021 with dissolve
    Rachel.c "(cough) You know what's funny, [Celeste.c]?"
    Rachel.c "All this talk about torture, pain, eternal suffering..."
    Rachel.c "And you STILL can't get a simple answer out of me."
    Rachel.c "Face it. You're losing your touch, old lady."

    scene r1022 with vpunch
    Celeste.c "You think you're clever, don't you?!"
    Celeste.c "Running that smart little mouth of yours while you're tied up like an animal?!"
    Celeste.c "Let me remind you of something, you pathetic brat."
    Celeste.c "Everything you EVER had in your miserable life? It's because of ME."
    Celeste.c "Without me, you're NOTHING. Just another piece of trash on the street."

    scene r1023 with dissolve
    Celeste.c "And now? You're all alone."
    Celeste.c "No one's coming for you."
    Celeste.c "No more family."
    Celeste.c "No more friends."
    Celeste.c "Even that stupid little slut you let me shoot."
    Celeste.c "Each and every one of them."
    Celeste.c "Dead."
    Celeste.c "You think you can stop me from contacting [Calysta.c]?"
    Celeste.c "You think stealing the ring will change anything?"
    Celeste.c "Look around you."
    Celeste.c "You'll die here in this hellhole."

    scene r1024 with dissolve
    play sound "audio/sfx/applebite.ogg"
    Celeste.c "I'm the only one left, [Rachel.c]"
    Celeste.c "I'm the only one who cares enough to keep you alive right now."

    scene r1025 with dissolve
    Celeste.c "I can't imagine the guilt you must feel."
    Celeste.c "Anyone who has ever been close to you, now rotting in the ground."
    Celeste.c "All of them... YOUR fault. Must be such a weight to carry around."

    scene r1026 with dissolve
    Celeste.c "But enough of that."
    Celeste.c "You must be hungry."

    scene r1027 with dissolve
    Celeste.c "You're going to need your strength for our next question and answer session."
    Celeste.c "Can't have you passing out during the fun."
    Celeste.c "{i}(whispering){/i} Remember, if it were up to me, I'd leave you here to decay like the filth you are."
    Celeste.c "Bon appetite!"

    scene r1028 with dissolve
    play sound "audio/sfx/lollipop2.ogg"
    n "With that, [Celeste.c] force feeds the partially chewed apple into [Rachel.c]'s gaping mouth."
    stop sound fadeout 2.0
    scene r1029 with vpunch
    n "[Rachel.c] leans forward as if to take a bite, her eyes filled with rage."
    n "But instead of the fruit, she lunges for [Celeste.c] ."

    scene r1030 with vpunch
    n "Celeste rips herself away, blood streaming down her chin, the apple rolling across the floor."
    Celeste.c "YAAAARRRGHHHHH!!!"
    Celeste.c "YOU FUCKING BITCH!!"
    Celeste.c "I'M GOING TO KILL YOU MY FUCKING SELF!!!!!"

    scene r1031 with dissolve
    Security "Ahem... "
    Security "Excuse me ma'am."
    Security "We have a problem."
    Security "You're needed right away."
    Security "We scoured the perimeter as ordered."
    Security "We couldn't find her, ma'am... but we found something regarding the... other matter."

    scene r1032 with dissolve
    Celeste.c "Enjoy the little time you have my dear."
    Celeste.c "When I return, we're going to pick up where we left off."
    Celeste.c "... and to start, I'm going to pull each and everyone one of those fucking teeth out of your head."

    scene r1033 with dissolve
    Celeste.c "I'll leave you to your thoughts."
    Celeste.c "You're a failure [Rachel.c]."
    Celeste.c "Ever since I took you in as a little girl, you've been a useless, pathetic failure."
    Celeste.c "A prolonged, torturous, violent death is the only thing you deserve at the end of your miserable life."

    scene r1034 with dissolve
    Celeste.c "Seems a fitting demise for such a waste."
    Celeste.c "Hope and pray as much as you'd like."
    Celeste.c "No one can save you now."

    scene r1035 with dissolve
    Rachel.tc "... [Zoey.c]... "
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    $ renpy.mark_label_seen("z04_1")
    $ renpy.mark_label_seen("z04_2")
    $ renpy.mark_label_seen("z04_3")
    $ renpy.mark_label_seen("z04_4")
    $ renpy.mark_label_seen("z04_5")
    $ renpy.mark_label_seen("z04_6")
    $ renpy.mark_label_seen("z04_7")

    $ renpy.notify(_("New Location Unlocked for Zoey: Deep Forest"))

    $ on_scene_unlock()
    return
label zvid01:
    show zvid01
    play sound "videos/v24/zoey/animation sounds/zvid01.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid01 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid02:
    show zvid02
    play sound "videos/v24/zoey/animation sounds/zvid02.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid02 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid03:
    show zvid03
    play sound "videos/v24/zoey/animation sounds/zvid03.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid03 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid04:
    show zvid04
    play sound "videos/v24/zoey/animation sounds/zvid04.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid04 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid05:
    show zvid05
    play sound "videos/v24/zoey/animation sounds/zvid05.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid05 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid06:
    show zvid06
    play sound "videos/v24/zoey/animation sounds/zvid06.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid06 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid07:
    show zvid07
    play sound "videos/v24/zoey/animation sounds/zvid07.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid07 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid08:
    show zvid08
    play sound "videos/v24/zoey/animation sounds/zvid08.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid08 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid09:
    show zvid09
    play sound "videos/v24/zoey/animation sounds/zvid09.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid09 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid10:
    show zvid10
    play sound "videos/v24/zoey/animation sounds/zvid10.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid10 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid11:
    show zvid11
    play sound "videos/v24/zoey/animation sounds/zvid11.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid11 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid12:
    show zvid12
    play sound "videos/v24/zoey/animation sounds/zvid12.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid12 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid13:
    show zvid13
    play sound "videos/v24/zoey/animation sounds/zvid13.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid13 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid14:
    show zvid14
    play sound "videos/v24/zoey/animation sounds/zvid14.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid14 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid15:
    show zvid15
    play sound "videos/v24/zoey/animation sounds/zvid15.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid15 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid16:
    show zvid16
    play sound "videos/v24/zoey/animation sounds/zvid16.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid16 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid17:
    show zvid17
    play sound "videos/v24/zoey/animation sounds/zvid17.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid17 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid18:
    show zvid18
    play sound "videos/v24/zoey/animation sounds/zvid18.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid18 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid19:
    show zvid19
    play sound "videos/v24/zoey/animation sounds/zvid19.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid19 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid20:
    show zvid20
    play sound "videos/v24/zoey/animation sounds/zvid20.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid20 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid21:
    show zvid21
    play sound "videos/v24/zoey/animation sounds/zvid21.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid21 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid22:
    show zvid22
    play sound "videos/v24/zoey/animation sounds/zvid22.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid22 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid23:
    show zvid23
    play sound "videos/v24/zoey/animation sounds/zvid23.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid23 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid24:
    show zvid24
    play sound "videos/v24/zoey/animation sounds/zvid24.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid24 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid25:
    show zvid25
    play sound "videos/v24/zoey/animation sounds/zvid25.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid25 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid26:
    show zvid26
    play sound "videos/v24/zoey/animation sounds/zvid26.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid26 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid27:
    show zvid27
    play sound "videos/v24/zoey/animation sounds/zvid27.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid27 with slow_dissolve
            stop sound fadeout 2.0
            return
    return
label zvid28:
    show zvid28
    play sound "videos/v24/zoey/animation sounds/zvid28.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid28 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid29:
    show zvid29
    play sound "videos/v24/zoey/animation sounds/zvid29.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid29 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid30:
    show zvid30
    play sound "videos/v24/zoey/animation sounds/zvid30.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid30 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid31:
    show zvid31
    play sound "videos/v24/zoey/animation sounds/zvid31.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid31 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid32:
    show zvid32
    play sound "videos/v24/zoey/animation sounds/zvid32.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid32 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid33:
    show zvid33
    play sound "videos/v24/zoey/animation sounds/zvid33.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid33 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid34:
    show zvid34
    play sound "videos/v24/zoey/animation sounds/zvid34.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid34 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid35:
    show zvid35
    play sound "videos/v24/zoey/animation sounds/zvid35.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid35 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid36:
    show zvid36
    play sound "videos/v24/zoey/animation sounds/zvid36.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid36 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid37:
    show zvid37
    play sound "videos/v24/zoey/animation sounds/zvid37.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid37 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid39:
    show zvid39
    play sound "videos/v24/zoey/animation sounds/zvid39.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid39 with slow_dissolve
            stop sound fadeout 2.0
            return
    return
label zvid40:
    show zvid40
    play sound "videos/v24/zoey/animation sounds/zvid40.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid40 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid41:
    show zvid41
    play sound "videos/v24/zoey/animation sounds/zvid41.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid41 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid42:
    show zvid42
    play sound "videos/v24/zoey/animation sounds/zvid42.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid42 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid43:
    show zvid43
    play sound "videos/v24/zoey/animation sounds/zvid43.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid43 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid44:
    show zvid44
    play sound "videos/v24/zoey/animation sounds/zvid44.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid44 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid45:
    show zvid45
    play sound "videos/v24/zoey/animation sounds/zvid45.ogg" loop
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid45 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label z04_1:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(cor=[(Zoey, 1)])
        $ Zoey.unlock_kink(_("BLOWJOB"))
    play music "audio/music/sensual1.ogg" fadein 2.0
    scene r134bj1 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z149.mp3")
    Zoey.c "Hey, soldier boy. We gonna be stuck here all night or what?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z150.mp3")
    Zoey.c "My arms are killing me and my ass... oh god, my ass is completely numb."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z151.mp3")
    Zoey.c "Seriously, what the fuck are you even looking for? A little lost girl? In the middle of the swamp?"

    scene r134bj2 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z152.mp3")
    Zoey.c "Your buddy has already hit the road. You could just untie me and let me go. No one would care."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z153.mp3")
    Zoey.c "Tell your General I ran off into the swamp. Problem solved."
    Soldier1.c "Nice try, but I don't think so. Keep quiet."

    scene r134bj3 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z154.mp3")
    Zoey.tc "Alright, time to make this interesting."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z155.mp3")
    Zoey.c "{i}(leaning closer, voice teasing){/i} You know... I can make time fly... real fast."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z156.mp3")
    Zoey.c "Maybe you'd like to see what I can do with just a little... persuasion?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z157.mp3")
    Zoey.c "Just a bit of fun, nothing too crazy... unless you're scared, huh?"
    n "The soldier freezes, completely caught off guard by her boldness."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z158.mp3")
    Zoey.c "{i}(grinning){/i} Oh, and I'm kinda hungry... think you could... feed me a little? Just a tiny favor."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z159.mp3")
    Zoey.c "Or are you gonna be a little bitch about it?"

    scene r134bj4 with dissolve
    Rachel.tc "Yes babe... keep teasing, keep him on edge."
    Rachel.tc "Push him just a little further... don't stop now."
    Rachel.tc "Almost there..."

    scene r134bj5 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    Soldier1.c "Hmm... didn't take long to change your tone, huh?"
    Soldier1.c "Looks like our little captive's a bit of a slut. Nice."
    Soldier1.c "Alright princess... Sure. I've got a little snack for you."
    n "He immediately exposes himself, rubbing it over [Zoey.c]'s face."

    scene r134bj6 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    Soldier1.c "Don't be shy now."
    Soldier1.c "We're gonna see just how hungry you are."

    scene r134bj7 with dissolve
    n "Approaching [Zoey.c], [Rachel.c] notices a barely visible third guard off to her left."
    n "Quickly shifting her strategy she stalks the oblivious guard, knowing she'd never reach [Zoey.c] with another threat in such close proximity "

    scene r134bj8 with dissolve
    n "From the corner of her eye [Zoey.c] sees her moving away."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z160.mp3")
    Zoey.tc "What the hell [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z161.mp3")
    Zoey.tc "Where the fuck are you going?"
    n "Resolved to maintain her distraction as long as necessary, she looks up at the soldier with fake, lust filled eyes."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z162.mp3")
    Zoey.c "I'm not just hungry. I'm starving."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z163.mp3")
    Zoey.c "Hopefully this will fill me up."

    scene r134bj9 with dissolve
    Soldier1.c "Girl, I'm gonna fill your guts with so much cum, you'll be tasting it for a week."
    Soldier1.c "Now, open up and say Ahh."

    scene r134bj10 with dissolve
    play sound "audio/sfx/sexslide9.wav"

    Zoey.c "Ahh... like this?... Aaahhhh... " #NO VOICE
    Soldier1.c "Perfect little slut. Just look at you. Fuck yeah."

    call zvid01 from _call_zvid01
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r134bj11 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    n "Kissing the head of his cock, her tongue works the underside of his glans."
    n "A small trickle of drool drips down to his sack."
    n "Maintaining eye contact she continues licking his shaft until it completely glistens with her spit." 
    call zvid02 from _call_zvid02
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r134bj12 with dissolve
    play sound "audio/sfx/hlup19.ogg"
    Soldier1.c "You're incredible."
    n "With that, he grips the base of his shaft and pushes his swollen cock deeper into her waiting mouth."

    scene r134bj13 with dissolve
    n "Her hands still tied behind her back, [Zoey.c] offers no resistance to the thick invading member."
    n "Relaxing her throat, she swallows more and more of the veiny cock with surprising ease." 

    scene r134bj14 with dissolve
    n "With the guard now completely preoccupied, [Rachel.c] silently closes the gap in seconds."

    scene r134bj15 with dissolve
    Rachel.c "{i}(whispering){/i} Excuse me sir?"

    scene r134bj16 with hpunch
    Soldier3.c "(startled) JESUS CHRIST!!"
    Rachel.c "Hi!"

    scene r134bj17 with dissolve
    play sound "audio/sfx/spell1.ogg"
    Rachel.c "{i}(whispering){/i} Goodnight."
    n "A sickening crack echoes through the swamp quickly replaced by the faint sound of [Zoey.c]'s slurping."

    scene r134bj18 with dissolve
    play sound "audio/sfx/lollipop2.ogg" loop
    n "Leaning forward, [Zoey.c] accepts the thick shaft deeply pounding her throat."
    Zoey.c "Mmm... GLURK... GLURK... GLURK... Mmm." #NO VOICE
    stop sound fadeout 2.0

    call zvid03 from _call_zvid03
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r134bj19 with dissolve
    play sound "audio/sfx/squish.ogg"
    Soldier1.c "What a good whore."
    n "His cock twitching in anticipation the guard begins losing control."
    Soldier1.c "Holy fucking hell!"
    Soldier1.c "You're the greatest cocksucker I've ever known!"
    Soldier1.c "Aaahhhh!! Here it comes!!"

    call zvid04 from _call_zvid04
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r134bj20 with dissolve
    play sound "audio/sfx/squirt1.ogg"
    n "Jets of hot cum immediately explode into [Zoey.c]'s mouth."
    n "The tight seal of her lips around the base of his cock not enough to hold back the flow as it escapes down her chin."

    scene r134bj21 with dissolve
    play sound "audio/sfx/man_moan2.ogg"
    Soldier1.c "GOD FUCKING DAMN BABY!"
    Soldier1.c "PHEW!"

    scene r134bj22 with dissolve
    Soldier1.c "Look at me."
    Soldier1.c "Don't waste it. Might be the only thing you eat for a while."
    Soldier1.c "Actually, once I tell the squad about that pretty mouth of yours, you'll have plenty to eat I'm sure! hahaha!"

    scene r134bj23 with dissolve
    n "Obediently [Zoey.c] collects the cum in her mouth at the back of her throat."

    scene r134bj24 with dissolve
    play sound "audio/sfx/gulp.ogg"
    n "And dutifully swallows every drop."

    scene r134bj25 with dissolve
    Soldier1.c "Open wide. Let me see."
    Soldier1.c "A hungry girl like you wouldn't waste anything would ya?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z165.mp3")
    Zoey.c "Ahh... all gone. Did I do good sir?"

    scene r134bj26 with dissolve
    Rachel.c "Good job, girl, keep him busy."
    stop music fadeout 2.0
    scene r134bj27 with dissolve
    play music "audio/music/Demon Sound - Shadows Fear the Spark - Rock.ogg" fadein 2.0
    n "[Rachel.c] once again crosses the small clearing separating them."
    n "Her movements deceptively quick and quiet."
    Soldier1.c "... back to base... give you all kinds... pass out... "
    n "As the oblivious soldier rambles on, [Zoey.c] can't hear a word. Her focus now fixated on [Rachel.c]'s rapid approach."
    n "A small smile creeps across her face."

    scene r134bj28 with vpunch
    play sound "audio/sfx/clothtight.ogg"
    Rachel.c "Surprise motherfucker!"
    play sound "audio/sfx/choking1.ogg"
    n "Her grapple instantly immobilizes the guard."
    Rachel.c "I couldn't help but overhear some pretty nasty things coming out of your face-hole trooper."
    Rachel.c "That's no way to speak to a lady now is it?"
    Rachel.c "Hope you don't speak to your mother with that dirty mouth."

    scene r134bj29 with dissolve
    Rachel.c "What do you think, [Zoey.short_name]?"
    Rachel.c "It's so terrible that innocent women like us have to deal with these kinds of pervs."
    Rachel.c "Anything you want to say to our new buddy before he joins his friends?"

    scene r134bj30 with vpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z166.mp3")
    Zoey.c "Hmmm, yeah, actually I do have something to say."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z167.mp3")
    Zoey.c "YOU NEED TO DRINK MORE PINEAPPLE JUICE!"
    play sound "audio/sfx/damage5.ogg"
    n "Mustering every ounce of rage in her body she drives her boot into the guards exposed groin, tearing and popping anything in its way."
    play sound "audio/sfx/screammale3.ogg"
    n "His screams of agony are quickly silenced at [Rachel.c]'s hands."

    scene r134bj31 with dissolve
    Rachel.c "{i}(chuckling){/i} More pineapple juice? Really? hehe"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z168.mp3")
    Zoey.c "What? It's true. He wanted me to swallow it. So I did."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z169.mp3")
    Zoey.c "He tasted gross."
    Rachel.c "Babe, you're absolutely crazy." 
    Rachel.c "All jokes aside, we've got to get out of here."
    Rachel.c "And fast."

    scene r134bj32 with dissolve
    Rachel.c "Gimme a second to get out of this stinky fucking gear."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z170.mp3")
    Zoey.c "[Rachel.short_name]? Who are these people?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z172.mp3")
    Zoey.c "Why the hell are they looking for you?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z173.mp3")
    Zoey.c "'Cause I know for a fact they're definitely NOT looking for me."

    scene r134bj33 with dissolve
    Rachel.c "[Zoey.short_name], trust me. Just a little bit longer, okay?"
    Rachel.c "I promised I'd tell you everything and I will."
    Rachel.c "Just not here. Not now."
    Rachel.c "It's way too fucking dangerous for us to be here any longer."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z174.mp3")
    Zoey.c "Too dangerous? Really? After all that's happened, you're telling me it's STILL dangerous?!"

    scene r134bj34 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z175.mp3")
    Zoey.c "Are you seriously kidding me, [Rachel.short_name]?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z176.mp3")
    Zoey.c "How much MORE danger are you expecting to throw at me?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z177.mp3")
    Zoey.c "I've been attacked by a crocodile, left alone in a river, kidnapped and tied up by some random military assholes..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z178.mp3")
    Zoey.c "The entire time with my tits and ass hanging out, might I add."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z179.mp3")
    Zoey.c "And just to top it all off?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z180.mp3")
    Zoey.c "Sucking some random sweaty cock to survive!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z181.mp3")
    Zoey.c "Honestly, if this isn't a nightmare, I don't know what is."
    Rachel.c "Heh... welcome to my life, babe."
    Rachel.c "But don't worry, you're safe now. I've got you."
    play sound "audio/sfx/ropecut1.ogg"
    scene r134bj35andesc9 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z182.mp3")
    Zoey.c "Yeah at least it's over for now."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z183.mp3")
    Zoey.c "Thanks for coming back for me [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z184.mp3")
    Zoey.c "Let's just get the fuck out of here... please."
    return

label z04_2:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, 1)])
        $ Zoey.unlock_kink(_("DOMINATION"))
        $ Rachel.unlock_kink(_("SUBMISSIVE"))
    play music "audio/music/Demon Sound - Signal in the Silence v3 (romance).ogg" fadein 2.0
    scene r212yes1 with dissolve
    n "[Zoey.c] takes a step forward and places her hands around [Rachel.c]."

    scene r212yes2 with dissolve
    n "Her fingers gently brushed a wet strand of [Rachel.c]'s hair away from her eyes"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z287.mp3")
    Zoey.c "I know it's raining, but I say we really should try this luxury couch."

    scene r212yes3 with dissolve
    n "The warm rain keeps falling, turning every drop into a slow rhythm against their skin. [Zoey.c]'s fingers trace the line of [Rachel.c]'s jaw, her voice dropping to a whisper."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z288.mp3")
    Zoey.c "You've been so strong for both of us. Maybe it's time you let go for a bit..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z289.mp3")
    Zoey.c "You've taught me plenty out here, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z290.mp3")
    Zoey.c "Maybe now it's my turn to show you a few things."

    scene r212yes4 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z291.mp3")
    Zoey.c "And trust me..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z292.mp3")
    Zoey.c "You're going to get much wetter."

    scene r212yes5 with dissolve
    play sound "audio/sfx/kiss3.ogg"
    n "Before [Rachel.c] can even reply, [Zoey.c]'s words melt into the rain between them."
    n "Their lips crash together, hungry, desperate, a spark igniting against the storm."
    n "Every drop sliding down their skin feels like fuel to the fire burning in that kiss."
    n "For a moment, the world around them disappears, leaving only heat, breath, and heartbeat."

    scene r212yes6 with dissolve
    n "Their lips crash again, [Zoey.c] taking the lead with effortless command, her confidence cutting through the rhythm of the falling rain."
    n "[Rachel.c] lets out a nervous giggle, clearly flustered but loving every second of [Zoey.c]'s dominance."

    scene r212yes7 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z293.mp3")
    Zoey.c "Lesson number one."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z294.mp3")
    Zoey.c "I'm the one calling the shots now, got it?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z295.mp3")
    Zoey.c "So just relax... and do exactly what I say."

    scene r212yes8 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z296.mp3")
    Zoey.c "Lesson number two."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z297.mp3")
    Zoey.c "Standing around in wet clothes like this? A total rookie move."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z298.mp3")
    Zoey.c "We should probably... fix that before one of us catches a cold."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z299.mp3")
    Zoey.c "Why don't you get these shorts off me?"

    scene r212yes9 with dissolve
    play sound "audio/sfx/unbuttoning.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z300.mp3")
    Zoey.c "Slowly, [Rachel.short_name]."
    stop sound fadeout 2.0
    scene r212yes10 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "[Rachel.c] kneels, her eyes locked with [Zoey.c]'s as she obeys. She pulls the shorts down, her breath catching as she reveals [Zoey.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z301.mp3")
    Zoey.c "What do you think, babe?"
    Rachel.c "You look... delicious."

    scene r212yes11 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z302.mp3")
    Zoey.c "Hmmm, and I'm so wet for you..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z303.mp3")
    Zoey.c "Now, the panties."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z304.mp3")
    Zoey.c "See my little heart? I think it's been waiting for you."

    scene r212yes12 with dissolve
    n "[Zoey.c] gently guides [Rachel.c] to lie back on the couch, leaning over her, her voice a soft whisper."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z305.mp3")
    Zoey.c "Lesson three."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z306.mp3")
    Zoey.c "Trust. Just trust me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z307.mp3")
    Zoey.c "Let me show you how good we can be together."

    scene r212yes13 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z308.mp3")
    Zoey.c "Do you trust me, [Rachel.c]?"

    scene r212yes14 with dissolve
    n "[Rachel.c] looks up at her, her eyes shining with unshed tears and pure adoration."
    Rachel.c "I do. I trust you more than anything."
    Rachel.c "I love you."

    scene r212yes15 with dissolve
    n "[Zoey.c]'s expression softens completely, all traces of playfulness replaced by overwhelming love. She leans down, capturing [Rachel.c]'s lips in a slow, deep kiss."
    n "When she pulls back, her forehead rests against [Rachel.c]'s."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z309.mp3")
    Zoey.c "I love you too, [Rachel.short_name]."

    scene r212yes16 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z310.mp3")
    Zoey.c "Good girl."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z311.mp3")
    Zoey.c "Now... just feel."

    scene r212yes17 with dissolve
    n "[Zoey.c]'s voice drops to a reverent whisper, her words a soft caress against [Rachel.c]'s skin."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z312.mp3")
    Zoey.c "My beautiful..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z313.mp3")
    Zoey.c "Brave..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z314.mp3")
    Zoey.c "Loving..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z315.mp3")
    Zoey.c "Girl."

    scene r212yes18 with dissolve
    play sound "audio/sfx/chpok3.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z316.mp3")
    Zoey.c "Lesson four is the most important of all, so listen closely..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z317.mp3")
    Zoey.c "Girls like you... deserve to feel everything."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z318.mp3")
    Zoey.c "Don't they?"
    n "[Rachel.c], already quivering with anticipation, can only manage a soft, whimpering 'yes'."

    scene r212yes19 with dissolve
    play sound "audio/sfx/insert.ogg"
    n "[Zoey.c]'s hand drifts lower, her fingers ghosting over [Rachel.c]'s breast."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z319.mp3")
    Zoey.c "They deserve to be touched like this..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z320.mp3")
    Zoey.c "Worshipped..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z321.mp3")
    Zoey.c "Adored..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z322.mp3")
    Zoey.c "Right?"

    scene r212yes20 with dissolve
    n "Her fingers continue their slow, deliberate path down [Rachel.c]'s torso, leaving a trail of fire in their wake."
    n "She pauses, her palm resting just above [Rachel.c]'s heat, feeling the desperate need radiating from her."
    n "The anticipation is almost too much to handle."

    scene r212yes21 with dissolve
    n "Continuing to gently circle her clit, [Zoey.c] leans in, her voice a low, intimate hum."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z323.mp3")
    Zoey.c "Now... tell me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z324.mp3")
    Zoey.c "What do you want, my love?"

    scene r212yes27 with dissolve
    n "Before [Rachel.c] can find the words, [Zoey.c]'s own desire shines in her eyes."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z325.mp3")
    Zoey.c "All this waiting has made me so hungry for you."

    scene r212yes28 with dissolve
    play sound "audio/sfx/lollipop2.ogg" loop
    $ voice("<volume 0.83>audio/voice/v024/zoey/z326.mp3")
    Zoey.c "And right now... you're the only thing I want to taste."
    n "[Zoey.c] lowers herself, her breath warm against [Rachel.c]'s sensitive skin."
    n "She presses a soft, open-mouthed kiss to her core, her tongue slowly exploring, savoring [Rachel.c]'s sweetness."
    stop sound fadeout 2.0
    scene r212yes29 with dissolve
    n "[Zoey.c] looks up from between [Rachel.c]'s thighs, her gaze full of adoration."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z327.mp3")
    Zoey.c "Touch yourself for me, babe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z328.mp3")
    Zoey.c "I want to see you feel good while I love you."

    scene r212yes30 with dissolve
    play sound "audio/sfx/chpok6.ogg" 
    n "Her finger effortlessly slides into [Rachel.c]'s soaking slit." 

    scene r212yes31 with dissolve
    play sound "audio/sfx/fingering.ogg" loop
    $ voice("<volume 0.83>audio/voice/v024/zoey/z329.mp3")
    Zoey.c "Your pussy is so tight and wet!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z330.mp3")
    Zoey.c "Such an attentive student!"
    n "Rubbing her clit with her thumb, [Zoey.c] continues her teasing onslaught."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z331.mp3")
    Zoey.c "Oh my! You REALLY like when I rub that hard clit don't you?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z332.mp3")
    Zoey.c "Your pussy got so much tighter!"
    stop sound fadeout 2.0
    scene r212yes32 with dissolve
    Rachel.c "Please [Zoey.short_name]!"
    Rachel.c "Please eat that pussy!" 

    scene r212yes33 with dissolve
    n "Looking down at her lover, a smile forms on her lips as she watches [Rachel.c]'s body twist and squirm in ecstasy."
    n "Reaching up, [Rachel.c] gently runs her fingers through [Zoey.c]'s soaking wet hair."
    n "Grabs a handful... "

    scene r212yes34 with dissolve
    play sound "audio/sfx/lollipop2.ogg" loop
    n "... and slams [Zoey.c]'s face back down between her plump pussy lips."
    n "Wrapping her legs around [Zoey.c]'s shoulders and neck, she face fucks her over and over."
    n "[Zoey.c] eagerly gives in to her aggression, allowing [Rachel.c] to have her way with her."  
    stop sound fadeout 2.0
    scene r212yes35 with hpunch
    play sound "audio/sfx/womanmoan15.ogg"
    Rachel.c "AHHHHHHH!!!"
    Rachel.c "TONGUE FUCK THAT PUSSY!!"
    Rachel.c "OH MY GOD!!"
    Rachel.c "KEEP GOING... ALMOST THERE!!"
    Rachel.c "STICK IT IN MY FUCKING ASS!!!!!!"
    Rachel.c "PLEEEEASE!!!" 

    scene r212yes36 with dissolve
    play sound "audio/sfx/fingering.ogg" loop
    play audio "audio/sfx/squirt1.ogg"
    n "Grabbing her thighs, [Zoey.c] tilts [Rachel.c]'s hips, giving her complete access."
    n "Driving her tongue deep into her ass, [Rachel.c] immediately squirts all over herself and [Zoey.c]'s face."
    Rachel.c "Ahh... fuuuuck... so fucking good... "
    Rachel.c "Get that fucking sweater off."
    Rachel.c "I want to see those beautiful tits of yours."
    stop sound fadeout 2.0
    scene r212yes37 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "Biting her lip in anticipation of what she knows is coming, [Zoey.c] immediately begins pulling the saturated sweater off her body."

    scene r212yes38 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    Rachel.c "Throw it over there and get your sweet pussy up here."
    Rachel.c "Right. Now."

    scene r212yes39 with dissolve
    Rachel.c "I want to feel you, [Zoey.short_name]."
    Rachel.c "I want to feel your hot pussy on mine."

    scene r212yes40 with dissolve
    n "The girls slowly start grinding their wet pussy's together."
    n "Their lips kissing like two lovers."
    n "Their juices mixed with the rain providing more than enough lubrication."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z333.mp3")
    Zoey.c "Oh fuck yeah, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z334.mp3")
    Zoey.c "So good... "

    scene r212yes41 with dissolve
    play sound "audio/sfx/fingeringslow.ogg" loop 
    n "Feeling [Rachel.c]'s clit rub her own, [Zoey.c] feels her orgasm building up."

    Zoey.c "{i}(breathlessly){/i} More [Rachel.short_name]!" #NO VOICE
    $ voice("<volume 0.83>audio/voice/v024/zoey/z336.mp3")
    Zoey.c "Come on! Fuck me!!"

    scene r212yes42 with dissolve
    play audio "audio/sfx/squirt1.ogg"
    Rachel.c "Alright babe, you asked for it!"
    n "Fucking her with everything she had left, [Rachel.c] finally pushes [Zoey.c] over the edge."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z337.mp3")
    Zoey.c "Fuuuuuuuuuckkkkk, Yeeeeeeeessssss!!!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z338.mp3")
    Zoey.c "Oh, fucking fuck yes... "
    stop sound fadeout 2.0
    stop sound channel "background" fadeout 2.0
    scene r212yes43 with dissolve
    play sound "audio/sfx/wind3.ogg" fadein 2.0 channel "background" loop
    n "As if on cue, the rain stops and the sun begins to shine on the two soaking wet lovers."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z339.mp3")
    Zoey.c "Would you look at that. It's like a cherry on top! hehe"

    scene r212yes44 with dissolve
    Rachel.c "No matter where you go or what you do, you always bring the light!"
    Rachel.c "Come here girlie."

    scene r212yes45 with dissolve
    Rachel.c "I love you babe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z340.mp3")
    Zoey.c "I love you more, [Rachel.short_name]."

    scene r212yes46 with dissolve
    play sound "audio/sfx/longkiss.ogg"
    n "Relaxing in each other's arms, the girls slowly and playfully lick the remaining pussy juices and saliva off each other's faces."
    
    call zvid05 from _call_zvid05
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r212yes47 with dissolve
    n "[Zoey.c] hugs [Rachel.c] tightly from behind. Her contentment pushing her to the edge of sleepiness."
    Rachel.c "Babe?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z341.mp3")
    Zoey.c "Hmmm?"
    
    call zvid06 from _call_zvid06
    $ config.menu_include_disabled = False
    $ side_choice = False
    
    scene r212yes47a with dissolve
    Rachel.c "I just... I just want you to know how much I really do love you."
    Rachel.c "I love you, and I'd never do anything to hurt you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z342.mp3")
    Zoey.c "I know babe and I love you too."

    scene r212yes47b with dissolve
    Rachel.c "I'm not a good person though, [Zoey.c]."
    Rachel.c "I've done a lot of terrible things in my life."
    Rachel.c "Things I regret every day."
    Rachel.c "Things I wish I could change."

    scene r212yes47c with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z343.mp3")
    Zoey.c "We can't change the past [Rachel.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z344.mp3")
    Zoey.c "The only thing we can do is pick up the pieces of yesterday and use them to create a better today."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z345.mp3")
    Zoey.c "I'll always be here to pick up those pieces with you babe."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z346.mp3")
    Zoey.c "We'll build our better today's, together."

    scene r212yes48 with dissolve
    n "Wiping her eyes as she rises up from the couch, [Rachel.c] makes her way toward the cabin."
    Rachel.c "Let's head inside and get changed. We really should get moving and hit the road."
    return

label z04_3:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Rachel, CharacterType.ZOEY, -1)])
        $ Rachel.unlock_kink(_("BLOWJOB"))
    play music "audio/music/sensual1.ogg" fadein 2.0
    scene r233punch16dontsave1 with dissolve
    n "Moving deeper into the compound, [Zoey.c] casts one last glance over her shoulder at [Rachel.c] before melting into the shadows."
    scene r233punch16dontsave2 with dissolve
    n "Realizing [Zoey.c] would need more time, and noticing the growing bulge straining against the Sergeant's uniform, [Rachel.c] silently sinks to her knees, gazing up at the suddenly breathless soldier."
    Rachel.c "Maybe it's the bump on my head, or maybe it's that impressive one in your pants, but I feel like you deserve something more than just a hug. Don't you think?"
    n "Speechless, the Sergeant simply grunts and frees his already aching cock from his gear."
    n "Trailing a fingertip across the pulsing head, she smiles softly, lips curling with mischief."
    Rachel.c "Mmm... good answer."
    Rachel.c "I suppose you'd like me to put THIS... "

    scene r233punch16dontsave3 with dissolve
    Rachel.c "... into my warm... eager... dripping mouth?"
    n "Her voice flows like heated honey, dripping with intention, as her fingers glide slowly down the length of his shaft."

    call zvid28 from _call_zvid28
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r233punch16dontsave4 with dissolve
    play sound "audio/sfx/kiss1.ogg"
    Rachel.c "Maybe just a few kisses first?"
    Rachel.c "It's really quite big... I'm not sure my little mouth can even open that wide."

    call zvid29 from _call_zvid29
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r233punch16dontsave5 with dissolve
    play sound "audio/sfx/handjob2.ogg" fadein 2.0 loop
    Rachel.c "I know what to do."
    Rachel.c "I'll just lick it all over first. That should make it slick enough to slide right down my throat."
    Rachel.c "Think that's a good idea?"
    n "Her tongue begins its slow journey along the underside of his shaft, swirling around his sensitive head before dragging back down the veiny length."
    n "The flawless rhythm of her strokes and teasing licks sends a violent shiver through him, edging the Sergeant dangerously close to release."

    call zvid30 from _call_zvid30
    $ config.menu_include_disabled = False
    $ side_choice = False

    stop sound fadeout 2.0
    scene r233punch16dontsave6 with dissolve
    play sound "audio/sfx/hlup19.ogg"
    n "Swallowing down half his member in one gulp, her tongue never stops its furious dance around his meat."
    n "Plunging his cock down her throat, wave after wave of pleasure washes over the sergeant."
    Rachel.c "Mmm... Yesshhhh... Glurk... Fill my mowf wiff your fat cock... Glurk..."
    call zvid40 from _call_zvid40
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r233punch16dontsave7 with dissolve
    n "Feeling the familiar sensation building up in his balls, the sergeant pulls his cock out of her mouth."
    n "Not missing a beat, she continues to slowly play with his head. Her fingers expertly dancing around, gradually drawing his cum out."
    Sergeant.c "Oh fuck yeah. Just like that... please... just... a... bit..."

    call zvid33 from _call_zvid33
    $ config.menu_include_disabled = False
    $ side_choice = False
    
    scene r233punch16dontsave8 with dissolve
    play sound "audio/sfx/cum3.ogg"
    Sergeant.c "MOOOORE!!!!!"
    Sergeant.c "AHHHHHHHH FUCK YEAH!!!!!"
    n "The first jet of hot cum explodes like a geyser from his head as [Rachel.c] continues smiling at him while still stroking."

    scene r233punch16dontsave9 with dissolve
    n "The thick splooge lands heavily across her nose, forehead and eye."
    n "His still pulsating cock telling her there's much more to come."

    scene r233punch16dontsave10 with dissolve
    play sound "audio/sfx/cum3.ogg"
    n "Closing her eyes, the second blast tears out of his cock. Somehow thicker than the first, once again covering her hair, nose and eyes."
    Sergeant.c "Holy fucking hell! You are certainly some kind of special whore!"
    Sergeant.c "Must be my lucky day! Damn!"

    scene r233punch16dontsave11 with dissolve
    n "Opening her eyes, [Rachel.c] stares up at the sergeant."
    n "As his post-nut clarity begins to kick in, he realizes something is different with the woman kneeling in front of him."
    n "Though still stroking his now semi-erect member, there's a calculating coldness behind her eyes."
    n "A buzz of what felt like static electricity surrounds him. The hair on his arms and neck now standing at attention."

    scene r233punch16dontsave12 with dissolve
    play sound "audio/sfx/spell1.ogg" fadein 2.0
    Rachel.c "Let's make this fun last a little longer, shall we?"
    n "With his hot, thick cum still dripping down her face, [Rachel.c] moves her hands to either side of his cock. The space between crackling with an otherworldly energy."

    scene r233punch16dontsave13 with dissolve
    n "The crackling intensifies as the heat coming from [Rachel.c]'s body increases."
    n "An overbearing pressure begins to fill his cock from the head to its base."
    n "His already hard unit instantly increases to twice its normal size."
    n "Smirking, her blue eyes burn like fire. A power very few have ever witnessed pours from her body."

    scene r233punch16dontsave14 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Sergeant.c "Please! Who the hell are you?"
    Rachel.c "You said it yourself, my sweet hero."
    Rachel.c "I'm just a whore... some kind of very special whore."
    n "A sudden surge, like ice-cold fire, detonates through his scrotum, shooting up his spine and stealing his breath."
    n "His balls, just like his cock, double in size once more, tightening and swelling with a frightening, aching pressure."
    Rachel.c "Shh... just breathe. Relax... and enjoy my gift."

    scene r233punch16dontsave15 with dissolve
    n "Popping his now massive cock back into her mouth, she begins sucking even harder."
    Rachel.c "We'll have to get rid of this pressure somehow won't we?"

    scene r233punch16dontsave16 with dissolve
    play sound "audio/sfx/squirt1.ogg"
    Rachel.c "That was tasty, but I still want more."
    Rachel.c "MUCH more."

    scene r233punch16dontsave17 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    n "Keeping his cock head in her mouth, she slips her right hand under him, hovering dangerously close to his swollen sack."
    n "Her knuckles tighten slowly, forming a merciless fist."
    Sergeant.c "W-wait... what are you?"
    n "Without warning, she drives her fist upward, a brutal impact that slams into the tender flesh with the precision of a trained execution."
    n "A white-hot shock explodes through his gut, ripping the air from his lungs, the pain so sharp it borders on nausea."

    scene r233punch16dontsave18 with dissolve
    play sound "audio/sfx/cum3.ogg"
    Sergeant.c "G-GHH!!"
    Rachel.tc "Oh, sweetheart... that's the sound I was waiting for."
    n "His ball sack seems to collapse inward, recoiling into his body as the shock spreads like lightning up his spine."
    Rachel.c "Consider it a reminder that every pleasure... is born from pain."

    scene r233punch16dontsave19 with dissolve
    play sound "audio/sfx/fall1.ogg"
    Rachel.c "Now get some rest, Sarge."

    scene r233punch16dontsave20 with dissolve
    n "Crouched against the side of the compound, [Zoey.c] stays low, listening intently for any sign of movement from the soldiers nearby."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z383.mp3")
    Zoey.tc "I wonder how [Rachel.short_name] is doing out there..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z384.mp3")
    Zoey.tc "She's been out there a pretty long time."

    scene r233punch16dontsave21 with dissolve
    play sound "audio/sfx/valeria_gasp.ogg"
    n "A sharp whisper of wind snaps [Zoey.c] out of her thoughts."
    n "Before she can react, [Rachel.c] emerges from the darkness, grasping her hand and pulling in close."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z385.mp3")
    Zoey.c "{i}(whispering){/i} Jesus Christ, [Rachel.short_name]! You nearly scared the piss out of me!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z386.mp3")
    Zoey.c "What took you so damn long?"

    scene r233punch16dontsave22 with dissolve
    Rachel.c "Sorry, [Zoey.short_name]. Our friend back there required a bit more... persuasion than I originally planned."
    Rachel.c "You know how men are, always bragging, boasting, puffing up their chests..."
    Rachel.c "But when it counts, they're nothing but noise."

    scene r233punch16dontsave23 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z387.mp3")
    Zoey.c "Really?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z388.mp3")
    Zoey.c "Talk, talk, talk, huh?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z389.mp3")
    Zoey.c "Was that before or after he blew it all over your face?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z390.mp3")
    Zoey.c "Because you've still got a lovely little souvenir right there."

    scene r233punch16dontsave24 with dissolve
    Rachel.c "Huh? Would you look at that..."
    Rachel.c "That filthy old rascal just couldn't get enough of me."
    Rachel.c "He kept cumming and cumming, like his life depended on it."
    Rachel.c "Pretty sure I drained him dry. Didn't have much of a choice; he was starting to catch on."

    scene r233punch16dontsave25 with dissolve
    n "Smirking, [Rachel.c] casually wipes the thick dollop from her lip, holding her slick, glistening finger out toward [Zoey.c]."
    Rachel.c "Care for a taste? He actually wasn't half bad."
    Rachel.c "Just a faint hint of pineapple... surprisingly tasty."

    scene r233punch16dontsave26 with dissolve
    n "Staring at the wad of thick cum resting on her girl's finger, [Zoey.c]'s mind spins, tripping over a dozen urges at once."

    scene r233punch16dontsave27choice with dissolve
    n "Closing her eyes, the last two days ricochet through her head, the insanity of this mission, the thrill of survival, the sex, the fear, the adrenaline."
    n "Sometimes it feels impossibly heavy... suffocating."
    n "Other times, it feels like she can't get enough of it."
    menu:
        "Lick ({color=8006d6}{i}+1 COR{/color}{/i}, {color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Rachel, CharacterType.ZOEY, 1)])
            scene r233punch16dontsave27lick1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z391.mp3")
            Zoey.c "Pineapple, huh?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z392.mp3")
            Zoey.c "Can't just take your word for it, [Rachel.short_name]."

            scene r233punch16dontsave27lick2 with dissolve
            n "Taking hold of [Rachel.c]'s hand, she guides the glistening finger toward her mouth with steady intent."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z393.mp3")
            Zoey.c "Bring it over here."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z394.mp3")
            Zoey.c "I'll decide for myself."

            scene r233punch16dontsave27lick3 with dissolve
            play sound "audio/sfx/hlup19.ogg"
            n "She closes her lips around [Rachel.c]'s finger, tongue sweeping calmly along the surface, collecting every trace without haste or excitement."
            n "Once satisfied, she pulls back and swallows with a quiet, deliberate breath."
            play sound "audio/sfx/gulp.ogg"

            scene r233punch16dontsave27lick4 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z395.mp3")
            Zoey.c "That's it. All gone."
            Rachel.c "So?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z396.mp3")
            Zoey.c "So what?"
            Rachel.c "The taste. Was I right?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z397.mp3")
            Zoey.c "Yeah. Pineapple."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z398.mp3")
            Zoey.c "That's all I'm saying."

            scene r233punch16dontsave27lick5 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            Rachel.c "That's my girl."
            Rachel.c "I always knew you had a taste for getting a little... closer than you pretend."
        "Don't lick ({color=e60712}{i}-1 COR{/i}{/color})":
            $ intro_apply_stats(cor=[(Zoey, -1)])
            scene r233punch16dontsave27nolick1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z399.mp3")
            Zoey.c "[Rachel.short_name], get that nasty shit out of my face."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z400.mp3")
            Zoey.c "Seriously. The hell is wrong with you? I said no."
            
            scene r233punch16dontsave27nolick2 with dissolve
            play sound "audio/sfx/hlup19.ogg"
            Rachel.c "Alright, babe. Chill. No problem."
            Rachel.c "More for me, anyway. You're missing out."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z401.mp3")
            Zoey.c "Yeah... sure. Missing out. Whatever helps you sleep at night."

    scene r233punch16dontsave27bothcontuniue with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z402.mp3")
    Zoey.c "Alright, fun's over. Focus, [Rachel.short_name]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z403.mp3")
    Zoey.c "I heard voices a few minutes ago. Sounded like they were on the other side of this tent."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z404.mp3")
    Zoey.c "If I had to bet, that's where your little treasure is hiding."
    Rachel.c "Then stop teasing me and lead the way, babe. I'm right behind you."
    return

label z04_4:
    play music "audio/music/Demon Sound - Neon Heartbeat - A Song of Harmony (radio edit) v1.ogg" fadein 2.0
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(rom=[(Rachel, CharacterType.ZOEY, -1)])
    scene r233zoeytit1 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z415.mp3")
    Zoey.c "I've got a better idea than rearranging your nose."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z416.mp3")
    Zoey.c "Plus you've beaten enough men today, you need some rest."

    scene r233zoeytit2 with dissolve
    Rachel.c "I don't know, [Zoey.short_name]... I've got a weird feeling about this."

    scene r233zoeytit3 with dissolve
    play sound "audio/sfx/longkiss.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z417.mp3")
    Zoey.c "Then let me fix that."
    n "Without hesitation, [Zoey.c] leans in and kisses [Rachel.c]'s lips-muddy, gritty, and stubbornly soft beneath the layer of dirt."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z418.mp3")
    Zoey.c "Ugh... seriously, stop getting dirt all over your face."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z419.mp3")
    Zoey.c "I swear I can taste the ground at this point."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z420.mp3")
    Zoey.c "Anyway... relax. I've got this under control."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z421.mp3")
    Zoey.c "When I give you the signal, you move."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z422.mp3")
    Zoey.c "Time to see if I can turn one more soldier into a drooling statue."

    scene r233zoeytit4 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z423.mp3")
    Zoey.c "Uh, excuse me?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z424.mp3")
    Zoey.c "Mr. Soldier, sir?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z425.mp3")
    Zoey.c "Hello? Anyone home in there?"

    scene r233zoeytit5 with vpunch
    Soldier3.c "Hey!! Freeze!!"
    Soldier3.c "Not another goddamn step!"
    Soldier3.c "State your business, right now!"

    scene r233zoeytit6 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z426.mp3")
    Zoey.c "What?! Oh-my! I'm so, so sorry!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z427.mp3")
    Zoey.c "My husband and I were out for a drive and..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z428.mp3")
    Zoey.c "Well, let's just say one thing led to another."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z429.mp3")
    Zoey.c "Next thing I know, I'm stumbling around back here."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z430.mp3")
    Zoey.c "Honestly, I'm not even sure where 'here' is."

    scene r233zoeytit7 with dissolve
    Soldier3.c "You've got about one minute to explain yourself, or we're gonna have a serious problem, miss."
    Soldier3.c "You're lucky there isn't a bullet in your skull already."
    Soldier3.c "This area's restricted."
    Soldier3.c "Now talk. Fast."

    scene r233zoeytit8 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z431.mp3")
    Zoey.c "Okay, okay. It's just that it's all a bit embarrassing."
    Soldier3.c "Yeah, yeah, come on. Spit it out."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z432.mp3")
    Zoey.c "So, I was out for a drive with my best friend and my husband..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z433.mp3")
    Zoey.c "And lately she's been... a little too friendly with him."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z434.mp3")
    Zoey.c "Laughing at every joke, touching his arm, whispering things."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z435.mp3")
    Zoey.c "At first I ignored it. Tried to be cool."

    scene r233zoeytit9 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z436.mp3")
    Zoey.c "But tonight? She crossed a line."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z437.mp3")
    Zoey.c "She started complimenting his body, his smell, right in front of me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z438.mp3")
    Zoey.c "And he, he didn't push her away."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z439.mp3")
    Zoey.c "He just sat there smiling like some clueless idiot."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z440.mp3")
    Zoey.c "And the worst part? She kept leaning closer... right in front of me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z441.mp3")
    Zoey.c "Like she wanted me to watch."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z442.mp3")
    Zoey.c "My own best friend."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z443.mp3")
    Zoey.c "And he just let her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z444.mp3")
    Zoey.c "I could feel my blood boiling, like they were laughing behind my back."

    scene r233zoeytit10 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z445.mp3")
    Zoey.c "So I snapped! I told them both to go to hell!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z446.mp3")
    Zoey.c "And I won't be needing this stupid wedding ring anymore!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z447.mp3")
    Zoey.c "Good riddance!"

    scene r233zoeytit11 with dissolve
    Rachel.tc "Hehe, you little vixen."
    Rachel.tc "Never knew you were such a great actress."
    Rachel.tc "I guess that's my cue."

    scene r233zoeytit12 with dissolve
    Zoey.c "{i}(sniff){/i}"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z448.mp3")
    Zoey.c "Looks like it's just me from now on."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z449.mp3")
    Zoey.c "All alone."
    Zoey.c "{i}(sniff){/i}"

    scene r233zoeytit13 with dissolve
    Soldier3.c "Now, now pretty eyes, don't cry."
    Soldier3.c "Let's wipe away those tears."

    scene r233zoeytit14 with dissolve
    Soldier3.c "Pretty lips too."
    Soldier3.c "Don't think about that bastard anymore."
    Soldier3.c "I can take care of you. All your needs."

    scene r233zoeytit15 with dissolve
    play sound "audio/sfx/crackling.ogg"
    n "Seeing her chance, [Rachel.c] starts making her way across the clearing towards the compound."
    n "The cracking of a small branch threatens to give them away."

    scene r233zoeytit16 with hpunch
    n "Hearing the crack and sensing movement from behind, the soldier seemingly loses interest and begins turning around."

    scene r233zoeytit17 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z450.mp3")
    Zoey.tc "Oh No!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z451.mp3")
    Zoey.tc "We're gonna get busted!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z452.mp3")
    Zoey.tc "Think [Zoey.c]! Think!"

    scene r233zoeytit18 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z453.mp3")
    Zoey.c "My ex-husband is already out of my mind."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z454.mp3")
    Zoey.c "I'd rather focus on bigger and better things."

    scene r233zoeytit19 with vpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z455.mp3")
    Zoey.c "Things like these."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z456.mp3")
    Zoey.c "Wouldn't you agree... sir?"

    scene r233zoeytit20 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z457.mp3")
    Zoey.c "What was that you said about taking care of all my needs?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z458.mp3")
    Zoey.c "Just so you know. I have a LOT of needs, and I like to be extremely DEEP and thorough when I take care of them."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z459.mp3")
    Zoey.c "You sure you don't mind helping?"

    scene r233zoeytit21 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z460.mp3")
    Zoey.c "I'm just so thankful that such a big, strong man was here waiting for me."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z461.mp3")
    Zoey.c "What an amazing coincidence!"
    n "Embracing the now extremely horny soldier, [Zoey.c] watches as [Rachel.c] dashes to the shadowed safety of the compound."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z462.mp3")
    Zoey.tc "Now, let's finish this."

    scene r233zoeytit22 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z463.mp3")
    Zoey.c "I've got so many fun ideas for us sir."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z464.mp3")
    Zoey.c "Normally I love being told what to do, but today I'd like to be in control."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z465.mp3")
    Zoey.c "After that, you can do ANYTHING you want, to ANY part of my body."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z466.mp3")
    Zoey.c "I PROMISE."

    scene r233zoeytit23 with dissolve
    play sound "audio/sfx/fall1.ogg"
    n "Slipping her foot behind the soldier's leg, they tumble to the ground."
    n "[Zoey.c] presses her pussy against the soldier's hardening cock. Her hands gently pin his against the ground."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z467.mp3")
    Zoey.c "Is that a good deal sir?"
    
    scene r233zoeytit24 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z468.mp3")
    Zoey.c "No need to answer. Your hard cock is the only answer I need."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z469.mp3")
    Zoey.c "Can you feel how hot my pussy is getting?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z470.mp3")
    Zoey.c "Maybe my husband was right... "

    scene r233zoeytit25 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z471.mp3")
    Zoey.c "... maybe I AM a bit crazy."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z472.mp3")
    Zoey.c "Lucky for you I guess! hehe"

    scene r233zoeytit26 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z473.mp3")
    Zoey.c "We're just gonna put these strong hands right here on my big juicy tits."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z474.mp3")
    Zoey.c "I want you to keep them there too mister."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z475.mp3")
    Zoey.c "You can squeeze them and play with my hard nipples, but do NOT take your hands off."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z476.mp3")
    Zoey.c "Deal?"
    Soldier3.c "Whatever you say girl... deal."

    scene r233zoeytit27 with dissolve
    play sound "audio/sfx/handcuffs2.ogg"
    n "Slipping her hands towards his waistband, [Zoey.c] pulls out a set of handcuffs, seductively biting her lip as she continues."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z477.mp3")
    Zoey.c "Mmm... handcuffs. I absolutely love the mischief you can get up to with a strong pair of these!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z478.mp3")
    Zoey.c "I'll never forget the last time I used cuffs."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z479.mp3")
    Zoey.c "I always get so wet."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z480.mp3")
    Zoey.c "It was just me and a few friends... maybe two women and maybe three men."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z481.mp3")
    Zoey.c "We'd just finished a long, exhausting training session, and... well, let's just say things got very playful."

    scene r233zoeytit28 with dissolve
    play sound "audio/sfx/handcuffs1.ogg"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z482.mp3")
    Zoey.c "Wait. What am I thinking?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z483.mp3")
    Zoey.c "I'm sure you don't want to hear some silly story."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z484.mp3")
    Zoey.c "Maybe I should just show you instead?"

    scene r233zoeytit29choice with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z485.mp3")
    Zoey.tc "Am I really thinking of going through with this?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z486.mp3")
    Zoey.tc "I need to buy [Rachel.c] as much time as possible, but we also need to hurry up and get the fuck out of here."
    menu:
        "Knock Him Out ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Rachel, CharacterType.ZOEY, 1)])
            scene r233zoeytit29nosex1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z487.mp3")
            Zoey.c "Wow... this is such a big gun, sir."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z488.mp3")
            Zoey.c "You must be so strong to be able to carry it around all day long."

            scene r233zoeytit29nosex2 with dissolve
            play sound "audio/sfx/riflecock.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z489.mp3")
            Zoey.c "Tell me"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z490.mp3")
            Zoey.c "is the one in your pants anywhere near as impressive as this one?"

            scene r233zoeytit29nosex3 with vpunch
            play sound "audio/sfx/damage4.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z491.mp3")
            Zoey.c "Shame, really..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z492.mp3")
            Zoey.c "I'm not interested in finding out."
            n "Before he can react, [Zoey.c] snaps forward, driving the butt of the rifle directly into the bridge of his nose with a violent crack."
            n "His eyes roll back as blood sprays, and the soldier collapses like a puppet with its strings cut."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z493.mp3")
            Zoey.c "Yeah. That's what I thought."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z494.mp3")
            Zoey.tc "No time to waste. Need to find [Rachel.short_name]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z495.mp3")
            Zoey.tc "Move."
            scene r233zoeytit29sex43 with dissolve
            play sound "audio/sfx/crackling.ogg"
            n "[Rachel.c] smirks as she hears [Zoey.c]'s attempted silent approach."
            n "Relief washes over her as she knows she is safe."

            scene r233zoeytit29sex44 with dissolve
            Rachel.c "You may want your wedding ring back. I'm sure your husband would wonder where it is."
            Rachel.c "Nice work by the way."
            Rachel.c "Everything cool back there?"

            scene r233zoeytit29sex45 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z584.mp3")
            Zoey.c "Super cool."
            n "[Rachel.c]'s jealousy instantly melts away with [Zoey.c]'s warm kiss on her cheek."
        "Stall for Time ({color=8006d6}{i}+1 COR{/color}{/i}, {color=e60712}{i}-1 [Rachel.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Rachel, CharacterType.ZOEY, -1)])
            $ Zoey.unlock_kink(_("TIT PLAY"), notify=False)
            $ Zoey.unlock_kink(_("FOOTJOB"))
            play music "audio/music/sensual1.ogg" fadein 2.0
            scene r233zoeytit29sex1 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z496.mp3")
            Zoey.tc "I've got no choice."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z497.mp3")
            Zoey.tc "Need to give her more time to get inside."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z498.mp3")
            Zoey.c "You've been such a good little trooper for me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z499.mp3")
            Zoey.c "I guess you deserve to take a look."

            scene r233zoeytit29sex2 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z500.mp3")
            Zoey.c "At these..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z501.mp3")
            Zoey.c "Big..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z502.mp3")
            Zoey.c "Juicy..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z503.mp3")
            Zoey.c "Tits..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z504.mp3")
            Zoey.c "We're going to play a little game, so try to remember what they look like."

            scene r233zoeytit29sex3 with vpunch
            play sound "audio/sfx/damage4.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z506.mp3")
            Zoey.c "It's called 'Guess the Sensation'."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z507.mp3")
            Zoey.c "I'm going to choke you with these boobs. You won't see a damn thing."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z508.mp3")
            Zoey.c "Which means every other sense will go into overdrive. Every touch, every sound, every smell... it'll be all you can think about."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z509.mp3")
            Zoey.c "Trust me, soldier. Your mind is about to be blown."

            scene r233zoeytit29sex4 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z510.mp3")
            Zoey.c "But first, the rules."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z511.mp3")
            Zoey.c "Rule one: You don't move a muscle unless I tell you to."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z512.mp3")
            Zoey.c "Rule two: Your hands stay where they are. This is all about what {i}I{/i} do to {i}you{/i}."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z513.mp3")
            Zoey.c "And rule three, the most important one..."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z514.mp3")
            Zoey.c "No peeking. Not a single glance. You break the rules, the game is over."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z515.mp3")
            Zoey.c "Nod if you understand me. Completely."
            Soldier3.c "Yes... yes ma'am. No peeking."
            Soldier3.c "Understood."

            scene r233zoeytit29sex5 with dissolve
            n "Slowly sliding her body down the soldiers prone body, [Zoey.c] makes sure to try and prolong the sensations he must be feeling."
            n "Resting her hand on his crotch, she begins caressing his hidden package."
            play sound "audio/sfx/unbuttoning.ogg"
            scene r233zoeytit29sex6 with dissolve
            n "Pulling down his pants, his flaccid cock lays limply against his leg."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z516.mp3")
            Zoey.c "Oh no. Our little soldier's not excited to play?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z517.mp3")
            Zoey.c "I thought he liked the look of my big tits?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z518.mp3")
            Zoey.c "You haven't forgotten them already have you?"
            Soldier3.c "No ma'am. Not at all! It's just that... "

            scene r233zoeytit29sex7 with dissolve
            play sound "audio/sfx/blow.ogg" loop
            $ voice("<volume 0.83>audio/voice/v024/zoey/z519.mp3")
            Zoey.c "Shh, shh, shh... you don't need to explain."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z520.mp3")
            Zoey.c "Just focus on the sensations."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z521.mp3")
            Zoey.c "You're really going to enjoy this little trick."
            n "With that [Zoey.c] brings her face closer to his limp member exhaling her warm, humid breath up and down his now rapidly growing erection."

            scene r233zoeytit29sex8 with dissolve
            n "Continuing her tease, she focuses on the underside of his head."
            n "The sensation pumping more and more blood into his now fully erect cock."
            stop sound fadeout 2.0
            scene r233zoeytit29sex9 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z522.mp3")
            Zoey.c "There we go."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z523.mp3")
            Zoey.c "I was beginning to think you didn't like me any more."
            Soldier3.c "Nnnggghhh... you're driving me crazy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z524.mp3")
            Zoey.c "Crazy eh? That's what I like to hear."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z525.mp3")
            Zoey.c "Now, what am I going to do with our little friend here?"

            scene r233zoeytit29sex10 with vpunch
            n "Unable to resist her relentless tease, his cock twitches as he shifts his hips and tries to push his cock closer to [Zoey.c]'s mouth."
            Soldier3.c "Oh my god... please... swallow it for me... "
            Soldier3.c "Even just the tip. Please. I'm going crazy here."

            scene r233zoeytit29sex11 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z526.mp3")
            Zoey.tc "Of course. What is it with every guy?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z527.mp3")
            Zoey.tc "It's always 'Just stick it your mouth'"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z528.mp3")
            Zoey.tc "Not today pal. I'm in no mood to be gagging on some strangers dick."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z529.mp3")
            Zoey.c "Ah, ah, ah. What were the rules?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z530.mp3")
            Zoey.c "No moving remember?"

            scene r233zoeytit29sex12 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z531.mp3")
            Zoey.c "You broke the rules, so now you don't get to feel me slobbering all over your fat cock."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z532.mp3")
            Zoey.c "But don't worry, we can still have fun."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z533.mp3")
            Zoey.c "There's lots of other pleasures I can show you."

            scene r233zoeytit29sex13 with vpunch
            $ voice("<volume 0.83>audio/voice/v024/zoey/z534.mp3")
            Zoey.c "Make sure you get a nice firm grip."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z535.mp3")
            Zoey.c "I'm just going to slide this big dick of yours between these fat tits."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z536.mp3")
            Zoey.c "You still remember what they look like I hope?"
            Soldier3.c "Fuuuck... yeeahhh... "
        
            call zvid07 from _call_zvid07
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r233zoeytit29sex14 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z537.mp3")
            Zoey.c "Good boy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z538.mp3")
            Zoey.c "You keep your hands where they are and let me do all the work."

            scene r233zoeytit29sex15 with dissolve
            n "Gripping the soldier above his handcuffed wrists, [Zoey.c] slides his cock deep within her ample cleavage."
            n "The soldiers arms and hands now an extension of her own."
            
            call zvid08 from _call_zvid08
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r233zoeytit29sex16 with dissolve
            play sound "audio/sfx/insert.ogg"
            n "Squeezing his hands together even tighter, her tits fully envelope his veiny shaft."
            n "Only his head is visible. Everything else lost in the valley of her chest."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z539.mp3")
            Zoey.c "You like these sweaty tits smothering your cock?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z540.mp3")
            Zoey.c "Should I keep going?"

            scene r233zoeytit29sex17 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            Soldier3.c "Fuck yeah! More!"
            n "In his excitement he begins moving his hands on his own, attempting to take control from [Zoey.c]."
            n "Realizing she can't overpower him, she quickly changes tactics, adjusting her position accordingly."
            stop sound fadeout 2.0
            call zvid09 from _call_zvid09
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r233zoeytit29sex18 with dissolve
            n "Sliding between his cuffed embraced, she pushes her tits into his face."
            n "Her shirt sliding off his eyes."
            n "Her tits fully exposed to his widening, hungry stare."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z541.mp3")
            Zoey.tc "I've got to keep control over him. This could get out of hand quickly if not."

            scene r233zoeytit29sex19 with vpunch
            $ voice("<volume 0.83>audio/voice/v024/zoey/z542.mp3")
            Zoey.c "You're being such a bad boy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z543.mp3")
            Zoey.c "I thought you soldiers were good at taking orders?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z544.mp3")
            Zoey.c "First you lost a blowjob. Now you've lost a tit fuck."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z545.mp3")
            Zoey.c "... AND now you're peeking?!?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z546.mp3")
            Zoey.c "What am I going to do with you? So naughty."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z547.mp3")
            Zoey.c "I know. Let's get those eyes covered again."

            scene r233zoeytit29sex20 with dissolve
            play sound "audio/sfx/shoeoff.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z548.mp3")
            Zoey.c "I've got JUST thing for you."

            scene r233zoeytit29sex21 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z549.mp3")
            Zoey.c "I've used every part of my body for sex at some point."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z550.mp3")
            Zoey.c "From the top of my head, to my pretty little toes."

            scene r233zoeytit29sex22 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z551.mp3")
            Zoey.c "This is your last chance."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z552.mp3")
            Zoey.c "Are you going to listen and let me take care of that huge cock?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z553.mp3")
            Zoey.c "It must be aching by now, isn't it?"

            scene r233zoeytit29sex23 with dissolve
            Soldier3.c "Yes! I'm going to... mmpphh"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z554.mp3")
            Zoey.c "Quiet now. A yes is all I need."

            scene r233zoeytit29sex24 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z555.mp3")
            Zoey.c "Keep that mouth quiet and close your eyes."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z556.mp3")
            Zoey.c "Remember now, last chance."

            scene r233zoeytit29sex25 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z557.mp3")
            Zoey.c "Don't disappoint me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z558.mp3")
            Zoey.c "Think of how bad you want that sweet release."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z559.mp3")
            Zoey.c "Be a good boy and let me milk it out of you."

            scene r233zoeytit29sex26 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            n "Wrapping her feet around his shaft she whispers in his ear."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z560.mp3")
            Zoey.c "Can you feel my pretty feet gripping that big cock?"
            call zvid10 from _call_zvid10
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r233zoeytit29sex27 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            $ voice("<volume 0.83>audio/voice/v024/zoey/z561.mp3")
            Zoey.c "You like how soft they feel as I slide them down that thick shaft?"

            scene r233zoeytit29sex28 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z562.mp3")
            Zoey.c "My toes teasing your balls and that huge, beautiful head?"
            call zvid11 from _call_zvid11
            $ config.menu_include_disabled = False
            $ side_choice = False
            
            scene r233zoeytit29sex29 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z563.mp3")
            Zoey.c "Up and down. Up and down."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z564.mp3")
            Zoey.c "Are you going to cum all over them?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z565.mp3")
            Zoey.c "Finally blow that fat load for me?"
            scene r233zoeytit29sex30 with vpunch
            n "Knowing she's running out of time, [Zoey.c] shoves her tits into his face in an effort to push him over the edge."
            stop sound fadeout 2.0
            call zvid12 from _call_zvid12
            $ config.menu_include_disabled = False
            $ side_choice = False
            $ voice("<volume 0.83>audio/voice/v024/zoey/z566.mp3")
            Zoey.c "Mmmmm... you like my big tits in your face?"
            call zvid13 from _call_zvid13
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r233zoeytit29sex31 with hpunch
            play sound "audio/sfx/cum3.ogg"
            n "As if on cue, his balls tighten and the first stream of cum explodes from his cock."
            n "The jet shoots high in the air, finally splashing down on her ankle."

            scene r233zoeytit29sex32 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            $ voice("<volume 0.83>audio/voice/v024/zoey/z567.mp3")
            Zoey.c "Good boy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z568.mp3")
            Zoey.c "Give it to me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z569.mp3")
            Zoey.c "Let it all out."
            stop sound fadeout 2.0
            scene r233zoeytit29sex33 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "Jet after endless jet of hot cum pours out of his engorged cock."
            n "[Zoey.c]'s feet continually stroking."
            n "Her toes grip his head as his orgasm finally begins to subside."

            scene r233zoeytit29sex34 with dissolve
            play sound "audio/sfx/man_moan2.ogg"
            n "Her feet completely covered in his hot jizz, she continues to slowly slide her feet up and down."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z570.mp3")
            Zoey.c "Such a good listener."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z571.mp3")
            Zoey.c "You've made such a mess."

            scene r233zoeytit29sex35 with dissolve
            n "His arms begin to loosen their grip around [Zoey.c]'s back, moving slowly towards her waist."

            scene r233zoeytit29sex36 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z572.mp3")
            Zoey.tc "Oh for fuck sakes. He's looking for more."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z573.mp3")
            Zoey.tc "Not good."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z574.mp3")
            Zoey.c "Just can't get enough, huh?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z575.mp3")
            Zoey.c "Naughty boy."
            Soldier3.c "Zzzzzzz"

            scene r233zoeytit29sex37 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z576.mp3")
            Zoey.c "Huh?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z577.mp3")
            Zoey.c "What the fuck??"

            scene r233zoeytit29sex38 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z578.mp3")
            Zoey.c "He passed out?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z579.mp3")
            Zoey.c "With a fucking smile on his face?"
        
            scene r233zoeytit29sex39 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z580.mp3")
            Zoey.c "You fucking pig."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z581.mp3")
            Zoey.c "You really know how to treat a lady."

            scene r233zoeytit29sex40 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z582.mp3")
            Zoey.c "Now let's make sure you can't get away or alert your friends."

            scene r233zoeytit29sex41 with dissolve
            n "Moving the soldiers limp body further into the tall grass, [Zoey.c] cleans up and heads towards the compound in search of [Rachel.c]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z583.mp3")
            Zoey.tc "Hope she managed to find a way in."

            scene r233zoeytit29sex43 with dissolve
            play sound "audio/sfx/crackling.ogg"
            n "[Rachel.c] smirks as she hears [Zoey.c]'s attempted silent approach."
            n "Relief washes over her as she knows she is safe."

            scene r233zoeytit29sex44 with dissolve
            Rachel.c "You may want your wedding ring back. I'm sure your husband would wonder where it is."
            Rachel.c "Nice work by the way."
            Rachel.c "Everything cool back there?"

            scene r233zoeytit29sex45 with dissolve
            play sound "audio/sfx/kiss1.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z584.mp3")
            Zoey.c "Super cool."
            n "[Rachel.c]'s jealousy melts away instantly with [Zoey.c]'s warm kiss on her cheek."
    return

label z04_5:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(cor=[(Zoey, 1)])
        $ Rachel.unlock_kink(_("THIGHJOB"))
        $ Zoey.unlock_kink(_("THIGHJOB"))
    play music "audio/music/sensual1.ogg" fadein 2.0
    scene r345yes1 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z656.mp3")
    Zoey.c "Oh [Rachel.short_name], I'm so glad it's you."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z657.mp3")
    Zoey.c "I'm so glad you came back."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z658.mp3")
    Zoey.c "As for him? An apology sounds like a good idea, what are you thinking?"
    Rachel.c "Before we start, I've got a little gift for you"
    Rachel.c "Don't worry, it's not mind control. I don't have that kind of power. Just a little something to... heighten your senses a bit."

    scene r345yes2 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "Are you ready?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z659.mp3")
    Zoey.c "Yes"
    n "Cradling her head gently, [Rachel.c] leans in close, her playful smile making [Zoey.c]'s heart race."
    n "A wave of excitement and warmth spreads through [Zoey.c], leaving her breathless."
    Rachel.c "You're going to enjoy this."
    stop sound fadeout 2.0
    scene r345yes3 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    Rachel.c "Now let's get you a bit comfortable,"
    
    scene r345yes4 with dissolve
    play sound "audio/sfx/spell3.ogg"
    play audio "audio/sfx/clothdrop.ogg"
    n "Gently rubbing [Zoey.c]'s tight abdomen, [Rachel.c] can't help but to salivate at [Zoey.c]'s already moist pussy."
    n "Her lace panties already soaked through and clinging to her plump pussy lips."
    stop sound fadeout 2.0
    scene r345yes5 with dissolve
    Rachel.c "Time to wake our friend up and get the apology we deserve."
    Rachel.c "Hold tight, babe... I'll be right back."

    scene r345yes6 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "HEY!"
    Rachel.c "Dipshit!"
    Rachel.c "Open those eyes. We're not finished with you just yet."
    stop sound fadeout 2.0
    scene r345yes7 with dissolve
    Rachel.c "See that over there?"
    Rachel.c "You broke my girlfriend's heart by tying her up and saying all those mean things."
    Rachel.c "I'm sure you'd agree that you owe her an apology."

    scene r345yes8 with dissolve
    n "Feeling a rush of energy, [Zoey.c] can't help but fidget and squirm, overwhelmed by the sensations coursing through her."

    scene r345yes9 with dissolve
    n "The heat, the excitement, all pushing her closer and closer to the edge."

    scene r345yes10 with dissolve
    Baker.c "That little slut?"
    Baker.c "You're goddamn right I want a piece of that. I want ALL of that!"

    scene r345yes11 with dissolve
    Rachel.c "Hey asshole, watch your mouth."
    Rachel.c "Now you're going to be a good soldier, and we'll have some fun."
    Rachel.c "Me and my girlfriend had a rough day and we need to let off some steam."
    Rachel.c "Think you can keep up?"
    Baker.c "Yes, Yes."

    scene r345yes12 with dissolve
    n "[Zoey.c] watches intently as [Rachel.c] lays out the ground rules to [Baker.c]."
    n "Arching her back, her perfect ass slowly sways back and forth as she awaits [Rachel.c]'s next move."

    scene r345yes13 with vpunch
    play sound "audio/sfx/fear.ogg"
    n "Springing to his feet [Baker.c] makes a beeline for [Zoey.c]."
    n "Grabbing her from behind and gripping her throat, he whispers in her ear."
    Baker.c "Now I'm gonna make you pay you little slut."
    Baker.c "I'm going to tear you in half."

    scene r345yes14 with dissolve
    Rachel.c "The FUCK did just say!!"
    Rachel.c "Hands off until I say so."
    Rachel.c "Don't make me say it again. Next time I won't be so pleasant."

    scene r345yes15 with dissolve
    Rachel.c "Look at this dried-up bit of skin."
    Rachel.c "We can't have fun with this limp little thing."
    Rachel.c "Time to make some changes."

    scene r345yes16 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    n "Familiar static fills the air as an overwhelming pressure fills [Baker.c]'s groin."
    n "His cock instantly swelling to massive proportions."
    Rachel.c "There we go! That's more like it!"
    stop sound fadeout 2.0
    scene r345yes18 with dissolve
    Rachel.c "Now, be a gentleman and rub that fat cock over her tight ass."
    Rachel.c "Tell us how good it feels."

    scene r345yes19 with dissolve
    play sound "audio/sfx/SWFSuck76.ogg"
    n "Ignoring the instructions, [Baker.c] slides his cock between [Zoey.c]'s butt cheeks."
    n "His thick black head probing her tight rosebud."

    scene r345yes20 with dissolve
    play sound "audio/sfx/zoey_gasp.ogg" 
    Zoey.c "Ahh!!"

    scene r345yes21 with dissolve
    Rachel.c "[Baker.c!u]!!"
    Rachel.c "NO penetration and that's final."
    Rachel.c "You don't want to listen, then you won't get to play."

    scene r345yes22 with dissolve
    Rachel.c "Now that you've ruined the best part for yourself, we're going to have to change the rules."

    scene r345yes23 with dissolve
    n "Sliding her panties off, [Rachel.c] continues."
    Rachel.c "You're not going to stick that fat cock balls deep any longer unfortunately, but we can't leave here without a bit of fun."

    scene r345yes24 with dissolve
    play sound "audio/sfx/spitting5.ogg"
    Rachel.c "I'm just going to get this little pussy a bit wetter, then you're going to slide that massive black cock back and forth along her fat lips."

    scene r345yes25 with dissolve
    play sound "audio/sfx/insert.ogg"
    Rachel.c "You probably know of it as a thigh job."

    scene r345yes26 with dissolve
    play sound "audio/sfx/suck3.ogg"
    Rachel.c "Think you can manage to not fuck it up this time?"

    scene r345yes27 with dissolve
    play sound "audio/sfx/breath.ogg"
    n "The feeling of being manhandled by [Baker.c] along with [Rachel.c]'s light fingering, lights a fire in [Zoey.c]."
    n "All her senses cry out for that black cock to spread her wide open."

    scene r345yes28 with dissolve
    Rachel.c "For the final touch, let's get this beast ready for action."
    n "Gripping the monster snake with both hands, [Rachel.c] begins stroking his shaft."
    n "Her soaking pussy giving away her arousal."

    scene r345yes29 with dissolve
    play sound "audio/sfx/SWFSuck76.ogg"
    Rachel.c "Just a little spit for lube should do the trick."

    scene r345yes30 with dissolve
    play sound "audio/sfx/chpok6.ogg"
    n "Grabbing her by the front of her head, [Baker.c] pushes his cock deep into her mouth."
    n "[Rachel.c]'s mouth stretches wide in an effort to fit his inhuman girth."

    scene r345yes31 with dissolve
    play sound "audio/sfx/suck1.ogg"
    Baker.c "That's it! Open wide!"
    Baker.c "I know you can take it!"
    Baker.c "Take it all!"

    scene r345yes32 with dissolve
    n "Pulling her head back with every ounce of strength, [Rachel.c] gasps for breath as his saliva soaked cock hangs in front of her eyes."
    Rachel.c "cough! cough!"
    Rachel.c "Such a beast!"
    Rachel.c "It's not for my mouth though... let's put it where it belongs."

    scene r345yes33 with dissolve
    play sound "audio/sfx/squirt.ogg"
    n "Grabbing his shaft [Rachel.c] guides his thick rod between [Zoey.c]'s legs."
    n "His head resting firmly between her lips."
    n "Her juices now freely flowing all over his cock and down her legs."
    call zvid34 from _call_zvid34
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r345yes34 with dissolve
    play sound "audio/sfx/hlup19.ogg"
    Rachel.c "Mmm... looks so good."
    Rachel.c "Nice and slow now."
    Rachel.c "You want to make this last don't you?"
    call zvid35 from _call_zvid35
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r345yes35 with dissolve
    Baker.c "Oh fuck yeah! So fucking good!"
    Rachel.c "{i}(whispering){/i} Enjoy it babe."
    Rachel.c "{i}(whispering){/i} I want you to squirt all over that big dick for me."

    scene r345yes36 with dissolve
    play sound "audio/sfx/fingeringslow.ogg" loop
    n "As if to reinforce her point, [Rachel.c] pushes his cock tighter against [Zoey.c]'s clit."
    n "The increased pressure eliciting deep moans from her trembling lips."
    call zvid14 from _call_zvid14
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r345yes37 with dissolve
    Rachel.c "Just like that. Back and forth."
    Rachel.c "Grind that cock nice and hard along her wet slit."
    Rachel.c "Make her really feel it."

    scene r345yes38 with dissolve
    play sound "audio/sfx/plapslow.ogg" loop
    n "[Baker.c]'s cock slides back and forth like a well oiled piston."
    n "Each stroke providing an even greater sensation than the last."
    n "Her knees getting weak, [Zoey.c] hangs tightly onto [Rachel.c], scared that if she lets go she'll collapse."

    scene r345yes39 with dissolve
    n "Pounding with all his energy, [Baker.c] moans in absolute pleasure."
    n "Squeezing them tighter and tighter with each push."
    n "His desire to sink into [Zoey.c]'s waiting pussy clouding any remaining rational thought in his head."
    stop sound fadeout 2.0
    scene r345yes40 with dissolve
    n "Reaching down he cups both ass cheeks with his large hands."
    Baker.c "That ass feels so good!"
    Baker.c "Give me more!"

    scene r345yes41 with dissolve
    n "Drawing her closer and closer, his cock pokes [Rachel.c]'s denim clad pussy."
    n "The heat from her pussy practically burning his cock."

    scene r345yes42 with dissolve
    n "[Zoey.c] meanwhile hugs [Rachel.c] even harder."
    n "Her pussy leaking like a faucet."
    n "Torn between the undeniable pleasure and the awkwardness of sharing this moment with the man who was her captor just mere minutes ago."
    stop sound fadeout 2.0
    scene r345yes43 with dissolve
    play sound "audio/sfx/clothdrop.ogg"
    n "Hooking his fingers in her waistband, [Baker.c] easily slide her shorts down around her ankles."
    n "Her glistening pussy seemingly ready and willing to accept his shaft."

    scene r345yes44 with dissolve
    play sound "audio/sfx/kiss3.ogg" loop
    n "Leaning over [Zoey.c]'s shoulder [Rachel.c] slides her tongue into his mouth."
    n "Electricity buzzes all around the three willful participants."

    scene r345yes45 with dissolve
    n "[Rachel.c] gives [Baker.c] the same gift she gave [Zoey.c]."
    stop sound fadeout 2.0
    scene r345yes46 with dissolve
    n "As her pussy drips onto his cock head, she pushes him deeper toward her swollen entrance."
    call zvid43 from _call_zvid43
    $ config.menu_include_disabled = False
    $ side_choice = False
    play sound "audio/sfx/insert.ogg"
    scene r345yes47 with dissolve
    n "Spreading her ass cheeks, her pussy opens up like a flower touched by early morning sunshine."
    n "The fat cock between her legs now slowly sliding deep within her."
    call zvid41 from _call_zvid41
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r345yes48 with dissolve
    play sound "audio/sfx/valeria_moaning.ogg"
    Rachel.c "Ahhhhhh.... Ffffffuuck...that's the stuff."
    Rachel.c "Right there."

    scene r345yes49 with dissolve
    play sound "audio/sfx/fingeringslow.ogg" loop
    n "His hands spread her ass cheeks even wider."
    n "His cock now freely sliding in and out of her wet cunt."
    call zvid42 from _call_zvid42
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r345yes50 with dissolve
    Rachel.c "I'm almost there!"
    Rachel.c "Give me that cock!"
    Rachel.c "DEEPER!!"

    scene r345yes51 with dissolve
    play sound "audio/sfx/fingering.ogg" loop
    n "Expending every ounce of energy in his body, [Baker.c] teeters on the brink of exhaustion and insanity."
    call zvid45 from _call_zvid45
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene r345yes52 with dissolve
    n "The overwhelming lust of the moment drives all three of them as the huge meaty rod slides between the two pussies."
    n "Unable to hold on any longer [Rachel.c] begins cumming over his cock, which in turn makes [Zoey.c] cum."
    call zvid44 from _call_zvid44
    $ config.menu_include_disabled = False
    $ side_choice = False
    
    scene r345yes53 with dissolve
    play audio "audio/sfx/woman_moan14.ogg"
    play sound "audio/sfx/squirt1.ogg"
    Rachel.c "Cum in that pussy!!"
    Rachel.c "Fill me up!!"
    n "Instantly [Baker.c] obeys her orders, filling her womb with load after load of thick cum."
    
    scene r345yes54 with dissolve
    play sound "audio/sfx/woman_moan15.ogg"
    n "Holding [Zoey.c] as they both come down from their mutual climax, [Baker.c] continues to ejaculate all over [Zoey.c]'s stomach."

    scene r345yes55 with dissolve
    play sound "audio/sfx/cum3.ogg"
    n "Thick ropes of cum continue to spew from the head of his still erect cock."

    scene r345yes56 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "Now that you have served us well, your apology is accepted. You can go back to sleep, Captain."
    stop sound fadeout 2.0
    scene r345yes57 with dissolve
    play sound "audio/sfx/fall2.ogg"
    n "[Baker.c] instantly falls to the ground and continues his sleep from where he left off."
    scene r345yes58 with dissolve
    n "[Rachel.c] gazes hungrily at the sticky surprise [Baker.c] left on [Zoey.c]'s stunning body,"

    scene r345yes59 with dissolve
    play sound "audio/sfx/lollipop2.ogg" loop
    n "Grabbing her hips [Rachel.c] licks the remaining cum off of [Zoey.c]'s tight stomach."
    n "Savoring each and every drop as if it was the most precious liquid on earth."
    stop sound fadeout 2.0
    scene r345yes60 with dissolve
    n "Standing face to face, no words were needed between the two girls."

    scene r345yes61 with dissolve
    play sound "audio/sfx/spitting5.ogg"
    n "Happily opening her mouth to accept [Rachel.c]'s gift, [Zoey.c] relishes the feeling of the cum sliding past her lips, onto her tongue and down her throat."

    scene r345yes62 with dissolve
    play sound "audio/sfx/longkiss.ogg"
    n "Both now lost in their passionate cum kiss, they continue slurping and licking cum off each other until both had swallowed every ounce."
    stop sound fadeout 2.0
    scene r345yes63 with dissolve
    play sound "audio/sfx/gulp.ogg"
    n "[Zoey.c] gulps down the last traces of semen in her mouth, her emotions a tangled mix of pleasure and uncertainty."

    scene r345yes64 with dissolve
    play sound "audio/sfx/dressup.ogg"
    n "Without saying a word, she quickly gets dressed."

    scene r345yes65 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z660.mp3")
    Zoey.c "Um... [Rachel.c], are you going to turn this off?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z661.mp3")
    Zoey.c "I love this feeling, but I wanna get back to the real world."
    scene r345yes66 with dissolve
    play sound "audio/sfx/spell2.ogg" fadein 2.0
    Rachel.c "Let's see... the turn off button should be somewhere around here. Ah, got it!"
    stop sound fadeout 2.0
    scene r345yes66a with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z662.mp3")
    Zoey.c "You're enjoying this aren't you"

    scene r345yes67 with dissolve
    Rachel.c "Spending quality time with my best friend? Hell fucking yeah."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z663.mp3")
    Zoey.c "Idiot."
    stop music fadeout 2.0
    return

label z04_6:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
    menu:
        "{color=5ED66B}Watch {i}(Lesbian Content / Recommended){/color}{/i}":
            scene r555 with dissolve
            play music "audio/music/Demon Sound - Queen of Night.ogg" fadein 2.0
            Calysta.c "Look at you."
            Calysta.c "After all this time... still the same lost little girl in the night."
            Calysta.c "The child who couldn't save anyone. The sister who passed away."
            Calysta.c "I wondered when you'd find the courage to show up and die."

            scene r556 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            Calysta.c "Pathetic."
            Calysta.c "Playing the hero now. Trying to end what you've always feared."
            Calysta.c "What did you call it? 'Torment'? 'Terror'?"
            Calysta.c "Funny hearing you name it at the end."
            
            scene r557 with dissolve
            Calysta.c "Only now, when it's too late, do you see how foolish you were."
            Calysta.c "While you sobbed and fled, I feasted on what you left behind."
            Calysta.c "You and your new little friend will be my final course."
            Calysta.c "A banquet of regret and fresh flesh."
            n "Held helpless in her grip, [Calysta.c]'s words drip like hot venom."

            scene r558 with dissolve
            Calysta.c "{i}(whispering){/i} I cannot be killed."
            Calysta.c "{i}(whispering){/i} Many have tried. All have failed."
            Calysta.c "{i}(whispering){/i} They all screamed until the end."

            scene r559 with dissolve
            play sound "audio/sfx/kiss3.ogg" loop
            n "Her lips brush the base of [Harmony.c] neck, slow and deliberate."
            Calysta.c "There is no escape my child."
            Calysta.c "For you, the sands of time have run out."
            stop sound fadeout 2.0
            scene r560 with dissolve
            play sound "audio/sfx/drop1.ogg"
            Calysta.c "First you..."
            Calysta.c "...and then that trembling little morsel you dragged into my domain."
            Calysta.c "Because of you, my reign will bloom again."
            Calysta.c "Mmm... you've failed so beautifully."

            scene r561 with dissolve
            play sound "audio/sfx/longkiss.ogg"
            Calysta.c "Do you know how long I've waited?"
            n "Warm breath ghosts along [Harmony.c] skin, making her legs weaken."
            Calysta.c "Centuries... starving for a taste just like this."

            scene r562 with dissolve
            play sound "audio/sfx/fall2.ogg"
            Calysta.c "And now... "
            Calysta.c "I will finally take what is mine."

            scene r563 with dissolve
            Harmony.c "Y-You don't scare me, Demon."
            Harmony.c "Go ahead. Consume me. Corrupt me. Devour my soul."
            Harmony.c "You won't win."
            n "Her voice cracks despite her bravado, breath hitching under [Calysta.c] mouth."

            scene r564 with dissolve
            Calysta.c "Corrupt you?"
            n "She chuckles darkly, fingers trailing down her spine."
            Calysta.c "Sweet thing... why would you call it torture?"
            Calysta.c "When you're already melting for me?"

            scene r565 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            Calysta.c "Oh, you will find this pleasurable."
            n "Her grip tightens, owning [Harmony.c]'s body like it was built for her hands alone."
            Calysta.c "Being touched... properly... after starving for it for so long."
            
            scene r566 with dissolve
            Calysta.c "All that lonely time."
            Calysta.c "Pretending discipline could cage desire."
            Calysta.c "But you ache for release. I can feel it humming under your skin."
            call zvid15 from _call_zvid15
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r567 with dissolve
            play sound "audio/sfx/breath.ogg"
            Calysta.c "The need to be wanted."
            Calysta.c "To be claimed."

            scene r568 with dissolve
            Calysta.c "Don't struggle, little star."
            Calysta.c "Your body is honest, even if your mouth lies."

            scene r569 with dissolve
            play sound "audio/sfx/touch1.ogg"
            Calysta.c "Such tension... such purity."
            Calysta.c "And all it takes is a whisper for you to open to me."
            Calysta.c "Show me how deliciously obedient you truly are."
        
            call zvid16 from _call_zvid16
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r570 with dissolve
            play sound "audio/sfx/insert.ogg"
            Calysta.c "My finger easy sliding into your hot cunt. Your juices coating my knuckles."
            Calysta.c "You're beyond desire now."
            Calysta.c "Give in to it."
            Calysta.c "Release it for me."

            scene r571 with dissolve
            play sound "audio/sfx/fingeringslow.ogg"
            Harmony.c "... ngh... s-stop..."
            Harmony.c "... I won't... I can't..."

            scene r572 with dissolve
            Calysta.c "Oh, but you can. You can have {b}everything{/b}."
            Calysta.c "Every secret wish, every forbidden dream. All you have to do is listen to the voice inside you."
            Calysta.c "The one screaming for release."
            stop sound fadeout 2.0
            scene r573 with dissolve
            Calysta.c "I told you, sweet girl. There is no escape from me, because there is no escape from yourself."
            Calysta.c "Embrace the need, [Harmony.c]. It is the truest part of you."
            Calysta.c "And I will part these soft, glistening lips..."

            scene r574 with dissolve
            play sound "audio/sfx/lollipop2.ogg" loop
            Calysta.c "... and trace the very tip of my tongue against that swollen, throbbing pearl."
            Calysta.c "I'll circle it slowly... then faster... until you're begging."
            Calysta.c "Isn't that what you're craving right now? My mouth on you?"
           
            call zvid17 from _call_zvid17
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r575 with dissolve
            Calysta.c "It's not a craving. It's a *need*."
            Calysta.c "You need to feel me suckle that pretty little clit until you see stars."
            Calysta.c "You need to gush your pleasure all over my tongue, all over my face."
            Calysta.c "Don't you?!?"
            Calysta.c "Answer me, [Harmony.c]! TELL ME YOU DO!!!"
            stop sound fadeout 2.0
            scene r576 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "Her willpower, a fortress built over a lifetime, crumbles to dust under the assault of pure, divine lust."
            n "A strangled gasp tears from her throat as her body betrays her completely."
            n "A powerful, uncontrollable gush of her essence erupts. A liquid testament confirming her surrender."
            Harmony.c "FUUUUUUUCK YEEESSSSSSS!!!!!!"

            scene r577 with dissolve
            play audio "audio/sfx/squirt1.ogg"
            play sound "audio/sfx/woman_moan7a.ogg"
            n "Wave after wave of exquisite agony crashes through her. Her back arches as her muscles clench and release in a frantic rhythm."
            n "Each spasm more intense than the last, wringing out every ounce of pleasure until she was nothing but a quivering, sobbing wreck."
            stop sound fadeout 2.0
            scene r578 with dissolve
            Harmony.c "{i}(panting){/i} more... oh gods, more... please..."
            Harmony.c "{i}(panting){/i} don't stop... please, [Calysta.c]... don't ever stop..."
        "Skip":
            play music "audio/music/Demon Sound - Queen of Night.ogg" fadein 2.0
            ""

    scene r579 with dissolve
    $ Harmony.unlock_kink(_("FINGERING"))
    $ Calysta.unlock_kink(_("DOMINATING"), notify=False)
    Calysta.c "Of course, my precious child."
    Calysta.c "Stop clinging to what was. Accept what you've become."

    scene r580 with dissolve
    play sound "audio/sfx/spell4.ogg"
    Calysta.c "Close your eyes."
    Calysta.c "Surrender what remains. Let me take the weight from you."

    scene r581 with dissolve
    Calysta.c "You fought bravely... but your battle ends here."
    Calysta.c "There will be no more 'again'. There is only now."

    scene r582 with dissolve
    Calysta.c "Your soul finally rests... wrapped in the darkness that cradles us both."

    scene r583 with dissolve
    play sound "audio/sfx/fingersnap.ogg"
    Calysta.c "No more fear. No more anger. No doubt. No suffering."
    Calysta.c "I am your breath... your mother... your everything."

    scene r584 with dissolve
    Calysta.c "Now, my child..."

    scene r585 with dissolve
    play sound "audio/sfx/spell5.ogg"
    Calysta.c "ARISE!!!"
    stop sound fadeout 2.0
    scene r586 with dissolve
    play sound "audio/sfx/knife2.ogg"
    Calysta.c "Let the corruption flood your veins."
    Calysta.c "Do not resist. Become what you were always meant to be."

    scene r587 with dissolve
    play sound "audio/sfx/boots1.ogg"
    Calysta.c "Now go!"
    Calysta.c "Hunt the other one. Bring her to me."
    Calysta.c "With her soul, our ascension begins."
    stop sound channel "background" fadeout 2.0
    scene r588 with dissolve
    play sound "audio/sfx/basement1.ogg" channel "background" loop fadein 2.0
    $ voice("<volume 0.83>audio/voice/v024/zoey/z859.mp3") 
    Zoey.tc "What's keeping her so long?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z860.mp3") 
    Zoey.tc "No movement... no sound..."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z861.mp3")
    Zoey.tc "Feels like I've been waiting for hours."

    scene r589 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z862.mp3")
    Zoey.tc "I hope she's okay."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z863.mp3")
    Zoey.tc "Maybe I should've gone with her."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z864.mp3")
    Zoey.tc "No... what am I thinking?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z865.mp3")
    Zoey.tc "I would've slowed her down, or worse."

    scene r590 with dissolve
    Harmony.c "[Zoey.c]."
    Harmony.c "It's done."

    scene r591 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z866.mp3")
    Zoey.c "[Harmony.c]!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z867.mp3")
    Zoey.c "You're back!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z868.mp3")
    Zoey.c "Did you do it? Is it really over?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z869.mp3")
    Zoey.c "You were gone for so long... I thought something happened."

    scene r592 with dissolve
    Harmony.c "No... not over, [Zoey.c]."
    Harmony.c "For you, it's only just begun."
    Harmony.c "You feel it, don't you? That pull in the air... the silence watching you."

    scene r593 with hpunch
    $ voice("<volume 0.83>audio/voice/v024/zoey/z870.mp3")
    Zoey.c "W-wait... what?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z871.mp3")
    Zoey.c "Why are you talking like that?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z872.mp3")
    Zoey.c "Not another goddamn step!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z873.mp3")
    Zoey.c "What have you done with her!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z874.mp3")
    Zoey.c "Where's [Harmony.c]?!?"

    scene r594 with vpunch
    play sound "audio/sfx/knife2.ogg"
    n "In the blink of an eye, the corrupted husk of [Harmony.c] pins [Zoey.c] to the wall."
    n "Her grip becoming ever tighter as she slowly begins crushing her windpipe."
    Harmony.c "There is no [Harmony.c]. Only darkness."
    Harmony.c "Her body opened the door... and I walked through."
    Harmony.c "And now, little spark..."
    Harmony.c "You will join us."

    scene r595 with dissolve
    Calysta.c "Enough."
    Calysta.c "Release her, my pet."
    Calysta.c "We must savor this... not squander it."

    scene r596 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z875.mp3")
    Zoey.c "[Harmony.c]...?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z876.mp3")
    Zoey.c "What have you done to her?!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z877.mp3")
    Zoey.c "Let her go!!"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z878.mp3")
    Zoey.c "Why are you doing this?!"

    scene r597 with dissolve
    Calysta.c "Done to her? Please. I offered her power. Clarity."
    Calysta.c "She had every chance to refuse. She simply... embraced the truth."
    Calysta.c "Look at her. She's {i}liberated{/i}. Happier than she's ever been."

    scene r598 with dissolve
    Calysta.c "As for why? Do we really have to play this childish game?"
    Calysta.c "Mortals love to ask why, but are never satisfied with the answers."
    Calysta.c "Very well, [Zoey.c]... because I choose to."
    Calysta.c "For centuries I've waited. Shackled. Silenced."
    Calysta.c "Abandoned by those too small-minded to understand."
    Calysta.c "Now their failure reaches its crescendo... and only death shall quiet it."

    scene r599 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z879.mp3")
    Zoey.c "So... revenge."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z880.mp3")
    Zoey.c "All this. For revenge?"

    scene r600 with dissolve
    Calysta.c "So naive. Not just revenge, but rebirth."
    Calysta.c "MY rebirth as the rightful ruler over your pathetic 'mankind'."
    Calysta.c "You should feel honored. YOUR soul will be the final stroke."
    Calysta.c "Our dear [Harmony.c] has done her part, now it's your privilege to do yours."
    Calysta.c "We can't forget about that pest [Rachel.c] either. Although, I don't think we have much to worry about from her any longer."
    Calysta.c "In fact, we may just see her very soon!"

    scene r601 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z881.mp3")
    Zoey.c "What have you done with her?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z882.mp3")
    Zoey.c "Where is she?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z883.mp3")
    Zoey.c "Is she hurt?"

    scene r602 with dissolve
    Calysta.c "Shh. Quiet my dear."
    Calysta.c "No more questions."
    Calysta.c "All will soon be revealed."
    menu:
        "{color=5ED66B}Watch {i}(Lesbian Content / Recommended){/color}{/i}":
            $ Zoey.unlock_kink(_("DOMINATING"))
            scene r603 with dissolve
            Calysta.c "No more pain."
            Calysta.c "You're safe now."

            scene r604 with dissolve
            play sound "audio/sfx/clothslides.ogg"
            Calysta.c "[Harmony.c]."
            Calysta.c "I can already feel her heat."
            Calysta.c "Remove her clothes. She won't be needing them any longer." 

            scene r605 with dissolve
            play sound "audio/sfx/clothdrop.ogg"
            Calysta.c "Such a beautiful body."
            Calysta.c "Come closer. Don't be shy."

            scene r606 with dissolve
            Calysta.c "There's no escaping this [Zoey.c]."
            Calysta.c "Look behind you. Your only savior is now another of my servants."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z884.mp3")
            Zoey.tc "She's right. There's no escape... I've got one shot at this."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z885.mp3")
            Zoey.tc "It's up to me now."

            scene r607 with dissolve
            Calysta.c "She really did try to fight."
            Calysta.c "In the end, she was easily broken."
            Calysta.c "As you will be."
            n "As if triggered by [Calysta.c]'s venomous threat, beautiful memories of her family, her friends... of [Rachel.c] immediately course through her mind."
            n "The future she refuses to give up on, now hangs in the balance. A future she accepts is hers now to protect, or die trying. There's no turning back."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z885a.mp3")
            Zoey.tc "You picked the wrong bitch to fuck with old lady..."

            scene r608 with vpunch
            n "Her jaw hardens as an unseen inferno blazes deep within her soul."
            n "Without hesitation, [Zoey.c] jumps up and wraps her legs tightly around [Calysta.c]'s body."
            Calysta.c "Good girl. I can feel your desire."
            Calysta.c "You already know your rightful place."

            scene r609 with dissolve
            play sound "audio/sfx/longkiss.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z886.mp3")
            Zoey.c "Mmm... shh.  Please, just kiss me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z887.mp3")
            Zoey.c "You're right. I need this."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z888.mp3")
            Zoey.c "Show me the way... Master."

            scene r610 with dissolve
            Calysta.c "You are an exquisite specimen. You've accepted your fate so much easier than this other one did."
            Calysta.c "You deserve a reward my pet."
            Calysta.c "You deserve the sweet release of pure ecstasy."

            scene r611 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z889.mp3")
            Zoey.c "Yes. Please show me"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z890.mp3")
            Zoey.c "Teach me. Take me."

            scene r612 with dissolve
            Calysta.c "On your knees for your master."
            Calysta.c "I see the fire of desire burning in your eyes."
            Calysta.c "A perfect toy. A perfect sex doll."

            scene r613 with dissolve
            Calysta.c "Look closely at this pussy. YOUR pussy."
            Calysta.c "I want your filthy wet tongue all over it."
        
            scene r614 with dissolve
            Calysta.c "You make it so wet."
            Calysta.c "I haven't had my pussy eaten like this in ages."
            Calysta.c "Just like that. Don't stop."

            scene r615 with dissolve
            play sound "audio/sfx/lollipop2.ogg" loop
            Calysta.c "Good. Exactly how I licked our sweet little [Harmony.c]."
            Calysta.c "Stick that tongue in nice and deep."
            Calysta.c "Taste your intoxicating juices."

            scene r616 with dissolve
            Calysta.c "YES! Suck on my pretty clit."

            scene r617 with dissolve
            Calysta.c "Such hunger. Such desire!"
            Calysta.c "Such a good girl."
            call zvid36 from _call_zvid36
            $ config.menu_include_disabled = False
            $ side_choice = False
            stop sound fadeout 2.0
            scene r618 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            Calysta.c "Spread that pussy for me."
            Calysta.c "[Harmony.c] barely held on as I spread hers."
            Calysta.c "Open it up [Zoey.c]. I want you to see how tight and wet I am."
            Calysta.c "How tight and wet YOU are!"
          
            call zvid37 from _call_zvid37
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r619 with dissolve
            play sound "audio/sfx/touch1.ogg"
            Calysta.c "Slide your fingers inside. Nice and slow."
            Calysta.c "Make me feel every inch of you."
            call zvid18 from _call_zvid18
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r620 with dissolve
            play sound "audio/sfx/fingeringslow.ogg" loop
            Calysta.c "YES! Finger fuck that pussy!"
            Calysta.c "FASTER!"

            scene r621 with dissolve
            n "Sliding a second finger into her pussy, [Zoey.c] rapidly thrusts in and out of [Calysta.c]'s now dripping, slick pussy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z891.mp3")
            Zoey.tc "That's right. Almost there you fucking psycho."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z892.mp3")
            Zoey.tc "Just a little bit more."

            scene r622 with dissolve
            Calysta.c "Don't stop! Don't stop! Don't stop!"
            n "The sound of [Zoey.c]'s fingers splashing in and out of her pussy echo throughout the stall."
            n "[Calysta.c]'s moans becoming more and more rapid."
            stop sound fadeout 2.0
            scene r623 with dissolve
            play sound "audio/sfx/locked3.ogg"
            n "Her eyes roll back in her head as she continues to grind on [Zoey.c]'s fingers."
            n "Seeing her opportunity, she closes the stall door and exposes the sigil on the wall."

            scene r624 with hpunch
            $ voice("<volume 0.83>audio/voice/v024/zoey/z893.mp3")
            Zoey.tc "It's now or never..."
            n "Turning to face [Calysta.c] once again, [Zoey.c] clamps her hand over her mouth."
            n "Her surprise quickly melts into amusement as she relishes her new toy's confidence."

            scene r625 with dissolve
            n "Realizing all is lost if [Calysta.c] see the sigil on the wall, [Zoey.c] improvises the only way she can think of."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z894.mp3")
            Zoey.c "Not another sound from you... master."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z895.mp3")
            Zoey.c "I'm going to turn around and you're going to tongue fuck my ass."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z896.mp3")
            Zoey.c "Please give me the pleasure you gave [Harmony.c]."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z897.mp3")
            Zoey.c "Please guide me to the darkness."

            scene r626 with vpunch
            play sound "audio/sfx/touch1.ogg"
            n "Spinning around, [Zoey.c] straddles [Calysta.c] across the toilet, arching her back and pushing her ass into her face."
            n "Her delicious ass cheeks blocking any and all sight lines in the stall."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z898.mp3")
            Zoey.c "PLEASE! YES! Fuck my asshole nice and deep!"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z899.mp3")
            Zoey.c "It's so fucking wet!!"

            scene r627 with dissolve
            n "As waves of pleasure build through her body, [Zoey.c] bears down and pushes all other thoughts from her head."
            n "Knowing that if she comes, she will end up just like [Harmony.c]. A soulless husk."
            n "Her only focus now is the plan."

            scene r628 with dissolve
            play sound "audio/sfx/insert.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z900.mp3")
            Zoey.c "You like me rubbing those plump pussy lips don't you?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z901.mp3")
            Zoey.c "You love the feeling of my fingers sliding up and down each lip."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z902.mp3")
            Zoey.c "Getting wetter and wetter as I tease that delicious cunt."

            scene r629 with dissolve
            play sound "audio/sfx/chpok3.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z903.mp3")
            Zoey.c "My fingers slide in SOOO easily."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z904.mp3")
            Zoey.c "I love opening up that pussy."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z905.mp3")
            Zoey.c "Can you feel my thumbs on your hard clit?"

            scene r630 with dissolve
            play sound "audio/sfx/valeria_moan.ogg"
            n "[Calysta.c] simply groans in pleasure as she pushes her tongue deeper into [Zoey.c]'s loosening asshole."

            scene r631 with dissolve
            play sound "audio/sfx/SWFSlosh11.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z906.mp3")
            Zoey.c "Mmm, so fucking tight."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z907.mp3")
            Zoey.c "Let me fill it some more."

            scene r632 with hpunch
            play sound "audio/sfx/fingering.ogg" loop
            n "Her four fingers now buried to the knuckles in [Calysta.c]'s pussy while her thumbs rapidly massage her clit, [Zoey.c] can feel the imminent eruption."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z908.mp3")
            Zoey.tc "Got you now bitch."

            scene r633 with dissolve
            play sound "audio/sfx/moan_closed_mouth2.ogg"
            n "Arching her back for leverage, [Zoey.c] drives her ass harder into [Calysta.c]'s face."
            n "The combination of the finger fucking, ass eating and the unexpected role reversal finally pushes [Calysta.c] over the edge."
            Calysta.c "FFUUUUCCCCKKKKKK MMMEEEEEEEEE!!!!!!!!"

            scene r635 with dissolve
            play sound "audio/sfx/squirt1.ogg"
            n "Unable to hold on, a massive explosion of cum and fluids blow across the stall and spray the wall, completely covering the sigil."

            scene r636 with dissolve
            play sound "audio/sfx/zoey_gasp.ogg"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z909.mp3")
            Zoey.c "Game over skank. Got ya."
            Calysta.c "What!?"
            Calysta.c "No!!"
            Calysta.c "What have you done???"

            scene r637 with dissolve
            n "Her confusion turning to panic, [Calysta.c] desperately tries to get up from the toilet seat. Her uncontrolable orgasm holding her in place."

            scene r638 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            n "Tapping every last ounce of strength in her body, [Zoey.c] grabs her legs and spreads them wide. Pinning her back down to the seat."
            n "She once again shoves her wet asshole into [Calysta.c]'s face."

            scene r639 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z910.mp3")
            Zoey.c "We're not done yet bitch."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z911.mp3")
            Zoey.c "Time to end this nightmare!!!"

            scene r640 with dissolve
            play sound "audio/sfx/touch1.ogg"
            n "Racked from her first orgasm and unable to immediately fight back, [Calysta.c] continues her sloppy assault on [Zoey.c]'s ass and pussy."

            scene r641 with dissolve
            play sound "audio/sfx/spell6.ogg"
            play audio "audio/sfx/squirt1.ogg"
            n "As the weight of another orgasm rocks her, she once again squirts all over the sigil."
            n "As her juices roll down the wall and onto the floor, the sigil finally bursts to life."
            n "It's familiar blue providing strength in the darkened stall."

            scene r642 with dissolve
            n "Fighting exhaustion, [Zoey.c] battles to remain conscious."
            n "Focusing on the soft blue light on the wall, she feels a warmth begin to flow through her body."
            n "Feelings of peace and tranquility flood her senses as the darkness takes her."
            n "Then... nothing."

        "Skip":
            ""

    return

label z04_7:
    if not _in_replay:
        $ renpy.notify(_("Replay unlocked in gallery"))
        $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Calysta, CharacterType.ZOEY, 1), (Harmony, CharacterType.ZOEY, -1)])
        $ Zoey.unlock_kink(_("FLASHING"))
    play music "audio/music/sensual1.ogg" fadein 2.0
    scene r980yes1 with dissolve
    n "[Zoey.c] bites her lip, realizing she has no leverage other than herself. She softens her voice."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1001.mp3")
    Zoey.c "[Cletus.c], you really wouldn't leave an innocent girl like me out here all alone?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1002.mp3")
    Zoey.c "Would you?"

    scene r980yes2 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1003.mp3")
    Zoey.c "It's getting late and I am scared."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1004.mp3")
    Zoey.c "Anything could happen to me out there."

    scene r980yes3 with dissolve
    n "[Cletus.c] scratches his chin, momentarily lost in thought."
    Cletus.c "Well, I don't want to toss ya out."
    Cletus.c "But gas ain't cheap, and neither is my time. The boss will eat me alive. I need a pretty good reason to drop my work."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1005.mp3")
    Zoey.c "I know. And I don't expect a free ride."
    n "She holds his gaze, implying more than she says."

    scene r980yes5 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1006.mp3")
    Zoey.c "I really need to get home, [Cletus.c]."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1007.mp3")
    Zoey.c "There must be... {i}some{/i} way I can repay you?"

    scene r980yes6 with dissolve
    Cletus.c "Repay me? You mean... like a trade?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1008.mp3")
    Zoey.c "I don't have any cash on me. But... I'm sure we can come to an arrangement."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1009.mp3")
    Zoey.c "If you get me home."

    scene r980yes7 with dissolve
    play sound "audio/sfx/driving2.ogg"
    n "A wide, grin spreads across [Cletus.c]'s face."
    Cletus.c "Well butter my biscuits!"
    Cletus.c "I think I just found some room in the schedule!"
    Cletus.c "Hang on, sugar-cube!"
    stop sound fadeout 2.0

    scene r980yes8 with dissolve
    play sound "audio/sfx/brake.ogg"
    n "Driving a few minutes, the truck veers off down a seldom used side road."
    n "Coming to rest, he turns to her, wiping sweat from his upper lip."
    Cletus.c "Alrighty. We're parked private-like."
    Cletus.c "Now, about that arrangement..."

    scene r980yes9 with dissolve
    n "[Zoey.c] takes a deep breath, steeling herself. She decides to start small."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1010.mp3")
    Zoey.c "Right. Arrangement."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1011.mp3")
    Zoey.c "Don't get greedy. I just need a ride."
    Cletus.c "Greedy? Hell, I'm a simple man."
    Cletus.c "But it sure is hot in here... why don't you let them puppies breathe?"

    scene r980yes10 with dissolve
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1012.mp3")
    Zoey.c "I guess... you want to see them?"
    n "She hesitates, her hands hovering over her shirt."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1013.mp3")
    Zoey.c "Fine. If that's what it takes."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1014.mp3")
    Zoey.c "But look with your eyes, not your hands."

    scene r980yes11 with dissolve
    play sound "audio/sfx/clothslides.ogg"
    n "[Zoey.c] lifts her shirt quickly, exposing her breasts to the stale cabin air."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1015.mp3")
    Zoey.c "There. See?"
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1016.mp3")
    Zoey.c "Take a good look."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1017.mp3")
    Zoey.c "Happy now? Can we drive?"
    call zvid19 from _call_zvid19
    $ config.menu_include_disabled = False
    $ side_choice = False

    scene r980yes12 with dissolve
    Cletus.c "Hot diggity damn!"
    n "[Cletus.c] leans back in shock, accidentally hitting the horn with his elbow. *HONK!*"
    Cletus.c "Sorry! Just... wow."
    Cletus.c "That's making me happier than a racoon in a trash can!"

    scene r980yes13 with dissolve
    Cletus.c "But you know..."
    Cletus.c "Looking is nice and all, but it's like smellin' a steak without eatin' it."
    Cletus.c "I feel like we could negotiate a little more of a... hands-on deal."
    $ voice("<volume 0.83>audio/voice/v024/zoey/z1018.mp3")
    Zoey.c "Hands on? I don't know..."

    scene r980yes14 with dissolve
    play sound "audio/sfx/vjuh2.ogg"
    Cletus.c "Aw, come on. My hands are clean! I wiped 'em on my pants!"
    n "He holds up his thick, calloused fingers."
    Cletus.c "Just a little squeeze? To keep the driver awake and alert? A little gratitude for your friendly driver?"

    scene r980yes15 with dissolve
    Calysta.c "Oh, now we're getting somewhere."
    Calysta.c "Go ahead. Let him do it."
    Calysta.c "Nothing wrong with getting your titties sucked."
    Calysta.c "You'll probably enjoy it."

    scene r980yes16 with dissolve
    Harmony.c "[Zoey.c]!"
    Harmony.c "Don't listen to her."
    Harmony.c "There's definitely something wrong with getting your titties sucked... by a strange, redneck truck driver!"
    Harmony.c "Don't tell me you're thinking of letting him?"
    menu:
        "Accept ({color=8006d6}{i}+1 COR{/color}{/i}, {color=009E39}{i}+$25{/i}{/color}, {color=e809ce}{i}+1 [Calysta.c]{/color}{/i}, {color=e60712}{i}-1 [Harmony.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Calysta, CharacterType.ZOEY, 1), (Harmony, CharacterType.ZOEY, -1)], money=[(Zoey, 25)])
            $ Zoey.unlock_kink(_("TIT SUCKING"))
            scene r980yes17 with dissolve
            play sound "audio/sfx/money1.ogg"
            n "[Zoey.c] sighs, realizing he's not starting the truck until he gets a touch."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1019.mp3")
            Zoey.c "Fine. Just be quick."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1020.mp3")
            Zoey.c "And be gentle."
            scene r980yes18 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1021.mp3")
            Zoey.c "Well? Go ahead."
            call zvid20 from _call_zvid20
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r980yes19 with dissolve
            Cletus.c "Phew!"
            Cletus.c "Bless my pea-pickin' heart!"
            Cletus.c "Just look at these beauties!!"
            Cletus.c "Hot Damn!"

            scene r980yes20 with dissolve
            n "He reaches out, his hands trembling slightly."
            Cletus.c "Hotdamn! They're softer than a fresh baked bread!"
            call zvid21 from _call_zvid21
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r980yes21 with dissolve
            Cletus.c "Good God Almighty!"
            Cletus.c "I was born a lucky man!!"

            scene r980yes22 with dissolve
            play sound "audio/sfx/chmok.ogg"
            n "Taking [Zoey.c]'s erect nipple in his mouth, [Cletus.c] begins aggressively sucking like it's the last tit he'll ever see."
            n "His tongue swirling all around, engorging her nipple even further."
            n "He sucks loudly, making sloppy, wet noises that echo in the small cab."
            call zvid22 from _call_zvid22
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene r980yes23 with dissolve
            play sound "audio/sfx/valeria_orgasm.ogg"
            n "Feeling the heat rise between her legs, [Zoey.c] tries to maintain her composure as [Cletus.c] continues his desperate assault on her breasts."
            stop sound fadeout 2.0
            scene r980yes24 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1022.mp3")
            Zoey.c "Okay! Okay! That's enough!"
            n "She pushes his head away."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1023.mp3")
            Zoey.c "You almost bit it off! We square now?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1024.mp3")
            Zoey.c "Are you ready to hit the road now?"
            scene r980yes25 with dissolve
            play sound "audio/sfx/vjuh2.ogg"
            Cletus.c "We COULD hit the road or... "
            n "[Cletus.c] shifts his hips."
            Cletus.c "The engine needs a minute... and so does my stick."
            Cletus.c "You got me all revved up."
            Cletus.c "What do you say darlin'? Help a working man release the pressure?"
            Cletus.c "Think you can take care of little [Cletus.c] here?"

            scene r980yes26 with dissolve
            Calysta.c "Finally a bit of cock sucking."
            Calysta.c "I was starting to get a little bored with all this vanilla tit play."
            Calysta.c "Choke that fat dick down for him. He was even nice enough to compliment your pretty mouth haha"
            Calysta.c "It's the least you can do."

            scene r980yes27 with dissolve
            Harmony.c "[Zoey.c], think about this now."
            Harmony.c "Are you actually going to put his stinky dick in your mouth?"
            Harmony.c "Just for a drive home?"
            Calysta.c "Shush you... "
            menu:
                "Blowjob(inside) ({color=8006d6}{i}+1 COR{/color}{/i}, {color=009E39}{i}+$150{/i}{/color}, {color=e809ce}{i}+1 [Calysta.c]{/color}{/i}, {color=e60712}{i}-1 [Harmony.c]{/color}{/i})":
                    $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Calysta, CharacterType.ZOEY, 1), (Harmony, CharacterType.ZOEY, -1)], money=[(Zoey, 150)])
                    $ Zoey.unlock_kink(_("BLOWJOB"))
                    scene r980yes28 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    Calysta.c "There's your answer... "
                    Calysta.c "Such a good girl."
                    Calysta.c "I'm so proud of you."
                    scene r980yes28oral1 with dissolve
                    n "[Zoey.c] looks at the steering wheel, defeated."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1025.mp3")
                    Zoey.c "If I do this... you'll drive straight to the city? No stops?"
                    Cletus.c "Express delivery! Cross my heart!"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1026.mp3")
                    Zoey.c "Fine. Unzip it."
                    Cletus.c "Well, I'll be..."
                    Cletus.c "This is gonna be a day to remember."
                    Cletus.c "You just stay right there, darlin'. Let me show you what you're working with."
                    Cletus.c "YEE-HAW!"
                    n "He fumbles with his belt, getting it stuck on his belly for a second before popping it open."
                    scene r980yes28oral2 with dissolve
                    Cletus.c "Slide that gorgeous body over this way."
                    Cletus.c "Get a real good look at what you do to me."
                    scene r980yes28oral3 with dissolve
                    Cletus.c "Mmmph... your hands feel like silk."
                    n "[Zoey.c] wrapped her fingers around his thick shaft, feeling it twitch to life in her palm."
                    n "She hesitantly began to stroke him slowly, her grip firm but gentle, coaxing him to his full, impressive length."

                    scene r980yes28oral4 with dissolve
                    play sound "audio/sfx/chpok3.ogg"
                    n "Leaning in, she felt the warmth radiating from his skin."
                    n "His putrid scent filling her nostrils. It's skunky thickness somehow already leaving a taste in her mouth."
                    n "Her revulsion towards his unwashed member, nearly impossible to hide."

                    scene r980yes28oral5 with dissolve
                    Cletus.c "Oh, you love rattlin' ol' [Cletus.c]'s cage don't ya?"
                    Cletus.c "Just a little closer, princess."
                    Cletus.c "I can feel your breath... it's driving me wild."

                    scene r980yes28oral6 with dissolve
                    play sound "audio/sfx/squirt.ogg"
                    n "She finally parted her soft lips, taking the swollen head of his cock into her warm, wet mouth."
                    n "Tasting the salty sweetness of his precum. Her stomach wretches as his entire length pulses in response." 

                    scene r980yes28oral7 with dissolve
                    Cletus.c "I'll be goddamn jiggered!!"
                    Cletus.c "I see the light! I ain't never known this kind of pleasure existed!"
                    Cletus.c "Take that nice and deep princess."

                    scene r980yes28oral8 with dissolve
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "As her mouth adjusts, her throat slowly begins opening up bit by bit."
                    n "Her focus now squarely on ending her degrading situation as fast as possible."
                    n "His cock slowly slips deeper, eliciting another small gag from [Zoey.c]."

                    call zvid23 from _call_zvid23
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene r980yes28oral9 with dissolve
                    Cletus.c "That's the sound of someone enjoying their meal."
                    n "Grabbing the back of her head, he pushes her face further into his crotch."
                    n "His cock slips down her throat as she gags and drools all over him."
                    Cletus.c "Ahhhhhhh. That throat is so tight!"

                    scene r980yes28oral10 with dissolve
                    play sound "audio/sfx/squirt1.ogg"
                    n "As he holds her head in place, his hips begin rocking back and forth."
                    n "Stroking his cock with her head, he can feel the inevitable flood of cum approaching."
                    Cletus.c "Hold it right there!"
                    n "Unable to escape his grip, [Zoey.c] refrains from fighting back and allows herself to be vigorously face fucked."
                    n "Each deep thrust down her throat bringing him closer and closer until finally... "
                    stop sound fadeout 2.0
                    scene r980yes28oral11 with dissolve
                    play audio "audio/sfx/man_moan2.ogg"
                    play sound "audio/sfx/cum3.ogg"
                    Cletus.c "SHE'S COMING AROUND THE MOUNTAIN!!"
                    scene r980yes28oral12 with dissolve
                    n "The first rope of his thick cum blasts down her throat and into her stomach."
                    n "Not willing to swallow any more of the massive quantity, she lets it dribble down her chin as she pulls his cock from her full mouth."
                    call zvid24 from _call_zvid24
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene r980yes52 with dissolve
                    Cletus.c "Woo-wee! Now THAT was a ride worth rememberin'!"
                    Cletus.c "You got a gift, missy. I ain't felt nothin' like that since the county fair of '09!"
                    Cletus.c "Speakin' of which, my ex-wife, bless her heart, she never could—"
                    scene r980yes53 with vpunch
                    play sound "audio/sfx/damage.ogg"
                    Cletus.c "Hey now! What'd I—"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1027.mp3")
                    Zoey.c "Just take me home. Now."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1028.mp3")
                    Zoey.c "I can still taste it. You're disgusting. And I'm... God, just drive."
                    scene r980yes54 with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1029.mp3")
                    Zoey.c "Get me the hell out of this truck and away from you. Don't you dare say another word."

                "Blowjob(outside the car) ({color=8006d6}{i}+1 COR{/color}{/i}, {color=009E39}{i}+$150{/i}{/color}, {color=e809ce}{i}+1 [Calysta.c]{/color}{/i}, {color=e60712}{i}-1 [Harmony.c]{/color}{/i})":
                    $ intro_apply_stats(cor=[(Zoey, 1)], rom=[(Calysta, CharacterType.ZOEY, 1), (Harmony, CharacterType.ZOEY, -1)], money=[(Zoey, 150)])
                    $ Zoey.unlock_kink(_("BLOWJOB"))
                    scene r980yes28 with dissolve
                    play sound "audio/sfx/money1.ogg"
                    Calysta.c "There's your answer... "
                    Calysta.c "What a little slut!"
                    Calysta.c "I'm so proud!"
                    scene r980yes29 with dissolve
                    n "Having decided there wasn't enough room in the truck, [Cletus.c] directs a still shirtless [Zoey.c] outside."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1030.mp3")
                    Zoey.c "Really?"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1031.mp3")
                    Zoey.c "Not comfortable enough inside?"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1032.mp3")
                    Zoey.c "So? What now?"

                    scene r980yes30 with dissolve
                    Cletus.c "Well princess, the way I see it."
                    Cletus.c "That wad of cash in your pocket is saying it's time you get on your knees."

                    scene r980yes31 with dissolve
                    n "Dropping to her knees, [Zoey.c] sits face to face with his bulge."

                    scene r980yes32 with dissolve
                    play sound "audio/sfx/clothslides.ogg"
                    Cletus.c "That's right. Give little [Cletus.c] a bit of fresh air."

                    scene r980yes33 with dissolve
                    play sound "audio/sfx/clothdrop.ogg"
                    n "Although not a small unit by any means, the flaccid cock in front of her begins to anger [Zoey.c]."

                    scene r980yes34 with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1033.mp3")
                    Zoey.c "What the hell man?"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1034.mp3")
                    Zoey.c "I'm out here topless, down on my knees..."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1035.mp3")
                    Zoey.c "And you can't even get hard?!?"

                    scene r980yes35 with dissolve
                    Cletus.c "Weirdest thing ain't it?"
                    Cletus.c "Guess it's up to you now."
                    Cletus.c "Hope you can do it... your ride home depends on it hehe"

                    scene r980yes36 with dissolve
                    play sound "audio/sfx/chmok.ogg"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1036.mp3")
                    Zoey.tc "For fuck sakes."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1037.mp3")
                    Zoey.tc "This fucking redneck prick."
                    n "Grabbing his limp cock, [Zoey.c] breaks out a technique she had read about a while ago."
                    n "Gently holding his shaft in her palm, she begins to rub his head with the tip of her thumb."

                    scene r980yes37 with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1038.mp3")
                    Zoey.c "There. That wasn't so difficult was it?"
                    call zvid31 from _call_zvid31
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene r980yes38 with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1039.mp3")
                    Zoey.c "Just so you know."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1040.mp3")
                    Zoey.c "I'm not swallowing."

                    scene r980yes39 with dissolve
                    Cletus.c "We'll have to see about that when the time comes princess."
                    Cletus.c "No promises. Unless you have a better place for it?"

                    scene r980yes40 with dissolve
                    Calysta.c "Of course we do... all over this pretty face."
                    Calysta.c "What do you think [Harmony.c]?"
                    Calysta.c "I think it's a great idea."

                    scene r980yes41 with dissolve 
                    Harmony.c "(disgusted) Yeah... great idea."

                    scene r980yes42 with dissolve
                    n "Wasting no more time, [Zoey.c] grabs his cock and begins tonguing the underside of his head."
                    n "The grip on his shaft allowing her to control it like a joystick."
                    call zvid32 from _call_zvid32
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene r980yes43 with dissolve
                    play sound "audio/sfx/touch1.ogg"
                    n "Swallowing half his member, [Zoey.c] closes her mouth around his shaft creating a tight seal."
                    n "Without moving her head, she begins stroking the lower half of his cock into her mouth."
                    n "The sensation beyond anything the lonely trucker had ever experienced."

                    scene r980yes44 with dissolve
                    play sound "audio/sfx/fingeringslow.ogg" loop
                    n "Gripping the base of his cock once again, she presses her face closer and closer to his abdomen."
                    n "Each push driving the now fully erect cock into her waiting throat."
                    n "Hoping to finish him quickly, her tongue rolls around his shaft and head."
                    call zvid25 from _call_zvid25
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene r980yes45 with dissolve
                    n "The serene nature around them the only witness to their debauchery."
                    n "[Zoey.c] on her knees continues to gag and choke all over his cock."
                    n "His build up clearly evident inside her mouth."
                    stop sound fadeout 2.0
                    scene r980yes46 with dissolve
                    play sound "audio/sfx/fingering.ogg" loop
                    n "Sensing his imminent eruption she pulls it out and begins stroking him once more."
                    n "Sticking her tongue out, she looks up at him expectedly."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1041.mp3")
                    Zoey.c "Do it... you know where to shoot it."
                    call zvid26 from _call_zvid26
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    stop sound fadeout 2.0
                    scene r980yes47 with dissolve
                    play sound "audio/sfx/cum3.ogg"
                    n "Catching her by surprise, the first jet of cum explodes from his cock."
                    Cletus.c "AHHHH YEAH!!!"
                    Cletus.c "Stroke it... come on! Stroke it harder!"
                    
                    scene r980yes48 with dissolve
                    play sound "audio/sfx/fingering.ogg" loop
                    n "Pumping his ejaculating cock, [Zoey.c] works to coax his thick cum out as quick as possible."
                    stop sound fadeout 2.0
                    scene r980yes49 with dissolve
                    play audio "audio/sfx/squirt1.ogg"
                    n "Even as the first shot begins rolling down her face, a second, even larger one quickly follows."
                    Cletus.c "Look at me!"
                    Cletus.c "INCOMING!!!"

                    scene r980yes50 with dissolve
                    n "Doing as she's told, [Zoey.c] looks up at him as his cum rolls down her nose into the corner of her eye."

                    scene r980yes51 with dissolve
                    play audio "audio/sfx/man_moan2.ogg"
                    Cletus.c "FUCK!"
                    Cletus.c "You look as pretty as a peach all dolled up in [Cletus.c]'s cum!"
                    Cletus.c "Worth every, single, dollar if you ask me!"
                    scene r980yes52 with dissolve
                    play sound "audio/sfx/door8.ogg"
                    n "Both getting back in the cab of the truck, [Cletus.c] hands [Zoey.c] a box of tissues from under the seat."
                    Cletus.c "Might as well get yourself cleaned up."
                    Cletus.c "No sense letting ol' [Cletus.c]'s cum dry up on your face."
                    Cletus.c "Unless you're into that?"
                    Cletus.c "Or maybe round two?"

                    scene r980yes53 with vpunch
                    play sound "audio/sfx/damage.ogg"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1042.mp3")
                    Zoey.c "The answer is no and no."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1043.mp3")
                    Zoey.c "And here, you can take your cum back."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1044.mp3")
                    Zoey.c "I've had more than enough of it."

                    scene r980yes54 with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1045.mp3")
                    Zoey.c "Time to live up to your end of the deal."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1046.mp3")
                    Zoey.c "Take me home please."

                "Refuse ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Harmony.c]{/color}{/i}, {color=e60712}{i}-1 [Calysta.c]{/color}{/i})":
                    $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Harmony, CharacterType.ZOEY, 1), (Calysta, CharacterType.ZOEY, -1)])
                    scene r980yes27a with dissolve
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1047.mp3")
                    Zoey.c "Are you serious? You think I'm just going to... do that?"
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1048.mp3")
                    Zoey.c "No. Absolutely not."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1049.mp3")
                    Zoey.c "I let you touch my chest. That's payment enough."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1050.mp3")
                    Zoey.c "I'm not putting that thing in my mouth."
                    $ voice("<volume 0.83>audio/voice/v024/zoey/z1051.mp3")
                    Zoey.c "Just drive."

        "Refuse ({color=e60712}{i}-1 COR{/i}{/color}, {color=e809ce}{i}+1 [Harmony.c]{/color}{/i}, {color=e60712}{i}-1 [Calysta.c]{/color}{/i})":
            $ intro_apply_stats(cor=[(Zoey, -1)], rom=[(Harmony, CharacterType.ZOEY, 1), (Calysta, CharacterType.ZOEY, -1)])
            scene r980yes24 with dissolve
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1052.mp3")
            Zoey.c "Whoa, get your hands off me."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1053.mp3")
            Zoey.c "What is wrong with you? You think you can just paw at me like I'm some piece of meat?"
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1054.mp3")
            Zoey.c "I said no. Keep your grubby hands to yourself."
            $ voice("<volume 0.83>audio/voice/v024/zoey/z1054a.mp3")
            Zoey.c "Now just take me home. Please."
