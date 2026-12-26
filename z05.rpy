#Z05 Echoes of a Lover
default z05_sheriff_bluff = False
default take_lead = False
label z05:
    if not isinstance(Charles, NPCCharacter):
        $ Charles = NPCCharacter(CharacterType.CHARLES)

    play music "audio/music/Demon Sound - Neon Heartbeat - A Song of Harmony (dark rage edit).ogg" fadein 2.0
    call screen transition_screen(_("A DREAM. OR SOMEONE ELSE'S MEMORY.")) with dissolve

    scene h1 with dissolve
    play sound "audio/sfx/horror1.ogg" channel "background" loop fadein 2.0
    n "Falling."
    n "No ground. No sky. Just black that keeps opening wider, like the dark itself is hungry for her."
    n "The wind tears the scream straight out of her throat before she can even finish it."
    Harmony.c "AAAAAHHH—!"
    n "Far above, at the mouth of the pit, something howls. It doesn't follow her down. It doesn't need to."

    scene h2 with dissolve
    n "A curved slab of concrete juts from the wall. Her hand finds it more by luck than sight."
    n "Her shoulder screams. Her fingers burn. She hangs by one hand, boots kicking at empty air, the dark below waiting with its mouth open."
    Harmony.c "{i}(gasping){/i} Hold... hold, hold, hold..."
    Harmony.tc "Don't let go. Don't you DARE let go."
    Harmony.tc "'Girl goes splat at the bottom of a sewer' is NOT how this story ends."

    scene h3 with dissolve
    n "Her second hand finds the concrete. Inch by trembling inch, she drags herself up and over the edge."
    Harmony.c "{i}(panting){/i} I'm... I'm alive."
    n "The concrete walls curve away into the darkness."
    Harmony.tc "Okay... okay. Still breathing."

    scene h4 with dissolve
    n "Her legs refuse to hold her, so she crawls."
    n "Cold black water coats the bottom, thick as tar. It swallows her hands to the wrists with every move."
    n "Dirt cakes her face and arms. Her clothes are torn. She keeps crawling anyway."
    Harmony.tc "Don't think about what's in it. Just move. One hand. Then the other."

    scene h5 with dissolve
    n "Finally she sinks against the curved wall and lets her lungs catch up."
    n "Somewhere deeper in the tunnels, water drips. Slow. Patient. Like a clock that forgot what time is for."
    n "She tips her head back and stares into the dark above, as if the sky might be hiding somewhere behind all that concrete."
    Harmony.tc "Quiet. Finally, it's quiet."

    scene h6 with dissolve
    n "But quiet makes room for memories. And they never knock."
    n "Fire on every side. Shadows closing in. Her mother's arms around her, holding on a little too tightly."
    n "One kiss. One hug. One promise. That was all the time they had."
    n "Her face crumples. Tears cut pale lines through the dirt on her cheeks."
    Harmony.tc "{i}(sobbing){/i} Mom..."
    Harmony.tc "You said you'd be right behind me. You PROMISED."
    Harmony.tc "Why did you stay? Why didn't you just run with me?"

    scene h7 with dissolve
    n "She lets herself fall apart. Just for a minute. Then she drags a filthy sleeve across her face and pushes herself up the wall."
    n "Ahead, the tunnel disappears into the dark. Behind her, there's only the drop."
    Harmony.tc "Alright. That's enough. No more falling apart."
    Harmony.tc "You didn't stay behind so I could sit in a sewer feeling sorry for myself."
    Harmony.tc "Up. Out. Move it, [Harmony.c]."
    stop sound channel "background" fadeout 2.0
    scene h8 with dissolve
    play sound "audio/sfx/basement1.ogg" channel "background" loop fadein 2.0
    n "The tunnels twist, split, and twist again. She picks whichever path feels farthest from the fall."
    n "Sounds drift toward her from places she can't see. A wet dragging. A slow clicking, like teeth. Once, very far away, something that might have been laughter, if laughter could be hungry."
    Harmony.tc "It's just the pipes. Pipes make noises."
    Harmony.tc "...Pipes don't laugh. Do they?"

    scene h9 with dissolve
    Harmony.tc "Oh, I hate this. I've been here three seconds, and I already hate this."
    n "The tunnel spits her out into a wide chamber of rusted metal. Black mold crawls over every wall, soaking up the light like a sponge."
    n "And the floor... the floor is covered in eggs."
    n "Dozens of them. Red. Swollen. Glistening. Each one pulsing slowly in the dim light, like a heartbeat with nowhere to be."
    Harmony.tc "What... what are these?"
    Harmony.tc "Whatever you are, please don't wake up."

    scene h10 with dissolve
    n "Every instinct screams at her to keep walking. Curiosity is louder."
    n "Her hand drifts toward the nearest egg. Heat rolls off its surface. Beneath the thin skin, dark veins twitch."
    Harmony.tc "It's warm. Like it's... alive."

    scene h11 with dissolve
    n "Something inside it moves."
    n "A shape shifts beneath the skin and presses outward, right where her fingers almost touched."
    n "[Harmony.c] snatches her hand back and takes three quick steps away."
    Harmony.tc "Nope. Nope. Absolutely not."
    Harmony.tc "Whatever's in there can stay in there. I'm not sticking around for the welcome party."

    scene h12 with dissolve
    n "She carefully makes her way between the eggs, avoiding even the slightest contact. Then, through the red glow, she spots it."
    n "A rusty ladder, bolted to the wall, climbing up into the dark."
    Harmony.tc "A way up. Thank you. Thank you, thank you."
    Harmony.tc "Up is good. Up is far, far away from Egg Town."

    scene h13 with dissolve
    play sound "audio/sfx/ladder.ogg"
    n "She grabs the first rung and looks up. Anything has to be better than this. Maybe even a little sunlight."
    n "Below her, the eggs keep pulsing in the dark, almost as if they're watching her leave."
    Harmony.tc "Please let there be light up there. Real light. The kind that doesn't come from giant creepy eggs."
    stop sound fadeout 2.0
    scene h14 with dissolve
    n "The next level feels different. The air is cooler. Fresher. Like the surface is finally close."
    n "She edges up to the doorway and peeks around the corner. Nothing moves. Nothing makes a sound."
    Harmony.tc "No eggs. No slime. No laughing pipes."
    Harmony.tc "And best of all, I can finally breathe without gagging."
    
    scene h15 with dissolve
    n "Weak ceiling lamps flicker overhead, struggling to pierce the fog crawling along the floor."
    n "Something lies ahead, barely visible through the haze."

    scene h16 with dissolve
    n "Bones. What remains of someone, scattered across the concrete."
    n "Beside them lie a worn leather tube, the kind once used to carry maps or letters... and a gun, still within reach of a hand that will never use it again."
    Harmony.c "{i}(whispering){/i} H-hello...?"
    Harmony.tc "Great. Now I'm talking to bones. Real smooth, [Harmony.c]."
    Harmony.c "...Sorry. I'll be quick. Promise."


    scene h17 with dissolve
    n "She picks up the tube. Something rustles inside."
    play sound "audio/sfx/horror1.ogg"
    n "Somewhere behind her, the fog shifts. A faint, wet sound, like something heavy moving in the dark."
    n "At the far end of the tunnel, two yellow eyes stare at her from behind a rusted metal grate."
    n "They don't blink."

    scene h18 with dissolve
    n "[Harmony.c] twists the cap free, then glances over her shoulder."
    n "Fog. Rust. Shadows. Nothing else."

    scene h19 with dissolve
    Harmony.tc "Alright, let's see what this is about."
    n "{i}\"To whoever finds this. I don't know who you are, or how you got here. But I'm glad someone did. For a while, I was beginning to think I was the last one left.\"{/i}"
    n "{i}\"It started with a falling star. A tiny one. It crashed in the middle of the city, shattered a few windows, and left a small crater in the street. People gathered to take pictures. The city sent a crew to patch it up. A few days later, nobody seemed to remember it.\"{/i}"
    n "{i}\"For two months, everything was normal. Or as normal as things ever get around here.\"{/i}"
    n "{i}\"Then the murders began. Always somewhere near where the star had fallen. People vanished. Others were found dead. The City Watch blamed gangs, then accidents. Nobody had an explanation.\"{/i}"
    n "{i}\"After that, people started acting strangely. At first, it was only a few. Their eyes turned yellow, and they began behaving in ways I can't bring myself to describe. They would gather in the streets, completely oblivious to the people trying to avoid them.\"{/i}"
    n "{i}\"The City Watch tried to intervene. But soon, even their own officers had yellow eyes. People started running whenever they saw one coming. The Defense Corps was sent in next. For a while, we thought they might actually contain it. We were wrong.\"{/i}"
    n "{i}\"And then SHE appeared.\"{/i}"
    n "{i}\"I only saw her once. She walked through the fire like it was rain. People were screaming, running, trampling each other. But wherever she went, they stopped. One by one, they fell to their knees. I don't know what she did. I don't know what she is.\"{/i}"
    n "{i}\"Some called her the Queen of Night. Others simply called her a monster. Whatever she was, nobody dared stand in her way.\"{/i}"
    n "{i}\"I ran. I don't remember how long I ran, or how I found this place. I've been hiding down here ever since. I still have my gun. I thought I'd be safe if I stayed quiet and kept it close.\"{/i}"
    n "{i}\"My food ran out four days ago. The water tastes like rust. I haven't slept properly in... I don't know how long.\"{/i}"
    n "{i}\"At night, I hear things moving inside the walls. Scratching. Chewing. Sometimes, I swear I hear someone whispering my name.\"{/i}"
    n "{i}\"I don't think I'm alone down here anymore.\"{/i}"
    n "{i}\"If you're reading this, don't go up there. And if you see anyone with yellow eyes... stay away. Don't let them get close.\"{/i}"
    Harmony.tc "'One by one, they fell to their knees.'"
    Harmony.tc "The Queen of Night..."
    Harmony.tc "Glowing eyes... Mom..."
    Harmony.tc "God, I hope she's okay."

    scene h20 with dissolve
    n "[Harmony.c] rolls the page up carefully and slides it back into its case."
    n "Then she picks up the gun. The cold metal settles heavily in her palm. She's seen one like it before, held in her mother's hands. The memory makes her grip tighten."
    Harmony.c "{i}(softly){/i} Guess I'll be needing this."
    Harmony.c "Thanks. I'll take good care of it."

    scene h21 with dissolve
    n "She shifts the gun in her hand, wrapping her fingers firmly around the grip."
    n "Ahead, a seam of pale light glows through the fog. She follows it to a narrow stairwell, where an iron hatch waits at the top, its edges outlined in a thin, flickering glow."
    Harmony.tc "Please be a way out. Please, please, PLEASE be a way out."

    scene h22 with dissolve
    play sound "audio/sfx/wind1.ogg" channel "background" loop fadein 2.0
    n "The hatch groans open, spilling cool air across her face."
    n "It's night. The street is empty. No wind. No birds. No footsteps. The silence is so complete that she can hear her own heartbeat pounding in her chest."
    n "And yet, everywhere she looks, the lights are on."

    scene h23 with dissolve
    n "Concrete buildings tower on every side, wrapped in neon signs. Hot pink. Violet. Electric blue. They crawl up the walls like glowing veins, buzzing and flickering, never quite going dark."
    n "Shop doors stand open, but there's nobody behind the counters. A traffic light blinks red over an empty crossing, changing for nobody."
    n "It's as if the whole city fell asleep with the lights on and forgot to wake up."
    Harmony.tc "It's beautiful... in a really unsettling way."

    scene h24 with dissolve
    n "A sound drifts out of a side street. Heavy, ragged breathing. The wet slap of skin. A low, broken moan."
    n "Two figures press against a wall, bare and tangled together, moving as if nothing else in the world exists. Not the empty city. Not the silence. Not her."
    Harmony.tc "Oh! People! Finally!"
    Harmony.tc "..."
    Harmony.tc "Wait... what are they doing?"

    scene h25 with dissolve
    n "Over the man's shoulder, the woman's head turns. Slowly. Lazily. As if she'd known [Harmony.c] was there all along."
    n "Her eyes find [Harmony.c]. They glow a sick, brilliant yellow. Thin dark veins spider out from the corners, crawling down her cheeks like cracks in porcelain."
    n "She smiles. Not surprised. Not embarrassed. Pleased, as if she'd been waiting for someone to notice."

    scene h26 with dissolve
    n "[Harmony.c] should look away. She doesn't. That yellow stare holds her in place like a hand beneath her chin."
    n "Her feet stay planted on the pavement. She can't tear her eyes away. The woman's gaze feels strangely inviting, almost as if it's pulling her closer."
    Harmony.tc "He's... inside her."
    Harmony.tc "And... she's enjoying it."
    Harmony.tc "Those yellow eyes... Is this what the letter meant?"

    scene h27 with dissolve
    n "The man's rhythm grows sharper, more urgent. The sound of skin meeting skin echoes down the empty street. His breath comes in short, desperate grunts. Her nails dig deep into his shoulders with every thrust."
    n "A strange heat crawls up [Harmony.c]'s neck and settles low in her stomach. She doesn't have a word for it yet."
    call zvid53 from _call_zvid53
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h28 with dissolve
    n "With a final, deep thrust, he buries himself to the hilt and goes rigid. A long, broken groan tears out of him as he empties himself inside her, his hips stuttering through the last pulses."
    call zvid54 from _call_zvid54
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h29 with dissolve
    n "The woman clings tightly to him, her eyes squeezed shut and her mouth falling open as a final shudder runs through her body."
    n "It isn't pain. [Harmony.c] can see that much. It's something else entirely, something that looks like a deep, satisfied hunger finally being fed."
    Harmony.tc "Happy ending, I guess?"
    n "A faint blush creeps across [Harmony.c]'s cheeks. She quickly looks away."
    Harmony.tc "I should... probably get moving."
    scene h30 with dissolve
    n "She forces herself to take one step back, then another, until the couple disappears into the neon haze."
    n "The passage stretches ahead, lined with shuttered shops on one side and a bare wall on the other. Flickering neon signs cast uneven colors across the ceiling."
    n "Farther ahead, someone lies on the ground, barely visible beneath the flickering lights."
    Harmony.tc "Everyone here looks awake. But nobody's home."
    scene h31 with dissolve
    n "A naked man lies on the curb, propped up on his elbows. A bulky VR headset swallows his eyes, its visor pulsing with soft, shifting light."
    Harmony.tc "What the hell is this guy doing?"

    scene h32chk1 with dissolve
    n "Curiosity wins again. [Harmony.c] creeps closer and crouches a few feet away. He doesn't notice her. Whatever world lives behind that visor, she isn't in it."
    n "Her eyes drop. His cock is thick, flushed dark, standing rigid against his stomach. Aggressive. The kind that looks like it would stretch anyone open."
    Harmony.tc "Holy... look at the size of that thing."
    scene h32chk2 with dissolve
    Harmony.tc "So that's the thing that went... inside her?"
    n "She leans in, head tilted, studying him the same way she studied the eggs. His breathing quickens. His murmuring turns into whispered pleas."
    Harmony.tc "And then... they just keep going back and forth until...?"
    Harmony.tc "Does everyone in this city have a hobby like this?"
    call zvid55 from _call_zvid55
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h32chk3_ani with dissolve
    n "His whole body tenses. A strangled sound escapes his throat. He begins to twitch. [Harmony.c]'s eyes go wide."
    n "The veins along his cock stand out hard and dark, pulsing under the skin."
    Harmony.tc "Wait. Wait, wait, wait. Something's happening. Something's about to..."
    scene h32chk3 with dissolve
    n "With a shuddering groan, he finishes. A pale arc leaps into the air, catching the pink and blue neon before splattering onto the pavement."
    Harmony.tc "OH MY GOD, WHAT THE HELL IS THAT?!"
    #call zvid56 from _call_zvid56
    #$ config.menu_include_disabled = False
    #$ side_choice = False
    scene h33 with dissolve
    n "Heat rushes to her face. She spins around and stares straight up at the sky like it owes her an explanation."
    n "Something flutters low in her belly. Warm. Strange. Completely uninvited."
    Harmony.tc "Nope. Not thinking about it. Never thinking about it again."
    Harmony.tc "Find somewhere safe. Somewhere with walls. And no naked people."
    scene h34 with dissolve
    n "She makes her way through the deserted streets, keeping her gun close."
    n "Eventually, the city spits her out into a narrow alley. A single red bulb buzzes over a back door. Trash bags slump against the wall. Nothing moves."
    Harmony.tc "A door. Four walls. A corner to hide in."
    Harmony.tc "That's it. That's my whole wish list."
    scene h35 with dissolve
    play sound "audio/sfx/door7.ogg"
    n "The door creaks open. Inside, dust hangs in the air, thick enough to taste."
    n "It's an old diner. The booths and chairs are cracked and torn. A stack of dirty plates still waits on the counter for someone who never came back to wash them."   
    Harmony.tc "No naked people. No creepy yellow eyes."
    Harmony.tc "Now we're talking."

    scene h36 with dissolve
    n "A cold blue glow spills through the front windows, casting long shadows across the abandoned diner."
    n "[Harmony.c] leans against a table by the glass, finally allowing herself a moment to catch her breath."
    n "Then something flickers at the far end of the street."
    n "An orange glow. Growing brighter. Flickering against the empty buildings."
    n "Flames begin to spread across the street."
    Harmony.tc "Right. Because things weren't going badly enough."

    scene h37 with dissolve
    n "Through the roaring flames, a lone figure comes into view, walking straight down the middle of the street."
    n "The flames bend away from her, as if even fire knows better than to touch her."
    n "Buildings burn. Glass shatters. The sky glows orange. She doesn't hurry. To her, the destruction is just scenery."

    scene h38 with dissolve
    n "Her thorned crown rises like a twisted halo above the dark veil that shrouds her face."
    n "Behind her, flames roar through the smoke, casting a flickering orange glow across her tattered, light-brown robes."
    Calysta.c "Mmmm... a fresh soul, so close."

    scene h39 with dissolve
    n "Inside the diner, [Harmony.c] freezes."
    Harmony.tc "Wait a minute..."
    Harmony.tc "That's her. It has to be."
    n "Her grip tightens around the gun."
    Harmony.tc "The Queen of Night, huh..."
    n "She slowly raises the gun, taking aim through the window."
    Harmony.tc "No more."

    scene h40 with dissolve
    n "A floorboard creaks behind her."
    n "Before she can turn, a figure bursts from the shadows, its arms reaching for her as a wet, guttural rattle escapes its throat."

    scene h41 with hpunch
    play sound "audio/sfx/damage5.ogg"
    n "She twists away at the last second, throwing herself across the tabletop. Her boots drive into the creature's chest, holding it back as its weight bears down on her. The gun remains clutched in her hand, its barrel wedged beneath its chin."
    n "Up close, the thing is even worse. A horned mask covers its face, its twisted tips curling outward. Beneath it, decaying flesh hangs loosely from its jaw. A guttural rasp escapes its throat as it struggles against her."
    Harmony.c "No, no, no—!"
    Harmony.c "GET OFF ME!"

    scene h42 with dissolve
    play sound "audio/sfx/gunshot2.ogg"
    n "A scream cuts through the diner's silence, followed by the deafening crack of a gunshot. The sound echoes into the firelit street."
    n "Beyond the flames, the woman slowly turns her veiled face toward the sound. A faint smile curls beneath the dark veil."
    Calysta.c "Oh... a little warrior."
    Calysta.c "How intriguing."
    Calysta.c "Go fetch her for me, handsome. Don't break her."

    scene h43 with dissolve
    n "The creature suddenly goes limp and collapses on top of her. Blood bursts from its ruined face, splattering across her cheeks."
    n "Then the smell hits her. Rotting flesh, stale blood, and something sickly sweet, like fruit left out in the sun for weeks."
    Harmony.c "Ugh! Oh, God... UGH!"
    Harmony.tc "Don't throw up. Don't you dare throw up..."
    Harmony.tc "You've survived an entire sewer. You're not going to lose it over some dead freak."

    scene h44 with dissolve
    n "She shoves the body off and staggers to her feet beside the bar stools. She wipes her face with the back of her wrist, but only smears the blood around."
    n "Through the window, a huge shadow moves across the street. Straight toward the diner."
    Harmony.tc "Well, apparently I was asking for too much."

    scene h45 with dissolve
    n "She doesn't wait to be cornered. She slips out the side door and heads straight for the fire."
    n "Heat slams into her. Neon signs sputter and burst overhead, raining sparks. The whole street looks like the inside of a furnace."
    n "Blood on her face. Gun in her hand. Eyes locked on the woman with the crown."

    scene h46 with dissolve
    Harmony.c "HEY! YOU!"
    Harmony.c "Where is she?! Where's my mom?!"
    Harmony.c "WHAT DID YOU DO TO HER?!"

    scene h47 with dissolve
    n "For a moment, the woman stands perfectly still."
    n "The flames flicker behind her as she lifts the thorned crown from her head and holds it in her hands."
    n "A curious little spark, arguing with the very fire that was about to consume it."

    scene h48 with dissolve
    n "With the crown gone, her face is finally revealed. Her eyes glow an eerie yellow, like two embers burning in the depths of hell."
    n "A slow, almost playful smile spreads across her face as her glowing eyes settle on [Harmony.c]."
    n "She looks her over, taking in every detail, as though sizing up something she has already decided to claim."

    scene h49 with dissolve
    n "Flames roar around her, sealing off every escape. They snap and spit sparks into the air, as if the fire itself were screaming that there was no way out."
    Harmony.c "I asked you a question!"
    n "Her finger tightens around the trigger. Behind her, a shadow shifts briefly in the darkness, almost lost among the dancing flames."

    scene h50 with hpunch
    play sound "audio/sfx/damage5.ogg"
    n "An arm like a steel beam locks around her throat from behind and lifts her clean off her feet."
    Harmony.c "{i}(choking){/i} Gkh—!"

    scene h51 with dissolve
    play sound "audio/sfx/fall2.ogg"
    n "He slams her hard against the pavement, knocking the air from her lungs."
    n "Her gun slips from her hand and slides several feet away."
    n "Her face tightens with fear and desperation."

    scene h52 with dissolve
    n "Gasping, [Harmony.c] drags herself across the asphalt. Every inch hurts. Her fingers stretch... and brush cold metal."
    Harmony.tc "Got it. Got it, got it—"

    scene h53 with dissolve
    n "A heavy boot suddenly stomps down on her hand."
    n "Bones grind against the unforgiving asphalt."
    Harmony.c "AAAGH!"

    scene h54 with dissolve
    n "Beneath his hood, two yellow eyes watch her struggle."
    n "Sparks scatter through the air, briefly illuminating the rubble and flickering neon signs."
    n "One swing, and her final heartbeat would fade beneath the burning sky."

    scene h55 with dissolve
    n "The world falls silent. Tears cut through the blood on her cheeks. No words left, no fight left. Only the end drawing near."
    Harmony.tc "I'm sorry, Mom..."
    Harmony.tc "I tried..."

    scene h56 with dissolve
    Calysta.c "STOP!"
    n "One sharp word. The roaring flames choke into silence, their last crackles dying in the sudden stillness."
    n "The blade halts inches from [Harmony.c]'s head."
    Calysta.c "Did I tell you to kill her?"

    scene h57 with dissolve
    n "[Calysta.c] crouches over [Harmony.c], her burning gaze fixed on the girl beneath her."
    n "The fire in her eyes dances in the tears running down [Harmony.c]'s bloodied face."
    n "[Harmony.c] struggles to hold her gaze. Her lips tremble, her voice barely holding together."
    Harmony.c "Where is she?!"
    Harmony.c "WHERE'S MY MOM, YOU FUCKING MONSTER?!"

    scene h58 with dissolve
    n "[Calysta.c] caresses [Harmony.c]'s cheek, catching a tear as it slips beneath her thumb."
    Calysta.c "Shhh... There's no need to be afraid, my child. I would never hurt you."
    Calysta.c "Your mother is somewhere warm now. Somewhere beyond pain, fear, and loneliness."
    Calysta.c "And one day, you'll see her again. I promise."
    Calysta.c "You only need to stop fighting. Let go of your anger... let go of your pain... and let me in."
    Calysta.c "Then everything will be alright."

    scene h59 with dissolve
    Calysta.c "Mmmm..."
    n "[Calysta.c] slowly brings her thumb to her lips, savoring the tear on her skin."
    Calysta.c "Oh... what a delightful little surprise."
    n "A wave of pleasure courses through her, a faint smile curling across her lips, as though that single taste has awakened a hunger she can barely contain."
    Calysta.c "[Harmony.c], isn't it? Such a lovely name."
    Calysta.c "I think we're going to have a wonderful time together. There's so much I want to show you."
    Harmony.c "{i}(through gritted teeth){/i} ...Go to hell."
    Calysta.c "{i}(laughing softly){/i} Oh, sweetheart. Where do you think you are?"

    scene h60 with dissolve
    n "[Calysta.c] rises to her feet as the flames surge behind her, casting her silhouette against the burning city. She turns toward the hooded figure and approaches."
    Calysta.c "Have you forgotten who you serve?"
    Calysta.c "I told you to bring her... NOT kill her."
    Calysta.c "{i}(whispering){/i} Have you started making decisions of your own?"

    scene h61 with dissolve
    n "She kisses him. Deep. Hungry. Wild. Her nails sink into the back of his neck."
    n "And for one brief moment, something human flickers back to life in his yellow eyes. Something that understands exactly what kind of kiss this is."
    Calysta.c "{i}(whispering){/i} I forgive you, my love."

    scene h62 with dissolve
    n "A faint smile crosses [Calysta.c]'s lips as she turns away from him."
    n "One snap of her fingers. One final, violent goodbye."
    n "The flames he swore to serve now consume him, drowning his screams in their roar."
    stop sound channel "background" fadeout 2.0
    stop music fadeout 2.0
    call screen transition_screen(_("MORNING. [Zoey.c!u]'S BEDROOM.")) with dissolve
    play music "audio/music/regularday1.ogg" fadein 2.0

    scene h63 with dissolve
    n "Morning sunlight pours through the blinds, filling the bedroom with a pale, quiet glow."
    n "[Zoey.c] twists beneath the blanket, soaked in sweat. Even her sleep offers no relief."   
    n "Two weeks of unanswered calls. Two weeks of sleepless nights. And a growing fear that she may never find her."

    scene h64 with hpunch
    Zoey.c "WHAT THE FUCK?!"
    n "She jolts upright, gasping, her heart pounding like it's trying to punch its way out of her chest."
    Zoey.tc "Okay. Okay. Bedroom. MY bedroom. No fire, no falling, no creepy monsters..."

    scene h65 with dissolve
    Harmony.c "Good morning, sunshine!"
    Harmony.c "Everything alright over there?"
    n "[Harmony.c] keeps her head buried in the magazine, eager to learn more about this world."

    scene h66 with dissolve
    Zoey.c "Never been better."
    Zoey.c "And what the hell was all that? Creepy monsters, filthy sewers, eggs, some guy jerking off on the street with... whatever the hell that thing was on his head?"
    Zoey.c "And HER setting the whole damn city on fire?"
    Zoey.c "Are you showing me all this?"

    scene h67 with dissolve
    Harmony.c "I'm not showing you anything, sweet cheeks."
    Harmony.c "Two souls, one brain, remember? We're roommates now. And this apartment has really thin walls."
    Harmony.c "Sometimes my stuff leaks into your dreams. Sometimes your stuff leaks into mine."
    Harmony.c "For the record, your dreams are ninety percent nachos and ten percent punching [Tyler.c]. So honestly? You got the better deal."

    scene h68 with dissolve
    Zoey.c "Ugh... I'm so sick of this."
    Zoey.c "FUCK! I'm late again. I gotta get dressed!"
    Zoey.c "As if I didn't have enough shit to deal with already..."

    scene h69 with dissolve
    n "Still half asleep and drenched in sweat, [Zoey.c] gets up and reaches for her clothes, starting to peel off what she's wearing."
    Zoey.tc "No [Rachel.short_name]. No Mom. And a dead girl living in my head, reading magazines."
    Harmony.c "I can hear you, you know."
    Zoey.c "Yeah, and NO privacy."
    Zoey.tc "Two weeks ago, my biggest problem was [Tyler.c]. Now look at me."

    scene h70 with dissolve
    n "[Zoey.c] slowly works the fishnets up her legs, the black mesh stretching tight over her soft thighs. Thin beads of sweat slide down her inner thighs, disappearing under the netting."
    Zoey.c "Mom said she needed a few days away. She sounded... off. I hope she's okay."

    scene h71 with dissolve
    n "She yanks her skirt into place and zips it up, as if even the stubborn fabric is testing her patience."
    Zoey.c "And Dad's off on another 'business trip to investigate a UFO sighting.'"
    Zoey.c "Sure. Tell the little green guys I said hi. I'll just keep busting my ass here so we can afford to eat."
    Harmony.tc "Your family is delightfully dysfunctional. I love them."

    scene h72 with dissolve
    Harmony.c "How about a little smile and fewer depressing thoughts? It won't kill you, you know."
    Harmony.c "In case you haven't noticed, I don't have a body anymore. Wherever you go, I go. Yep, even the bathroom. Lucky me."
    Harmony.c "Here, take these. You're gonna need them today."

    scene h73 with dissolve
    n "[Zoey.c] snatches the sunglasses and shoves them on. Barely an improvement, but better than nothing."
    Zoey.c "And how exactly am I supposed to smile?"
    Zoey.c "[Rachel.c]'s been gone for two weeks. No leads. No clues. Nothing. I don't even know if she's still alive."
    Zoey.c "And on top of that, Her Majesty keeps popping up out of nowhere and fucking up every minute of my life."
    Zoey.c "I sleep, I get nightmares. I wake up, the nightmare keeps going."
    Zoey.c "Ugh, forget it. I have to go. I'm already late."

    scene h74 with dissolve
    n "[Zoey.c] steps outside and heads down the narrow alley, the morning air doing little to clear her head."
    n "Another day. Another spin of the same broken wheel."
    n "Yet a tiny spark of hope remains. Maybe today will finally be different."

    scene h75 with dissolve
    n "[Zoey.c] stops for a moment, her gaze settling on the familiar figure to her right."
    Zoey.tc "You've got to be kidding me..."
    n "[Calysta.c], in all her twisted glory. Another little performance. Another attempt to crawl under her skin."

    scene h76 with dissolve
    Zoey.tc "It's not real. None of it is real."
    Zoey.tc "Just keep walking, [Zoey.c]. Don't look back."

    scene h77 with dissolve
    Calysta.c "You're just going to walk past without saying hello? Such poor manners."
    Calysta.c "Why don't you join us? Or at least stay and watch this handsome man fuck me."
    Zoey.c "HANDSOME? Are you f-...?"
    Zoey.tc "Calm down, [Zoey.c]. Not worth it. Just keep walking."
    Zoey.c "Don't you have better things to do? Like pretending to be dead?"
    Calysta.c "Watch my little show, and I'll be quiet as a mouse."
    Zoey.c "Wait... you're telling me if I sit here and watch this little freak show, you'll leave me alone for the rest of the day?"
    Calysta.c "Have I ever lied to you?"
    Zoey.c "Uhhh... yes?"

    scene h78 with dissolve
    n "[Zoey.c] rubs her temples, trying to fight off the headache creeping in. As if her morning wasn't already miserable enough."
    Zoey.tc "I can't believe I'm actually considering this."
    Zoey.tc "Seriously, can't I get ONE fucking morning without this shit?"
    Zoey.tc "Do I really have to sit through this freak show just to get her off my back?"
    Harmony.c "I'd run. Fast. Very fast."

    play music "audio/music/Demon Sound - Side B.ogg" fadein 2.0
    menu:
        "Watch. Buy yourself a quiet day.":
            scene h79yes1 with dissolve
            Zoey.c "FINE! Just get it over with. I don't have time for this shit."
            Calysta.c "Get it over with? Oh, darling. Where's the fun in that?"
            Zoey.c "And you're still going to keep your promise, right?"
            Calysta.c "Uh-huh. Of course, darling."
            Zoey.tc "I'm already regretting this."
            scene h79yes2 with dissolve
            n "[Calysta.c] sinks onto her hands and knees right there on the dirty pavement, arching her back like a cat in a sunbeam. The man buries his face behind her with the enthusiasm of someone who hasn't eaten in a week."
            n "Her glowing yellow eyes never leave [Zoey.c]. The man is just the stage. [Zoey.c] is the audience she came for."
            Calysta.c "Mmm... don't be shy, handsome. Dig in."
            Zoey.tc "I'm gonna need a very long shower after this. And I wasn't even involved."
            call zvid57 from _call_zvid57
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes3 with dissolve
            n "Kneeling close behind [Calysta.c], he pulls his cock free and runs his hand along its length in several slow, heavy strokes. Her ass is spread for him, pussy lips parted and shiny with arousal."
            Calysta.c "Look how eager he is, darling. So desperate to please."
            Calysta.c "He reminds me of someone. I just can't think who."
            Zoey.c "Don't you fucking dare."
            scene h79yes4 with dissolve
            n "He settles the hard length of his cock between her cheeks, trapping himself in the soft heat of her ass. His hands slide over her hips and begin to stroke her ass as he gets ready."
            Calysta.c "Slowly, handsome. Slowly. We have company."
            Calysta.c "Is it working, my dear? Is your pulse picking up?"
            Zoey.c "My pulse is trying to get the hell out of here."
            Calysta.c "Oh, darling. Don't pretend you're not curious."
            call zvid58 from _call_zvid58
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes5 with dissolve
            Calysta.c "Enough teasing, handsome. Give it to me. Let's give our guest something to remember."
            Hobo.c "Yes, my queen... Heh."
            Zoey.c "I really need to find a way to get her out of my body."
            Harmony.c "Careful what you wish for."
            scene h79yes6 with dissolve 
            n "He guides the thick head of his cock to her entrance and presses forward. The tip sinks in slowly, stretching her open one careful inch at a time. She adjusts her hips to meet him, taking just the crown before he pauses, letting her feel every ridge."
            n "She doesn't look back. Her glowing yellow eyes remain locked on [Zoey.c], a faint, knowing smile playing across her lips. She isn't in a hurry. She wants [Zoey.c] to watch."
            Calysta.c "Mmm... just like that. Don't stop."
            Calysta.c "Pay attention, darling. You might want to take a few notes."
            Zoey.c "And here I thought my education couldn't get any worse."
            call zvid59 from _call_zvid59
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes7 with dissolve
            n "[Calysta.c] keeps her eyes locked on [Zoey.c], a wicked smile curling across her lips."
            Calysta.c "What's wrong, darling? Getting a little jealous?"
            Zoey.c "Yep. This is just what I needed to see today."
            Zoey.c "A homeless man fucking the devil herself."
            Zoey.c "I honestly can't decide what's worse: being stuck in a dead city or having the devil as a roommate in my own head. Lucky me. I get both."

            call zvid60 from _call_zvid60
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes8 with dissolve
            n "Something in the man snaps loose. He digs his fingers into her hips and starts railing her without mercy, slamming his thick cock between her lips with brutal, hungry thrusts."
            Calysta.c "Yes... that's better. Don't disappoint your queen."
            Calysta.c "Now, show her what it means to please royalty."
            Zoey.c "Jesus... Does your ego really need an audience for everything?"
            call zvid61 from _call_zvid61
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes9 with dissolve
            n "He drives deep and stays there for a second. The fat veins on his cock press hard against her slick inner walls."
            n "[Calysta.c] gasps, fingers curling against the ground. Her pussy clenches around him like it’s trying to keep him buried."
            scene h79yes10 with dissolve
            n "The man’s face is pure, stupid joy. Whatever miserable life he had this morning, he’s decided it was all worth it now."
            n "His hips twitch on their own. Balls drawing up. He looks like a man who just found a winning lottery ticket in a trash can."
            scene h79yes11 with dissolve
            n "[Calysta.c] throws her head back, moaning harder with every stroke. Her pussy clenches and leaks around him, one orgasm bleeding straight into the next."
            n "Every wet sound, every broken moan, is aimed right at [Zoey.c]."
            scene h79yes12 with dissolve
            n "[Harmony.c] covers her eyes. Some things are better left unseen, even in death."
            n "For once, [Zoey.c] is grateful she's wearing sunglasses. A little less visual information is exactly what she needs."

            scene h79yes13 with dissolve
            n "[Calysta.c] stretches out flat on the pavement. The man drops down with her, still buried deep."
            n "He starts fucking her in short, wild thrusts. Hips slapping hard. The head of his cock grinding against the deepest spot inside her with every stroke."
            Calysta.c "Don't you dare stop..."
            n "Their movements turn primal, almost feral. Every thrust, every gasp, is raw and unrestrained, like two wild animals caught in the heat of the moment."
            call zvid62 from _call_zvid62
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes14 with dissolve
            n "An arm locks around her throat. He leans everything he has into her, breath coming in sharp, broken gasps."
            n "He buries himself to the root and stays there, moaning low and filthy as his cock twitches inside her."
            Calysta.c "{i}(breathless){/i} That's it, handsome... give me everything..."
            call zvid63 from _call_zvid63
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h79yes15 with dissolve
            n "With a long, shuddering groan, he cums inside her. His cock pulses hard, pumping thick ropes deep into her pussy."
            n "He stays buried, twitching through it. Excess spills out around the base and drips down her thighs."

            scene h79yes16 with dissolve
            n "[Calysta.c] rises to her feet, unhurried, smoothing her hair like she just stepped out of a spa."
            n "Thick cum drips from her pussy and hangs between her thighs."
            scene h79yes17 with dissolve
            n "She reaches into the space between her thighs and scoops up what’s dripping from her pussy."
            Calysta.c "Ahh. Now that's what I call breakfast."
            scene h79yes18 with dissolve
            n "[Calysta.c] turns toward [Zoey.c], holding out her finger like she's offering her a bite of something delicious."
            Calysta.c "Care for a taste, darling?"
            Calysta.c "Just the tip of your tongue. That’s it."
            Calysta.c "It's all in your head, after all."
            Zoey.c "You're kidding, right?"
            Calysta.c "One lick... and you get a whole week without me in your head."
            Calysta.c "No whispers. No dreams. No sudden appearances. Complete silence."
            Calysta.c "You won’t even dream about me."
            Zoey.tc "A whole week of peace and quiet. God, that actually sounds amazing."
            Zoey.tc "But making a deal with the devil... Yeah, I'm not so sure about that."
            menu:
                "Taste it. It's not real... right?":
                    scene h79yes19choice with dissolve
                    Zoey.c "Am I really going to do this? I know it's all happening in my head, but this looks way too real."
                    scene h79yes19yes1 with dissolve
                    Zoey.c "If I do this, you leave me alone. All week. I don't want to see your face. I don't want to hear your voice. No royal crap. Nothing."
                    Calysta.c "Cross my heart. Not a peep."
                    Zoey.tc "Ugh... I fucking hate this woman."
                    Zoey.c "FINE! Whatever. It's not real anyway."
                    scene h79yes19yes2 with dissolve
                    Calysta.c "There's my good girl. I knew you couldn't resist me forever."
                    Zoey.c "Yeah, yeah. Whatever. Shut up."
                    scene h79yes19yes3 with dissolve
                    Zoey.c "Oh, just give me that."
                    n "[Zoey.c] snatches [Calysta.c]'s wrist, squeezes her eyes shut, and drags the finger to her mouth like she's trying to get it over with as fast as possible."
                    scene h79yes19yes4 with dissolve
                    n "The second it hits her tongue, she freezes."
                    n "Warm. Salty. Thick. And very, VERY real."
                    Zoey.c "{i}(muffled){/i} Oh my God... I'm gonna throw up."
                    scene h79yes19yes5 with dissolve
                    n "[Zoey.c] gags hard. She covers her mouth and swallows it down with pure disgust written all over her face."
                    Zoey.c "{i}(coughing){/i} Are you fucking kidding me?!"
                    Zoey.c "That's real! You said this was in my head!"
                    Zoey.c "You said— ugh! Just disappear already!"
                    Calysta.c "Mmm. Brave girl."
                    Calysta.c "I really thought you'd chicken out."
                    Calysta.c "So... how does it taste?"
                    Zoey.c "It tastes like I'm not going to see you for another week."
                "Not in a million years.":
                    scene h79yes19no1 with dissolve
                    Zoey.c "Yeah, no. Not today, Satan."
                    Zoey.c "Appreciate the offer, Your Majesty, but I’m good."
                    Zoey.c "I’ve got places to be. Preferably places without you in them."
                    Calysta.c "Fine. Your loss. More for me, then."
        "Walk away. You're already late.":
            scene h79no1 with dissolve
            Zoey.c "Nope. Not today, Satan."
            Zoey.c "I'm already late. The last thing I need is more of your bullshit."
            Harmony.c "{i}(grinning){/i} Ooooh. Burn."
            scene h79no2 with dissolve
            n "One hand waves goodbye. The other hand is already flipping her off, middle finger held high and steady."
            Harmony.c "Bye-bye, Dumpster Queen!"
            scene h79no3 with dissolve
            n "[Calysta.c] watches them go. Her smile melts away like wax, and her eyes burn with a cold, ancient fury."
            Calysta.c "{i}(hissing){/i} Laugh while you can, little girls."

    scene h80 with dissolve
    n "[Zoey.c] makes her way out of the alley. Her head is already pounding, and the day hasn't even started."
    Zoey.tc "I know what to do when life gives you lemons, but what the hell am I supposed to do when life gives you a horny queen living rent-free in your head?"

    scene h81 with dissolve
    n "As the clouds begin to part, warm sunlight washes over [Zoey.c]'s face. For a brief moment, she lets herself smile."
    Zoey.tc "Okay. Fresh start."
    Zoey.tc "No more sad face. No more supernatural crap. I just want one normal day. Just one."

    scene h83 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "The bell over the door jingles, and the smell hits her all at once: fresh coffee, warm bread, and something buttery sizzling on the griddle."
    n "[Zoey.c] pulls off her sunglasses and breathes it all in. For one perfect moment, it's like nothing bad ever happened."
    Zoey.tc "Thank God [Mariana.c]'s here. I'd be completely lost trying to run this place by myself."
    Zoey.tc "And she can actually cook. We're lucky she hasn't run off yet."

    scene h84 with dissolve
    Zoey.c "[Mariana.c], I'm REALLY sorry. My alarm didn't go off, and I slept right through it."
    Mariana.c "Ay, don't worry, mija! Everything's taken care of."
    Mariana.c "Your mamá called this morning. She wanted to know how things were going, if you were doing okay."
    Mariana.c "I told her everything was fine. I said you were busy helping customers."
    Mariana.c "I hope that was okay."
    n "[Mariana.c] carries a tray with three glasses of milk. Two are already empty, despite the morning barely getting started. Ever since she took over the kitchen, milk has become an unexpected bestseller. Nobody seems to know why."
    Zoey.c "Perfect. The last thing we need is Mom worrying. Thank you, [Mariana.c]. You're a lifesaver."

    scene h85 with dissolve
    Zoey.c "It's just been a couple of really shitty weeks. You know how school is."
    Mariana.c "Ay, school! I know exactly how school is."
    Mariana.c "In my village we had one teacher, one room, and a goat that kept eating our homework. I’m not even joking."
    Mariana.c "I still have nightmares about that goat."
    Mariana.c "You look so tired, mija. Want some milk? It's fresh. Very, very fresh."
    scene h86choice with dissolve
    Zoey.tc "Ugh... I really hate milk, but I don't want to be rude."
    Zoey.tc "And after showing up this late, turning down her offer probably wouldn't look too good."
    menu:
        "Drink it. Don't break her heart.":
            scene h86yes1 with dissolve
            Zoey.c "Sure. Why not? Thanks, [Mariana.c]."
            n "[Mariana.c] hands her the glass with a warm, cheerful smile."
            Zoey.tc "Okay... Here goes nothing."
            Zoey.tc "Just drink, don't think about it."
            scene h86yes2 with dissolve
            n "[Zoey.c] takes a cautious sip. Then another. Then a much bigger one."
            n "It's rich. Creamy. Faintly sweet, and warm in a way that milk from a carton never is."
            scene h86yes3 with dissolve
            Zoey.c "Oh my God. [Mariana.c], what IS this?"
            Zoey.c "This is amazing! Is it a new brand? Where did you even get it?"
            scene h86yes4 with dissolve
            Mariana.c "Ah... sí. It's a... new brand. Very local."
            Mariana.c "Very, very local. I'm so happy you like it, mija."
            Mariana.tc "Dios mío. Please never ask to see the label."
        "Politely pass.":
            scene h86no1 with dissolve
            Zoey.c "Looks delicious, but I have to pass."
            Zoey.c "Milk and I don't really get along."
            Mariana.c "Ay, cariño... what happened between you and milk?"
            Zoey.c "Nothing. We just don't get along."

    scene h87 with dissolve
    n "[Zoey.c] heads for the storage room. From his usual booth, [Raymond.c] tracks her the entire way, eyes fixed on the sway of her skirt."

    scene h88 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    n "[Zoey.c] slips inside the storage room and shuts the door. For a moment, she just stands there, letting the quiet settle around her."
    Zoey.tc "Okay. Routine. Just stick to the routine."
    Zoey.tc "Change clothes. Smile at customers. Pour coffee. Everything's fine. Everything is totally fine."
    Zoey.tc "You can fall apart later. Not right now."

    scene h89 with dissolve
    n "She kicks off her boots and drops her skirt. Some reminders are impossible to take off."
    Zoey.tc "Halfway there. See? Totally fine."

    scene h90 with dissolve
    n "Then she looks up, and the routine stops. Just like that, the fragile little world she's been holding together comes crashing down."
    n "There it is, staring back at her. The Polaroid of her and [Rachel.c], cheek to cheek, grinning like a couple of idiots."
    n "She's spent two weeks trying not to look at it. Two weeks pretending that smile belongs to a different life. One where [Rachel.c] was still here."

    scene h91 with dissolve
    n "She peels it off the metal with trembling fingers."
    Zoey.tc "There you are again."
    Zoey.tc "Smiling. Like nothing happened."
    Zoey.tc "Like you didn't just... disappear on me."

    scene h92 with dissolve
    n "Her knees give way. She sinks to the cold concrete, curling in on herself as she stares at the photo. Everything she's been holding back finally breaks loose."

    scene h93 with dissolve
    Zoey.c "{i}(whispering){/i} You idiot."
    Zoey.tc "You stupid, reckless idiot."
    Zoey.tc "I died because of you. You know that, right?"
    Zoey.tc "And I’d still do it again if it meant you were safe."
    Zoey.tc "Just one sign. That’s it. Anything that means you’re still alive."
    Zoey.tc "Then I’ll hate you every single day. Just give me that."
    scene h94 with dissolve
    n "Eventually, the tears give way to silence. [Zoey.c] wipes her cheeks and lowers her eyes to the photo."
    n "She tucks it into the front of her panties, right behind the heart-shaped cutout. [Rachel.c]'s smile peeks through the opening."
    Zoey.c "There. Now you can't run off on me again."

    scene h95 with dissolve
    n "She finishes dressing and just stands there for a second, staring up at the buzzing light."
    Zoey.c "I'm going to find you, [Rachel.short_name]. I swear to God."
    Zoey.c "And then I'm going to kill you myself."
    Zoey.tc "...Shit. The breakfast rush."

    scene h96 with dissolve
    n "Back in the dining room, [Zoey.c] gives [Mariana.c] a cheerful little wave through the kitchen window. The smile she puts on is thin, the kind she wears when she’s trying not to fall apart in public."
    Zoey.tc "Smile, [Zoey.c]. Customers can smell fear."

    scene h97 with dissolve
    n "Of course her first customer is [Raymond.c]. Her landlord. The last person she wants to deal with this morning."
    Zoey.c "Morning, Mr. [Raymond.last_name]. What can I get you?"
    Raymond.c "Well now..."
    Raymond.c "I think I’ll have something warm and round. Fresh out of the oven. Heh heh."
    n "No hurry, no shame. His eyes stay on her ass the entire time, tracing every line like he’s saving it for later."

    scene h98 with dissolve
    Zoey.c "So... you want pizza?"
    Raymond.c "Yes. Yes. I want the usual."
    Zoey.c "Right... And what exactly is the usual?"
    Raymond.c "Something big. Something that fills the whole plate. Heh heh."
    n "[Raymond.c] hasn't heard a word. He's far more interested in a different kind of pie, and it's not on the menu."

    scene h99 with dissolve
    Zoey.c "Hey. HEY. My eyes are up here, Mr. [Raymond.last_name]."
    Zoey.c "I’ve got other customers. You ordering or not?"

    scene h100 with dissolve
    Raymond.c "I want the usual."
    Zoey.c "Does the usual have a name, or am I supposed to read your mind?"
    Raymond.c "Of course, of course. It’s minestrone. Carrots, zucchini, the usual stuff… and a little bit of heat. Heh. Your mom knows how I like it."
    Zoey.c "So my mom just… makes you minestrone every day?"
    Raymond.c "Of course! I’m her favorite customer. Heh heh."
    Zoey.c "{i}(under her breath){/i} That explains the constant headache."
    Raymond.c "Heh… what was that?"
    Zoey.c "Nothing."

    scene h101 with dissolve
    n "[Zoey.c] closes her eyes and goes over it in her head, slow, like she’s trying to make sure she doesn’t mess it up."
    Zoey.c "Minestrone. Carrots, zucchini, heat… what else?"
    Raymond.c "Yes, yes. Some vegetables and done. Heh."
    Zoey.c "For here or to go?"
    Raymond.c "For here, of course! Best view in the house. Heh heh."
    Zoey.c "Right... Sit tight. I’ll be back with your soup."

    scene h102 with dissolve
    n "[Zoey.c] heads for the kitchen. She can feel [Raymond.c]'s stare without turning around."
    Zoey.tc "Alright, let's see what we've got to work with."

    scene h103 with dissolve
    n "A big pot of vegetable soup is already simmering on the stove. [Zoey.c] stares down into it like she’s trying to figure out how to turn it into something else."
    Zoey.tc "Okay. This already looks good. Maybe with a few extra ingredients, I can satisfy the oldcock over there."

    scene h104 with dissolve
    Zoey.c "[Mariana.c], you ever heard of minestrone?"
    Zoey.c "Mr. 'I want the usual' out there ordered it. Apparently, Mom makes it for him every day."

    scene h105 with dissolve
    Mariana.c "Of course, mija. Your mamá told me the recipe this morning."
    Mariana.c "It’s simple. A few more vegetables, a little patience, and a little love. That’s all it needs."
    Mariana.c "Mr. [Raymond.last_name] will be very, VERY happy."
    Zoey.c "{i}(under her breath){/i} Great. Now he’ll never leave."
    Mariana.c "What was that?"
    Zoey.c "Ah… nothing. So what’s next?"

    scene h106 with dissolve
    Mariana.c "First, the carrots. Small pieces, all the same size, so they cook together. Like a family."
    n "Her knife flies across the cutting board in a perfect, rapid rhythm."
    Mariana.c "My abuela taught me this. She could chop an onion with her eyes closed."
    Mariana.c "She used to say, 'A little salt, a little pepper, and if that doesn't work, hit it with a hammer.'"
    Zoey.c "We could definitely use a hammer on Mr. Perv over there."

    scene h107 with dissolve
    Mariana.c "See this size? Perfect. Too big, it stays hard. Too small, it disappears."
    n "[Zoey.c] listens closely, fascinated by how much care [Mariana.c] puts into the little things."

    scene h108 with dissolve
    n "After a few minutes, [Mariana.c] starts adding the ingredients to the pot, sharing little tips as she goes."
    Mariana.c "Carrots go in early. They're stubborn little things. Rush them, and they'll stay hard in the middle. No good."
    Mariana.c "The beans go in at the end, or they turn to mush. I learned this the hard way. Una tragedia. The whole family cried."

    scene h109 with dissolve
    n "[Zoey.c] picks up two peppers from the counter, one red and one yellow, and eyes them suspiciously."
    Zoey.c "I'm guessing these go in too? Do I need to cut them first?"
    Mariana.c "Sí, sí! Put them in whole. They give it a little kick. A little personality."

    scene h110 with dissolve
    n "[Zoey.c] adds the peppers to the pot. The vegetables are all in."
    n "The soup bubbles soft and steady, filling the kitchen with a warm, rich smell."

    scene h111 with dissolve
    Mariana.c "And now... the most important part."
    n "[Mariana.c] holds up two jars, one in each hand, like trophies. Both of them are a deeply alarming shade of red."
    Mariana.c "Chili powder. And cayenne. For flavor."
    Mariana.c "A little heat, mija. That’s what makes people remember it."

    scene h112 with dissolve
    n "She tips both jars into the pot with a generous flick of the wrist. Then again. And again. The soup slowly turns a deep, alarming red."
    Mariana.c "Alright, mija. Your turn."
    Mariana.c "Take the pepper. A little at a time. Don't hurry."

    scene h113 with dissolve
    n "[Zoey.c] cracks black pepper over the top, squinting through the steam. Her eyes are already watering."
    Zoey.c "Is it supposed to burn my eyes from over here?"
    Mariana.c "Sí. That's how you know it's ready."

    scene h114 with dissolve
    n "[Zoey.c] makes her way back across the dining room, carefully balancing the steaming bowl on her tray."
    n "[Raymond.c]'s face lights up with a wide grin as his favorite 'meal' makes its way back to his table. His eyes follow every step of its delicious approach."

    scene h115 with dissolve
    Zoey.c "A little hard work, a little love, and a whole lot of carrots. Enjoy your soup, Mr. [Raymond.last_name]!"
    Zoey.c "Try not to burn your tongue."

    scene h116 with dissolve
    n "[Raymond.c]'s grin grows wider, like a wolf catching the scent of something delicious."

    scene h117 with dissolve
    Zoey.c "So... Bon appétit. Eat up before it gets cold."
    Raymond.c "Yes, yes. Heh."
    n "[Raymond.c] 'accidentally' knocks his spoon off the table. It clatters onto the floor."
    Raymond.c "Heh... Butterfingers. Happens all the time."
    Zoey.c "Eyes on your bowl, old man."

    scene h118 with dissolve
    n "[Raymond.c] dips his spoon into the bowl with a big grin and lifts a steaming spoonful of soup to his lips."

    scene h119 with dissolve
    n "For one full second, nothing happens."
    n "Then his face turns red, his eyes nearly pop out, and he starts looking like a man who just swallowed a volcano."

    scene h120 with hpunch
    n "[Raymond.c] sprays the entire mouthful across the table like a busted fire hydrant."

    scene h121 with dissolve
    Zoey.c "HEY! What the hell are you doing?"
    Zoey.c "You spit it all over my table!"

    scene h122 with dissolve
    Raymond.c "{i}(wheezing){/i} Are you trying to KILL me, missy?!"
    Raymond.c "My mouth is on fire! What the hell did you put in this thing?!"
    Raymond.c "I want my money back!"
    Zoey.c "Are you insane? You haven't even paid me yet!"
    n "[Raymond.c] keeps ranting and throwing threats her way, while [Zoey.c] is already about one inch away from completely losing it."

    scene h123 with dissolve
    n "[Zoey.c] presses both hands to her temples. Two weeks of sleepless nights, a hallucination involving a hobo, a breakdown on the storage room floor, and now a disgusting old man throwing threats at her over a bowl of soup."
    Zoey.tc "Perfect. Just perfect. This day can't possibly get any worse."
    n "The broken jukebox hums awake. The needle drops. A Demon Sound song fills the restaurant."
    n "And then, right behind her, a voice. A voice she would know anywhere."

    scene h124 with dissolve
    Rachel.c "Rough mornin', babe?"
    Rachel.c "Want me to deal with the old cock for you? I'm real good with cranky old men."

    scene h125 with hpunch
    n "[Zoey.c] freezes, staring at her as if her eyes are playing tricks on her."
    Zoey.c "[Rachel.short_name!u]?!"
    Zoey.c "WHAT THE HELL?! WHERE HAVE YOU BEEN?! ARE YOU... ARE YOU REAL?!"

    scene h126 with dissolve
    n "[Rachel.c] pushes off the jukebox and saunters past her, as if she hasn't been gone a day."
    Rachel.c "'Course I'm real, silly. What'd you think, I'm a ghost?"
    Rachel.c "I've been keepin' an eye on you while I was gone. Wanted to see if you could survive without me."
    Rachel.c "And look at you. Two weeks, and you're already poisonin' the locals. I'm so proud."
    Zoey.c "Your hair..."
    Rachel.c "You like it? Felt like a change."
    scene h127 with dissolve
    n "She sneaks a taste of the soup, then gives [Zoey.c] a cheeky little look."
    Rachel.c "Now. Want me to teach this old bastard some manners? Make him love every last drop of that soup?"
    Rachel.c "I can be very... convincing."
    scene h128choice with dissolve
    Zoey.tc "It sounds like her. It looks like her. God, it even smells like her."
    Zoey.tc "But [Calysta.c] can wear anybody's face. She's done it to me before."
    Zoey.tc "But what if it's not her? What if I'm just seeing what I want to see?"
    Zoey.tc "...She looks so beautiful, though."
    Zoey.tc "I missed her so damn much... Fuck, what am I supposed to do?"
    menu:
        "It's her. It has to be her.":
            scene h128yes1 with dissolve
            Zoey.c "[Rachel.short_name]... oh my God, it's really you!"
            n "[Zoey.c] throws herself into [Rachel.c]'s arms, holding her so tightly that she can barely breathe. Her fists clutch at that ripped shirt like she's afraid [Rachel.c] might vanish if she lets go."
            Zoey.c "{i}(sobbing){/i} I'm so mad at you. I'm so, SO mad at you."
            Zoey.c "I thought you were dead! I called you every single night! Every damn night!"
            scene h128yes2 with dissolve
            n "And then she kisses her, and the whole world goes quiet. The customers, the soup, the two weeks of hell. All of it melts away like it was never there."
            n "The familiar taste of her lips, the way their bodies instinctively draw closer, the little pauses between kisses when they catch their breath. [Zoey.c] wants to hold on to every second of it."
            scene h128yes3 with dissolve
            n "When she finally pulls back, she cups the back of [Rachel.c]'s neck and holds her there, as if letting go would mean losing her all over again."
            Zoey.c "Okay. Now you're going to tell me everything. Where you were. What happened. Why you didn't call."
            Zoey.c "You owe me that, [Rachel.short_name]. You owe me a lot more than that."

            scene h128yes4 with dissolve
            Rachel.c "And I'll tell you. Every last bit, babe. Swear on my boots."
            Rachel.c "But look at me. I'm right here, and I'm not going anywhere."
            Rachel.c "First things first, though. We gotta fix that little soup disaster of yours." 

            scene h128yes5 with dissolve
            n "[Rachel.c] leans over the table, takes [Raymond.c]'s chin between her fingers, and tilts his flushed, sweaty face up toward hers."
            Rachel.c "Aww. Mouth still burnin', old timer? Poor baby."
            Rachel.c "Let's find you somethin' to cool off with, huh?"
            Rachel.c "Or let's make it worse. Sometimes the best way to heal is to burn it all the way out."
            Raymond.c "{i}(gulping){/i} Y-yes, ma'am."

            scene h128yes6 with dissolve
            n "Without a shred of hesitation, [Rachel.c] hooks her thumbs into her shorts and slides them down, right there in the middle of the restaurant."
            n "[Zoey.c] just stands there, frozen. Her brain has officially left the building."
            Zoey.c "[Rachel.short_name], what are you..."

            scene h128yes7 with dissolve
            n "[Rachel.c] pulls up her shirt and flashes [Zoey.c] a cocky grin, giving her quite a view. Behind her, [Raymond.c] is already fumbling with his belt, his eyes lighting up like a kid on Christmas morning."
            Rachel.c "Eyes on me, babe. Not on him. He's just the help."

            scene h128yes8 with dissolve
            n "[Raymond.c] presses up against her from behind. His cock sits hard against her ass as he rocks against her, grunting like an old engine trying to start."
            Rachel.c "Easy there, cowboy. Don't break a hip."

            call zvid64 from _call_zvid64
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h128yes9 with dissolve
            n "He pushes the head of his cock into her ass and keeps going. [Rachel.c]’s breath catches. Her eyes lock straight onto [Zoey.c]’s."
            n "[Zoey.c] stands there, speechless. She stares, trying to understand what’s happening in front of her."
            n "One moment she was kissing [Rachel.c], crying, holding her tight. The next, [Raymond.c] is deep in her ass, and it feels like a fever dream."
            scene h128yes10 with dissolve
            n "[Rachel.c] drapes her arms over [Zoey.c]'s shoulders and laces her fingers behind her neck, pulling her close while the old man works away behind her."
            Zoey.c "{i}(whispering){/i} [Rachel.short_name]... what are you doing?"
            Rachel.c "Just solvin' a problem, babe. Like the good old days."

            scene h128yes11 with dissolve
            n "[Raymond.c] grabs her hips and picks up the pace. His thrusts turn sharp and heavy, like an old machine finally finding its rhythm."
            n "As [Rachel.c] moans softly, she presses herself closer to [Zoey.c], her body trembling with the rhythm from behind."
            call zvid66 from _call_zvid66
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h128yes12 with dissolve
            n "[Raymond.c] pushes all the way in. His cock sinks deep into her ass as he starts to cum."
            n "His fingers dig deep into her hips. His whole body tenses, old muscles straining as he groans and empties himself inside her."
            Rachel.c "That’s it, old man. Fill me up."

            scene h128yes13 with dissolve
            n "She leans in until her forehead rests against [Zoey.c]'s. Her breath brushes against [Zoey.c]'s lips. For a moment, it almost feels romantic, if not for [Raymond.c] in the frame."
            Rachel.c "{i}(whispering){/i} Missed you so much, babe."
            Zoey.c "[Rachel.short_name]... I—"
            Rachel.c "Shh... You've been holding on for so long. Let me take care of you."
            Zoey.c "Wait... you're [Calysta.c], aren't you? [Rachel.c] would never do this in the middle of a restaurant."
            Zoey.c "This is another one of your little illusions, isn't it?"
            Calysta.c "Took you long enough, darling. Does it matter? I'm the closest thing to [Rachel.c] you'll get right now."
            Calysta.c "Admit it. You've missed having her this close."
            Calysta.c "And judging by that look on your face, I'd say you're enjoying my little performance."
            Calysta.c "Now the real question is... do you want me to stop, or keep playing for you? Mr. Oldcock comes with the package."
            menu:
                "Just a little longer.":
                    Zoey.c "{i}(quietly){/i} I know you're not [Rachel.c]... but God, I miss her so much. Just... keep playing her for me a little longer."
                    Calysta.c "As you wish, darling."
                    scene h128yes14 with dissolve
                    n "Then [Rachel.c] slips out of the old man's grip and kneels in front of [Zoey.c]. Slowly, she peels her shorts down."
                    Rachel.c "Well, well. What do we have here?"

                    scene h128yes15 with dissolve
                    n "She plucks the polaroid free and holds it up, studying the two grinning faces."
                    Rachel.c "You kept me right here, huh? Close to your heart. Well... close to somethin'."
                    Rachel.c "Look how happy we were, babe. We could be that happy again."
                    Rachel.c "All you have to do is just let go."
                    
                    scene h128yes16 with dissolve
                    n "[Rachel.c] rises and presses in close, the photo still pinched between two fingers. [Zoey.c] holds a hand to her head. Her thoughts keep slipping through her fingers like water."
                    Rachel.c "As long as we're together, we can do anything we want."
                    Rachel.c "Don't you want to be with me?"
                    Zoey.c "Of course I do. More than anything."
                    Rachel.c "Then trust me."
                    Rachel.c "Still want to keep going?"
                    Zoey.c "...as long as you're with me."
                    Rachel.c "I'm right here. Always."
                    
                    scene h128yes17 with dissolve
                    n "[Rachel.c] reaches back, wraps her fingers around [Raymond.c]'s cock, and guides him forward toward [Zoey.c]. Slow. Deliberate."
                    n "The tip brushes the outside of her thigh. Warm. Heavy. It lingers there, just barely pressing into the skin."
                    n "[Zoey.c] flinches, but she doesn't step back. Her breath catches. The contact burns hotter than it should. She keeps her eyes on [Rachel.c], holding on to that familiar smile for just a little longer."
                    Zoey.tc "[Rachel.c]..."
                    Rachel.c "Shh. Just feel it."
                    n "She doesn't pull away. The warmth stays. Everything else in the room slips a little further out of reach."
                    call zvid66a from _call_zvid66a
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h128yes18 with dissolve
                    n "He slips through the little heart-shaped opening. [Zoey.c]'s eyes snap wide. For a moment, she forgets to breathe."
                    n "The tip rests against her. Close enough that the heat of it sinks into her skin. Every small shift sends a slow, heavy pulse between her legs."

                    call zvid67 from _call_zvid67
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h128yes19 with dissolve
                    n "[Rachel.c] crouches behind her. Her hands move slowly over [Zoey.c]'s body, tracing every curve, trying to make her feel safe."
                    n "[Zoey.c] bites her lip. The feelings crowd in all at once. Warm. Heavy. Impossible to name. The only clear thing left is that she doesn't want this to end. Doesn't want [Rachel.c] to disappear again."
                    Zoey.c "Don't... don't go."
                    Rachel.c "I'm not going anywhere."
                    n "Her hands stay. [Zoey.c]'s breath stays shallow. For the first time in two weeks, she lets herself stop fighting."
                            
                    scene h128yes20 with dissolve
                    n "[Rachel.c] moves behind her and crouches, slowly sliding [Zoey.c]'s panties down. A sickly yellow glow flickers in her eyes, like fire burning through poison."
                    n "She smiles. Soft. Familiar. Like nothing's wrong."
                    Rachel.c "There you go... that's my girl."
                    Rachel.c "You can stop holding back now, [Zoey.c]. Just let it happen."

                    scene h128yes21 with dissolve
                    n "[Rachel.c] rises and pulls [Zoey.c] firmly against her chest, her arms winding around her like a snake tightening its coils around its prey."
                    Rachel.c "There's nothing to be afraid of... I've got you."
                    Rachel.c "Are you ready for the next step?"
                    n "[Zoey.c] hesitates for a moment before giving a faint nod."
                    Zoey.c "With you... I'd go through hell."

                    scene h128yes22 with dissolve
                    Rachel.c "That's exactly what I like to hear, baby."
                    Rachel.c "Now, lean against me and relax. It'll feel like a needle... well, a slightly bigger one. And a lot less painful."
                    n "[Raymond.c]'s cock is rock-hard, pressed against her, twitching like it already knows where it's going."
                    scene h128yes23 with dissolve
                    n "[Rachel.c] keeps her grip on [Raymond.c]'s cock and pushes the tip against [Zoey.c]. It slips between her lips."
                    n "Her pussy closes around it. Tight. Uncertain. Like a door that opened just enough and then changed its mind. The muscles pull in slow and firm, holding the head right at the edge."
                    Rachel.c "{i}(whispering){/i} It's okay. I'm here. Almost there."
                    call zvid68 from _call_zvid68
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h128yes24 with dissolve
                    n "He pushes in. The resistance gives, slow and careful. Her body opens around the thick stretch of him, heat flooding in where the fight used to be."
                    Zoey.c "Nngh... Rach..."
                    Rachel.c "You're doing great, baby."
                    n "The head sinks past the edge and stays there. Warm. Heavy. Inside her. Moving slow. Back and forth."

                    call zvid69 from _call_zvid69
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h128yes25 with dissolve
                    n "[Raymond.c] grabs her hips with both hands and holds on tight, grunting with every thrust. He's all the way in now. The last of her resistance is gone."
                    Rachel.c "Fuck yes. Keep going, baby. Let him all the way in. Don't fight it."
                    Zoey.c "Ahh... I really shouldn't..."
                    n "Her body takes him anyway. Deep. Full. Every thrust pushes the thought a little further away."

                    call zvid70 from _call_zvid70
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h128yes26 with dissolve
                    n "[Raymond.c] pushes in one last time and stays there, cumming deep inside her. The heat floods in. For a moment, every worry [Zoey.c] had goes quiet."
                    call zvid70b from _call_zvid70b
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                "Not interested.":
                    scene h128yes13 with dissolve
                    Zoey.c "No. The real [Rachel.c] is still out there, and I'm going to find her. You're just a cheap imitation."
                    Zoey.c "Stay away from me."

        "Nice try, [Calysta.c].":
            scene h128no1 with dissolve
            n "[Zoey.c] narrows her eyes and raises a single finger."
            Zoey.c "Hold on a second."
            Zoey.c "That jukebox has been broken for as long as I can remember. And I didn't see you come through that door."
            Zoey.c "Pretty damn sure you weren't in the corridor or the restroom either."
            Zoey.c "Nice try, [Calysta.c]. Love the new hair, by the way."
            scene h128no2 with dissolve
            Rachel.c "Are you fuckin' SERIOUS right now?!"
            Rachel.c "I come back from God knows where, and THIS is how you greet me?!"
            n "Her expression cracks for a second. Something cold and wrong slides under the surface. She's furious. Not because she's hurt. Because she's been caught."

    scene h129 with dissolve
    n "Two cool hands clamp onto [Zoey.c]'s cheeks."
    Harmony.c "[Zoey.short_name]! Hey! HEY! Look at me!"
    Harmony.c "Snap out of it! It's not real! None of it is real!"
    Harmony.c "That's not [Rachel.c]. That's [Calysta.c]. You're exhausted, and she took the opportunity. She poured everything she had into showing you this."

    scene h130 with dissolve
    n "[Zoey.c] blinks. The restaurant snaps back into focus. The jukebox sits silent and dead. No [Rachel.c]. Just [Zoey.c], standing in the middle of the dining room while [Raymond.c] keeps yelling at her, red-faced and furious."
    Zoey.tc "{i}(shaky){/i} Where... where did she go?"
    Harmony.c "It's okay. You're good now. I just... couldn't wake you up in time."

    scene h131 with dissolve
    Raymond.c "And I'm gonna have this place shut down! You hear me?! That soup was hotter than the devil's asshole!"
    Raymond.c "That's it! I'm calling the health department! And don't be surprised when your rent goes up!"

    scene h132 with dissolve
    n "Something inside [Zoey.c] finally snaps. All the frustration she's been bottling up for weeks comes pouring out, and [Raymond.c] gets the full force of it."
    Zoey.c "You know what? FUCK OFF, [Raymond.c]."
    Zoey.c "Either eat your soup and keep your mouth shut, or get the HELL out. The door's right there. Your choice."

    scene h133 with dissolve
    n "[Zoey.c] storms into the back corridor. A dim red light hums overhead."
    n "She sinks to the floor and covers her face with both hands. Weeks of fear, exhaustion, and heartache finally catch up with her."
    n "The polaroid lies on the floor beside her."

    scene h134 with dissolve
    n "[Harmony.c] appears beside her and quietly sits down, shoulder to shoulder."
    Harmony.c "Hey... you okay?"
    Zoey.c "{i}(sniffling){/i} Am I going crazy, [Harmony.c]?"
    Zoey.c "Every time I close my eyes, she's there. Showing me things... messing with my head. Laughing at me."
    Zoey.c "And this time... she showed me [Rachel.c]. It was exactly like her. Her voice, her smell... everything."
    Zoey.c "For a moment, I actually believed it was her."
    Zoey.c "But it was all fake. Just another fucking illusion. [Calysta.c] knows how badly I'm falling apart, and she's using every bit of it against me."

    scene h135 with dissolve
    Harmony.c "Wanna know the first thing I remember about that place? Neon City?"
    Harmony.c "Darkness. Just darkness, and me, sitting on a bed. The same bed you were sitting on after you died."
    Harmony.c "I didn't know who I was. I didn't know where I was. I didn't know anything."
    Harmony.c "And then my mom found me."
    Harmony.c "She took my hand and said, 'We have to go. Now.' So we ran."
    Harmony.c "Everything was falling apart. The neon lights kept flickering, and the sky was always red, like it was bleeding."
    Harmony.c "We ran. We hid. We fought. We never looked back. Not once. Until we couldn't run anymore."
    Harmony.c "Mom was so beautiful. She told me all kinds of stories about Earth, about the world she came from... and how she'd died."
    Harmony.c "I was still... still in her womb when it happened."
    Harmony.c "A whole week... That was all the time I had with her."

    scene h136 with dissolve

    Harmony.c "Then SHE showed up in the middle of the night. Fire everywhere. Creatures all around us. We were surrounded."
    Harmony.c "And Mom... somehow, she managed to get me out. She took my hand, looked me in the eyes, and said, 'Don't look back. Just run.'"
    Harmony.c "Then she smiled, kissed the top of my head, and whispered, 'Never surrender.'"
    Harmony.c "I wanted to turn around. GOD, I wanted to run back to her. But I'd promised her I wouldn't. So I kept running."

    scene h137 with dissolve
    n "[Harmony.c] lays her hand over [Zoey.c]'s."
    Harmony.c "We're not sisters, [Zoey.short_name]. But I know exactly how you feel right now."
    Harmony.c "Trapped. No hope. Nowhere to go. Nothing but darkness in every direction."
    Harmony.c "I spent my whole life as a prisoner. And I wasn't the only one. Everyone in that place was a prisoner. Even her."
    
    scene h138 with dissolve
    n "[Harmony.c] scoots closer to [Zoey.c], closing the little space between them."
    Harmony.c "But over here? She's nothing. A voice. A bad dream. A hallucination with a superiority complex."
    Harmony.c "She can't touch you unless you hand her the keys."
    Harmony.c "You're NOT the one falling, [Zoey.short_name]. SHE is. She fell all the way down into your head, and she's never getting back out."
    Harmony.c "I promised my mom I'd never let that stinky bitch win. And now I'm promising you."
    Harmony.c "We're going to find [Rachel.c]. My sister. Your girl. Together."

    scene h139 with dissolve
    n "[Zoey.c] wraps her arms around [Harmony.c] and holds her tight, not quite ready to let go."
    Zoey.c "Thanks, [Harmony.c]. I really needed that."
    Zoey.c "You're the best."
    Harmony.c "Yeah, yeah. Don't get all mushy on me."
    Harmony.c "Now go wash your face and finish your shift before [Mariana.c] starts wondering what happened."

    scene h140 with dissolve
    n "The lunch rush finally dies down."
    n "In the storage room, [Zoey.c] spreads everything out on the floor. Books, old maps, and the documents from the military camp. She's still looking for anything that might lead her to [Rachel.c]."
    
    scene h141 with dissolve
    Zoey.tc "'The Walking Boner.' 'The Quiet One.' 'Ash.' 'Viper.'"
    Zoey.tc "These names make absolutely no sense."
    Zoey.tc "The only real lead I've got is Hedonterra. And that's just some biotech company. I don't even know what the hell that has to do with anything."
    Zoey.tc "Somebody on this list has to know where she is. And all I've got are these stupid nicknames."

    scene h142 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "The door creaks open, and a pair of high heels clicks into the room."
    Mariana.c "[Zoey.c]? There you are. Is everything alright, mija?"
    Mariana.c "Almost two hours. I was getting worried."

    scene h143 with dissolve
    Zoey.c "AH! [Mariana.c]! Hey! Hi! Everything's fine! Totally fine!"
    n "[Zoey.c] scrambles to sweep the papers into a pile, nearly knocking over the cola."
    Zoey.c "I was just... studying! I've got a history exam next week! Very... historical!"

    scene h144 with dissolve
    Mariana.c "History, huh?"
    n "[Mariana.c] crouches beside her, eyeing the book at the top of the pile."
    Mariana.c "And what about those spells? Are they part of your history exam too?"
    Zoey.c "...You'd be surprised how much history involves witchcraft."

    scene h145 with dissolve
    Zoey.c "Okay. Okay, look. I'll tell you. But you have to swear you won't tell anyone."
    Zoey.c "ESPECIALLY not Mom."
    Mariana.c "Ay, mija. Of course. I know how to keep my mouth shut."
    Mariana.c "Now tell me. What are you looking for?"

    scene h146 with dissolve
    n "[Mariana.c] kneels down beside her, and [Zoey.c] hands her the list, tapping the names with her finger."
    Zoey.c "These people. I need to find them. They're connected to... something. Something really important."
    Zoey.c "But they're all nicknames. I've searched every single one online. Nothing. Zero."
    Zoey.tc "I can't tell her it's about [Rachel.c]. Not yet. The less she knows, the safer she is."
    Mariana.c "Hmm. Let me see..."

    scene h147 with dissolve
    n "[Mariana.c] runs a finger down the list. Past 'The Quiet One.' Past 'Viper.' It stops. Her eyebrows climb."
    Mariana.c "Ay, no. The Walking Boner? Sí... yes. I know this one."
    Zoey.c "You know a guy called the Walking Boner."
    Mariana.c "Mija, every girl who ever danced in this city knows him. Not that I would. Personally. Ahem."
    Mariana.c "Big football star. Sits in the VIP, tips with hundreds, and always, ALWAYS wears the same green suit."
    Zoey.c "So, does this Mr. Boner have an actual name?"
    Mariana.c "Sí... His name is [Charles.full_name]. But don't tell anyone, mija. Those people are very bad news."

    scene h148 with dissolve
    n "[Zoey.c] snatches the paper back, her eyes widening as she reads the name again."
    Zoey.c "Wait. THE [Charles.full_name]?!"
    Zoey.c "I know who he is! He only retired, like, three years ago!"
    Mariana.c "¡Sí! That [Charles.full_name]. A big shot, mi niña."

    scene h149 with dissolve
    n "[Mariana.c] hooks a thumb under the strap of her apron, suddenly all business."
    Mariana.c "Then you know you can't just walk up to him, mija."
    Mariana.c "Men like him don't go to normal clubs. They go to private ones. VIP rooms. Security everywhere. Lists. Rules."
    Mariana.c "The only girls who get close to him are the ones dancing for him."
    Mariana.c "Trust me. I know these places. I used to work in one a while back."
    Mariana.c "And dress nice, mija. A pretty dress, show a little leg, maybe some cleavage. They need to like what they see before they let you through that door."
    Zoey.c "So, what's this club called?"
    Mariana.c "[Pedro.c]'s PP Pumper."
    Zoey.c "Yeah. Of course it is."
    Mariana.c "Sí. Big scary guy at the back door. You can't miss him."

    scene h150 with dissolve
    n "[Zoey.c] launches herself at [Mariana.c] and hugs her so hard that [Mariana.c] lets out a little squeak."
    Zoey.c "THANK YOU! Oh my God, [Mariana.c], thank you!"
    Zoey.c "Don't worry about the rest. I'll figure it out."
    Mariana.c "{i}(wheezing){/i} Okay... okay, I get it, mija! You love me! Now let me breathe!"

    scene h151 with dissolve
    n "[Zoey.c] practically skips toward the door, barely able to contain her excitement."
    Zoey.c "See you later, [Mariana.c]! You're the best!"
    Mariana.c "Take care, mija! And don't do anything I wouldn't do!"

    scene h152 with dissolve
    n "Out on the street, the sun is shining. And for the first time in two weeks, so is [Zoey.c]."
    n "A name. A real name. After fourteen days of dead ends, she finally has a thread to pull."
    Zoey.c "Okay. A VIP club means I need a dress. A good one. A 'let me in, I'm definitely supposed to be here' dress."

    scene h153 with dissolve
    n "Meanwhile, behind the counter of a pricey little boutique downtown, [Scarlett.c] lounges on a velvet couch with her phone propped up in front of her face. Her boyfriend is on the other end of the video call."
    Scarlett.c "Hiii, babe. Did you miss me?"
    Scarlett.c "No, don't be shy. Tell me EXACTLY what you're thinking. I wanna hear every little detail."

    scene h154 with dissolve
    Scarlett.c "Mmm... is that for me, babe?"
    Scarlett.c "Oh, I like what I'm seeing. Don't stop now."
    Scarlett.c "Mmm... oh, yeah. That's it, babe. Touch it for me."
    Scarlett.c "No, no, keep the camera right THERE. Don't you dare move it. I wanna watch."
    Scarlett.c "God, I love seeing you like this."
    Scarlett.c "That's it, handsome. Don't rush. We've got all the time in the world."
    call zvid71 from _call_zvid71
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h155 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "The little bell over the door jingles as [Zoey.c] steps inside. Soft music. A cloud of perfume that smells expensive in a way she can't afford. And not a single soul in sight."

    scene h156 with dissolve
    Zoey.c "Hello? Anybody here?"
    Zoey.tc "Okay, maybe they're just in the back."

    scene h157 with dissolve
    n "Behind the counter, [Scarlett.c] doesn't hear the bell. The only thing that matters right now is on the other end of that line."
    Scarlett.c "Fuck... babe, right there. Don't stop."
    Scarlett.c "Harder. I wanna see you cum."
    scene h158 with dissolve
    n "Two fingers curl right where she needs them. She's soaked, and every movement makes a wet, slick sound she can't really keep quiet."
    n "Her thumb finds her clit and rubs it in tight, quick circles. Her hips lift off the chair to chase her own hand. The wheels squeak. She doesn't care."
    call zvid72 from _call_zvid72
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h159 with dissolve
    n "Her fingers pump faster, deeper, her breath coming in sharp little hiccups. The chair rattles under her like it's trying to escape."
    Scarlett.c "Yes... yes, YES! Don't stop, babe! Cum for me! Cum with me!"
    Scarlett.c "I'm ready... oh my GOD, I'm SO ready..."
    call zvid73 from _call_zvid73
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h160 with dissolve
    n "[Zoey.c] wanders deeper into the store. Somewhere near the register, something is squeaking. And panting. And... squelching?"
    Zoey.tc "What the hell is that sound?"
    Zoey.tc "Is somebody crying back there? Or dying? Or..."

    scene h161 with dissolve
    n "And then, with a long, high-pitched cry, [Scarlett.c] comes. Hard. Her whole body locks up as a glittering spray bursts from her, arcing high over the counter like a busted lawn sprinkler on a hot summer day."
    scene h162 with dissolve
    n "[Zoey.c] steps around the rack at exactly the wrong moment. The spray sails right past her face, so close she feels the warm mist on her cheek."
    Zoey.c "WHAT THE FUCK?!"

    scene h163 with dissolve
    n "[Scarlett.c] is still riding it out, eyes squeezed shut, toes curled, hips twitching through every aftershock. She has no idea she's got a live audience."
    n "On the other end of the call, he's right there with her, cumming just as hard."
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h164 with dissolve
    n "Her eyes open. And there, right in front of her, [Zoey.c] is standing."
    n "For one long, awful second, neither of them moves."
    Scarlett.c "Gotta go, babe! Bad signal! Love you! BYE!"
    Scarlett.c "OH MY GOD! What are you doing here?!"
    n "[Scarlett.c] slams the phone face-down onto the counter. The impact cracks its case."

    scene h165 with dissolve
    n "[Zoey.c] keeps her back turned, giving [Scarlett.c] a chance to pull herself together."
    Zoey.c "Um... hi. I did call out, but I guess you were... busy."
    Zoey.c "Everything okay back there?"
    Zoey.c "And, uh... are you still taking customers?"

    scene h166 with dissolve
    n "Behind her, fabric rustles as [Scarlett.c] hurriedly tries to get herself together."
    Scarlett.c "Y-yes! Everything's fine!"
    Scarlett.c "I was just... giving the place a quick clean!"
    Zoey.c "Yeah... that's one way to keep the place spotless, I guess."

    scene h167 with dissolve
    Scarlett.c "Okay... let's just forget all that happened. So, what are we looking for?"
    Zoey.c "Um... a dress. Something that'll get me into a nightclub without anyone stopping me."
    Scarlett.c "A CLUB?! Oh my God, YES! Now we're talking! Come on, fitting room. Let's go!"

    scene h168 with dissolve
    Scarlett.c "Okay, tell me everything. What's the vibe? Classy sexy? Dangerous sexy? 'I'm here to ruin your marriage' sexy?"
    Zoey.c "Uh... Do you have anything in the 'I'll hate myself for wearing this tomorrow' category?"
    Scarlett.c "Oh, I LOVE a girl with a mission."
    
    scene h169 with dissolve
    n "[Scarlett.c] snaps a measuring tape taut between her hands like a ninja with nunchucks."
    Scarlett.c "First, measurements. For a perfect fit, I'm gonna need you naked."
    Zoey.c "Naked? Like, all the way naked?"
    Scarlett.c "Do you want to get into that club or not? Then no shortcuts. Clothes off!"
    Zoey.c "Ugh... Fine. Let's just get this over with."
    scene h170 with dissolve
    n "[Zoey.c] pulls her top over her head, feeling about as comfortable as a cat at a bath party."

    scene h171 with dissolve
    n "Down to nothing but her panties, she stays still while [Scarlett.c] wraps the tape around her chest, suddenly all business."
    Scarlett.c "Oh, wow. Okay. Okay, okay. These are... wow."
    Scarlett.c "Don't worry. I've got just the thing to make these puppies sing."

    scene h172 with dissolve
    n "The tape slides down to her waist. That's when [Scarlett.c] catches the edge of a photo tucked into the heart cutout of [Zoey.c]'s panties."
    Scarlett.tc "Ohh. Someone special."
    Scarlett.tc "Nope. Not asking."
    Scarlett.c "By the way, I'm [Scarlett.c]. What's your name, gorgeous?"
    Zoey.c "[Zoey.c]."
    Scarlett.c "Lovely! Now, let's get these measurements done."

    scene h173 with dissolve
    Scarlett.c "Aaaand... we're done!"
    Scarlett.c "Wait right here. Don't move. I've got some amazing pieces that'll look absolutely perfect on you!"

    scene h174 with dissolve
    n "A few minutes later, [Scarlett.c] wheels in three mannequins, each one wearing an outfit she's clearly put together with love and zero regard for modesty."
    Scarlett.c "Okay, tell me you're not already in love with these!"

    scene h175 with dissolve
    Zoey.c "Oh my God, [Scarlett.c]. These are actually gorgeous!"
    Zoey.c "How did you put all this together so fast?"
    Scarlett.c "Babe, please. Fashion is my cardio."

    scene h176 with dissolve
    n "[Zoey.c] slips into the first outfit: a dark blue, skintight number that hugs every curve, paired with stockings and a garter around her thigh. She adds her sunglasses for good measure."
    Scarlett.c "OH. MY. GOD."
    Scarlett.c "I mean... HELLO?! Who gave you permission to look that good?"
    Zoey.tc "Okay, she's not wrong. This one actually looks amazing."

    scene h177 with dissolve
    n "The second is a dark blue dress with cutouts in all the right places."
    Scarlett.c "Okay, now THIS is dangerous. I love it!"
    Zoey.c "I'm not sure I'm ready to be seen in public wearing this."
    Scarlett.c "That's the whole idea! Let them stare. You've got nothing to hide."

    scene h178 with dissolve
    n "The third is black, high-collared, and slit so high up the sides that the slits are basically a rumor."
    Scarlett.c "Now THIS is what I call a killer combination. Classy up top, trouble down below!"
    Zoey.c "I mean... do you think this might be a bit much?"
    Scarlett.c "Honey, nobody turns heads by playing it safe."
    Zoey.tc "As much as I love the last two, I'm not sure I'm ready for either of them. I'll stick with the first one."
    Scarlett.c "Excellent choice. You looked gorgeous in that one!"
    scene h180 with dissolve
    Scarlett.c "And that'll be five hundred dollars, babe!"
    Scarlett.c "Cash or card?"
    Zoey.tc "FIVE HUNDRED?! For, like, six square inches of fabric?!"

    scene h181a2 with dissolve
    n "A familiar finger traces [Zoey.c]'s lips from behind. [Calysta.c] leans over her shoulder, eyes narrowed at [Scarlett.c] like a cat watching a goldfish bowl."
    Calysta.c "Are you really going to spend your hard-earned money... or play your cards right and take it for free?"
    Calysta.c "It's all about knowing which strings to pull... which words to whisper, and where to place your hands."
    Calysta.c "And then you don't even have to ask. The dress is yours."
    Calysta.c "Want me to show you?"    
    menu:
        "Hear her out.":
            scene h181cal1 with dissolve
            Zoey.c "Something tells me I'm going to regret asking, but go on. What's your brilliant idea?"
            Calysta.c "Good girl. Now, look at her..."
            Calysta.c "She's practically begging to be noticed. All you have to do is give her what she wants."
            Calysta.c "A little admiration. A little affection. Make her feel irresistible."
            Calysta.c "Once she's eating out of your hand, ask for your little favor."

            scene h181cal2 with dissolve
            Calysta.c "There... don't rush. Let your hand wander just enough to make her wonder where it might go next."
            Calysta.c "Watch her breathing. The little things will tell you when she's enjoying herself."

            scene h181cal3 with dissolve
            Calysta.c "Now whisper something in her ear. Tell her exactly how badly you want her."
            Zoey.c "{i}(whispering){/i} ...I've wanted to touch you since I walked in."
            Scarlett.c "Oh... wow. You don't waste time, do you?"
            n "[Scarlett.c] bites her lip, trying to look unimpressed. Her pulse sells her out."

            scene h181cal4 with dissolve
            Calysta.c "The moment you start moving against her walls, she stops thinking. Then she's yours."
            n "Her hand disappears under the skirt. Fingers find her clit through the thin fabric, then slip underneath. She's dripping. [Scarlett.c] lets out a shaky breath."
            n "One finger pushes slowly inside. [Scarlett.c]'s hips shift, just a little."
            call zvid75 from _call_zvid75
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene h181cal5 with dissolve
            Calysta.c "Keep it slow. Let her feel every moment."
            Calysta.c "Little by little, you're bringing her closer to the point of no return."
            Calysta.c "Then, just when she's completely lost in it... stop. Let her beg you to continue."
            Scarlett.c "W-what are you doing?!"
            Scarlett.c "Ahh... please. Don't stop."
            Calysta.c "And just like that, she owes you."
            scene h181cal6 with dissolve
            n "In the fantasy, [Zoey.c] holds up her glistening fingers. [Scarlett.c] stares at them like they're dipped in chocolate."
            Calysta.c "There. Her pride, her composure... all slipping away."
            Calysta.c "Now look at her. Watching your hands like a hungry little thing waiting to be fed."
            scene h181cal7 with dissolve
            n "[Scarlett.c] takes [Zoey.c]'s wrist. There's still pussy juice dripping from her middle finger. She brings it to her mouth and starts to suck it clean, eyes closed."
            Calysta.c "There you have it. She's practically eating out of your hand. Still think you need to pay for that dress?"
            scene h181cal8 with dissolve
            n "[Zoey.c] grabs her head with both hands and snaps herself out of it. The fantasy shatters like glass."
            Zoey.tc "JEEZ! GET OUT OF MY HEAD, [Calysta.c]! I'm not doing any of that!"

            scene h181cal9 with dissolve
            Scarlett.c "Um... babe? You okay? You've been staring at my skirt for, like, a full minute."
            Zoey.c "Fine! Totally fine! Just... doing math. In my head. About money."
        "Tune her out.":
            Zoey.tc "Nope. Not listening. La la la la la."
            Calysta.c "{i}(huffing){/i} Fine. Be poor, then."
    scene h181a1 with dissolve
    if Zoey.money >= 500:
        Harmony.c "Okay, [Zoey.c]. You've got enough to buy the dress. It'll leave us a little tight on cash, but... we're talking about [Rachel.c] here."
        Harmony.c "Or you could just talk to [Scarlett.c]. Be honest with her. Tell her why this matters so much to you."
        Harmony.c "She seems like a bit of a softie beneath all that glitter."
    else:
        Harmony.c "Okay, [Zoey.c]. Looks like buying the dress is out of the question. But that doesn't mean you're out of options."
        Harmony.c "You could just talk to [Scarlett.c]. Be honest with her. Tell her why this matters so much to you."
        Harmony.c "She seems like a bit of a softie beneath all that glitter."
    scene h181choice with dissolve
    Zoey.tc "Alright, let's think this through."
    $ config.menu_include_disabled = True
    menu:
        "Pay for it ({color=e60712}{i}-$500{/color}{/i})" if Zoey.money >= 500:
            $ intro_apply_stats(money=[(Zoey, -500)])
            scene h181pay1 with dissolve
            play sound "audio/sfx/money1.ogg"
            Zoey.c "Here you go. Five hundred, in cash."
            Zoey.tc "Well, there goes my financial stability."
            scene h181pay2 with dissolve
            Scarlett.c "Pleasure doing business with you, gorgeous!"
            Scarlett.c "You're gonna look like a whole snack. No, forget that. The entire damn buffet!"


        "Ask to pay later ({color=e60712}{i}-$500{/color}{/i} next visit)":
            $ shop_owe[(CharacterType.ZOEY, "shoppingcenter", "changingroom")] = 500
            scene h181paylater1 with dissolve
            Zoey.c "Look, [Scarlett.c], I wouldn't normally ask someone for something like this. But someone I care about is missing, and I think that club might be my best chance of finding her."
            Zoey.c "I don't have the money right now. But I'll come back and pay you, I promise. I'm not going to leave you stuck with the bill."
            Zoey.c "I just... can't give up on her. Not now."
            n "[Zoey.c]'s voice starts to crack. She looks down, trying to blink away the tears, but they keep coming. Before long, she's quietly crying."

            scene h181paylater2 with dissolve
            n "The playful smile disappears from [Scarlett.c]'s face. She reaches out and gives [Zoey.c]'s shoulder a gentle, reassuring squeeze."
            Scarlett.c "Oh, babe. Hey. Hey, no, no, no. Don't cry. If you cry, I'll cry, too."
            Scarlett.c "Look, I'll let you have it this once. Just promise me you'll come back and settle up, alright?"

            scene h181paylater3 with dissolve
            n "[Zoey.c] throws her arms around her. [Scarlett.c] squeaks, then hugs her back. Tight."
            Zoey.c "Thank you. Seriously. Thank you."
            Scarlett.c "Oh, God, stop. You're gonna ruin my makeup. Now go find your girl, babe."

            scene h181pay3 with dissolve
            Harmony.c "See? People can surprise you. You don't have to manipulate them or use them just to get what you want."
            Harmony.c "Sometimes, all you have to do is be yourself and be honest."
            Harmony.c "And we'll find [Rachel.c], [Zoey.short_name]. We just have to keep moving forward, one step at a time."

    $ config.menu_include_disabled = False
    scene h182 with dissolve
    n "Sunlight washes over [Zoey.c] as she makes her way down the street, carrying a little more hope than she did when she walked in."
    Zoey.tc "Alright. Next stop: home. Grab the gun, track down Mr. Boner, and get some answers about [Rachel.c]."
    scene h183 with dissolve
    n "A sudden ring interrupts her thoughts. Mom is calling."
    Zoey.tc "Oh, Mom's calling. Great. Just act normal. Don't mention [Rachel.c], the club, or the gun. How hard can that be?"
    scene h184 with dissolve
    Zoey.c "Hey, Mom! How's it going?"
    Zoey.c "Yeah, yeah, I'm good. I actually left early today. [Mariana.c]'s holding down the fort."
    Zoey.c "No, nothing's wrong. I'm fine! You don't have to panic every time I don't pick up right away."
    Zoey.c "Wait, you're coming home in a day or two?"
    Zoey.c "Oh, that's great!"
    Zoey.c "Yeah, I'll be fine. Don't worry about me, Mom."
    Zoey.c "Love you too. Bye!"

    scene h185 with dissolve
    n "She tucks the phone away and keeps walking, weaving through the afternoon crowd, running through the plan in her head."

    scene h185a1 with dissolve
    n "[Zoey.c] rounds the corner just as [Ashley.c] steps out of [Raymond.c]'s apartment. One hand is still covering her mouth, and she looks a little flustered."
    Ashley.c "Hey, [Zoey.c]."
    Zoey.c "Hey. You okay? You look a little... out of breath."
    Ashley.c "Yeah! I'm fine. I was just... taking care of the rent situation."
    Zoey.tc "Wait... is that cum on her chest?"
    Zoey.c "Oh. Okay, then. Well, see you around, [Ashley.c]."
    Ashley.c "See you, [Zoey.c]."

    scene h185a2 with dissolve
    play sound "audio/sfx/doorclose.ogg"
    n "[Zoey.c] slips inside and nudges the door shut behind her with her heel. Sunglasses still in hand, she pauses in the entryway and listens."
    n "Nothing. No voices from the living room, no footsteps upstairs, not even the familiar low hum of the fridge. The whole apartment feels unusually still."
    n "Mom's still away. Dad's still at his 'meeting.' No one to ask where she's going. No one to get in her way."
    Zoey.tc "Alright. Just me, an empty apartment, a gun, and a terrible plan. Let's do this."
    scene h185a3 with dissolve
    n "In her room, she drops to her knees beside the bed and slides out a small wooden chest she keeps hidden underneath it, behind a fortress of old shoeboxes."
    n "Her hand lingers over the lid. For a moment, she wonders if this is really a good idea."

    scene h185a4 with dissolve
    n "The lid creaks open. Inside are a revolver, a box of bullets, [Rachel.c]'s thin gray bracelet, and another Polaroid. [Zoey.c] isn't quite ready to look at that one yet."
    Zoey.tc "Funny. All her stuff barely fills half this little box, and somehow she still manages to leave a mess in my head."
    n "A faint smile tugs at the corner of [Zoey.c]'s lips."
    scene h185a5 with dissolve
    n "She picks up the Polaroid first. Her thumb brushes across [Rachel.c]'s face."
    Zoey.c "{i}(softly){/i} Just hang in there, [Rachel.short_name]. I'm going to find you."
    Zoey.c "And when I do, you're gonna owe me one hell of an explanation."

    scene h185a6 with dissolve
    if Zoey.has_item("gunslinger"):
        n "She lifts the revolver with both hands. It's heavier than she remembers, but her hands know what to do with it."
        n "For a moment, she's back on that rainy afternoon with [Rachel.c]. She remembers how frustrated she'd been, how badly she'd wanted to give up. But [Rachel.c] had stayed right beside her, encouraging her to try again."
        n "A small smile creeps across [Zoey.c]'s face. She can almost hear [Rachel.c]'s voice, probably being unbearably smug about the whole thing."
        Zoey.tc "You'd be pretty impressed with me right now, wouldn't you?"
    else:
        n "She lifts the revolver with both hands, shifting it awkwardly in her grip. The weight feels strange, and she can't quite get comfortable holding it."
        n "Her mind drifts back to that rainy afternoon with [Rachel.c]. She remembers how effortlessly [Rachel.c] had handled the gun, how cool and confident she'd looked. One shot. Every last can knocked flying."
        n "And that stupidly smug smile afterward... like she'd just done the most ordinary thing in the world."
        Zoey.tc "Of course you made it look easy. Show-off."
        Zoey.tc "God, I wish you were here to show me how it's done."

    scene h185a7 with dissolve
    n "One by one, she loads the bullets into the cylinder. Her fingers aren't nearly as steady as she'd like."
    Zoey.tc "I've been telling myself I'll do whatever it takes to find [Rachel.c]."
    Zoey.tc "But what happens when it actually comes down to pulling the trigger?"
    Zoey.tc "God... I don't even know if I can do that."
    scene h185a8 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "The door creaks open. [Mariana.c] peeks around the frame, her eyes quickly settling on the revolver in [Zoey.c]'s hands. One look at the open chest is enough to make her suspicious."
    Mariana.c "You going somewhere?"
    
    scene h185a9 with dissolve
    n "[Zoey.c] jumps about a foot in the air and throws her hands up. The open cylinder swings loose, and bullets rain onto the floor, bouncing and rolling in every direction."
    Zoey.c "[Mariana.c]! Jesus! Ever heard of knocking?!"

    scene h185a10 with dissolve
    n "[Zoey.c] shoves the revolver behind her back and freezes, as if hoping the last few seconds might somehow undo themselves."
    Zoey.c "I wasn't... this isn't... I was just getting ready. For the club. You know. Girl stuff."

    scene h185a11 with dissolve
    Mariana.c "Girl stuff, huh?"
    n "[Mariana.c] lowers herself beside the open chest and reaches inside. She picks up a bullet, turning it slowly between her fingers before giving [Zoey.c] a rather unconvinced look."

    scene h185a12 with dissolve
    n "[Mariana.c] straightens up and steps closer, holding the bullet between two fingers, right in front of [Zoey.c]'s face."
    Mariana.c "Is this the new lipstick everyone's wearing? Very bold color. Very... deadly."
    Mariana.c "When I go to a club, mija, I bring lipstick and gum. Security finds one of these in your purse? No questions. They break your fingers first."
    n "[Zoey.c] stares down at her feet. She's never been a good liar, and right now, she isn't even trying."
    Zoey.c "Okay, before you ask... I have a perfectly reasonable explanation."
    Zoey.tc "I just need a second to find it."
    Mariana.c "Come, mija. Before you do something you'll regret, listen to me."
    
    scene h185a13 with dissolve
    n "[Mariana.c] sits down on the edge of the bed, still turning the bullet between her fingers, and pats the spot beside her. After a long moment, [Zoey.c] gives up and sits."
    Mariana.c "That girl in the picture... she's the reason you're doing all this, no?"
    Mariana.c "Maybe I don't know the whole story, but I'm not blind, [Zoey.c]."
    Mariana.c "I know what it is to lose someone you love. And I know what desperation makes you do when all you want is to have them back."
    Mariana.c "Before I came here, I had a family. Mamá. Papá. And a little sister who never, ever knew when to shut up."
    Mariana.c "The Demonio cartel... they took them. All of them. In a single night."
    Mariana.c "All because they wanted to send a message... to someone."

    scene h185a14 with dissolve
    n "She holds the bullet up again, and her voice hardens."
    Mariana.c "So believe me, I know that fire in your chest. That voice telling you somebody has to pay for what they did. I know it too well."
    Mariana.c "I held one of these once. Just like you. I loaded it. I was ready."
    Mariana.c "But there's a line, [Zoey.c]. Once you cross it, you don't come back. You are never the same girl again."

    scene h185a15 with dissolve
    n "She opens her hands, and the anger melts into something softer."
    Mariana.c "I see you every day, mija. I hear your keyboard clicking late at night..."
    Mariana.c "Then next morning, you drag yourself to work looking like you didn't sleep at all."
    Mariana.c "You don't have to pretend everything is okay with me, cariño."

    scene h185a16 with dissolve
    Mariana.c "So, what will you do, [Zoey.c]? Keep going like this and get yourself killed, or let me help you do this right?"
    n "[Mariana.c] holds out her hand, palm up, waiting for [Zoey.c] to make the right call."
    Mariana.c "Your call, mija."
    n "[Zoey.c] hesitates for a moment, then hands over the gun."
    Zoey.c "FINE, Mom. Take it. I get it, guns are dangerous..."

    scene h185a17 with dissolve
    Zoey.c "And just so we're clear, I wasn't actually planning on shooting anybody."
    Zoey.c "Look, [Mariana.c], I know you're trying to help. Just... let me handle this."

    scene h185a18 with dissolve
    Zoey.c "The club's opening soon. I should get going."
    Zoey.c "And, please... don't tell Mom about any of this. She'll freak."
    Zoey.c "I'll be back tonight, probably pretty late. So don't wait up, okay?"
    Zoey.c "See you later, [Mariana.c]."
    n "[Zoey.c] gives [Mariana.c] a quick, almost reassuring smile before heading for the door. [Mariana.c] watches her go, unable to shake the worry written all over her face."
    Mariana.tc "\"Just let me handle this.\" Ay, Dios mío... I used to say the exact same thing."
    Mariana.tc "And I know where that road leads."

    call screen transition_screen(_("THAT NIGHT. DOWNTOWN.")) with dissolve
    scene h186 with dissolve
    n "Night falls over downtown. Neon flickers to life above the bars and restaurants, and the streets fill with music, laughter, and car horns."
    n "[Zoey.c] cuts through all of it in her new dress, heading for the back of a squat building under a pink sign so crude she refuses to read it out loud."
    Zoey.tc "I can't believe I have to walk into a club called [Pedro.c]'s PP Pumper. God help me."
    Zoey.tc "Okay, deep breath. You're the new dancer. Get inside, find Mr. Boner, and figure out what he knows. No need to overthink it."
    scene h187 with dissolve
    n "The back door is guarded by a mountain in a black suit. Arms folded. Sunglasses on, at night. An earpiece curling into one ear. He looks like he's been waiting all night for someone to give him an excuse."
    Zoey.tc "Alright, [Zoey.c]. Smile, look confident, and for God's sake, act like you've done this before."
    n "[Zoey.c] takes a steady breath, squares her shoulders, and makes her way toward the door without breaking stride."
    scene h188 with dissolve
    Zoey.c "Hey! Hi. I'm here about the... dancer gig. I'm the new girl."
    Zoey.c "So, uh... do I just head inside, or...?"
    Zoey.tc "And there goes my first impression."
    scene h189 with dissolve
    n "The bouncer doesn't move. Not a twitch. His face could be carved from granite."
    Security "Name's not on the list."
    Zoey.c "You didn't even ask my name."
    Security "Don't need to. It's not on the list."
    scene h190choice with dissolve
    Zoey.tc "Okay, Mr. Sunglasses. How the hell am I supposed to get past you?"
    menu:
        "Flash the goods.":
            scene h191flash1 with dissolve
            Zoey.tc "I can't believe I'm doing this, but I have to get inside."
            n "[Zoey.c] grips the laces on either side of her chest and gives them a hesitant tug outward. The fabric parts just enough to expose her nipples. She shifts uncomfortably, suddenly very aware of how exposed she is standing out in the open."
            Zoey.c "Please. I really need to get inside."
            scene h191flash2 with dissolve
            n "The bouncer raises both palms. His face doesn't move a millimeter."
            Security "I can't let you in, ma'am. Only dancers approved by Mr. [Pedro.last_name] are allowed inside."
            Security "Nothing personal. Just doing my job."
        "Get a little handsy.":
            scene h191touch1 with dissolve
            Zoey.tc "I can't believe I'm doing this, but I have to get inside."
            n "[Zoey.c] takes the bouncer's large hand in both of hers and gently guides it against her breast. She gives him her best pleading look, hoping he'll take the hint."
            Zoey.c "Come on. A big, strong man like you could make one teeny-tiny exception, couldn't he?"
            scene h191touch2 with dissolve
            n "She presses his palm firmly against her chest and waits for the magic to happen."
            Zoey.c "Come on... I promise I won't cause any trouble."
            call zvid76 from _call_zvid76
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h191flash2 with dissolve
            n "The bouncer removes his hand with the calm patience of a man lifting a cat off the kitchen counter, then raises both palms."
            Security "I can't let you in, ma'am. Only dancers approved by Mr. [Pedro.last_name] are allowed inside."
            Security "Nothing personal. Just doing my job."

        "Play the sob story.":
            scene h191talk1 with dissolve
            Zoey.c "Can't you just... make an exception?"
            Zoey.c "I'm kind of desperate here. Rent doesn't pay itself, you know?"
            scene h191flash2 with dissolve
            Security "I understand, ma'am, but I can't let you in. Only dancers approved by Mr. [Pedro.last_name] are allowed inside."
            Security "Nothing personal. Just doing my job."

    scene h191flash3 with dissolve
    n "[Zoey.c] stands with both hands on her hips, thinking about Plan B. Because Plan A had worked out so brilliantly."
    Zoey.tc "Should've kept the gun. Turns out, being polite isn't getting me very far."
    Zoey.tc "Okay, Plan B. Wait for Mr. Boner to come out, catch him alone, and try not to screw up this time."
    scene h192 with dissolve
    play sound "audio/sfx/heels2.ogg"
    n "The rhythmic click of high heels echoes through the alley as a woman emerges beneath the neon lights. She walks with an easy, almost hypnotic confidence."
    stop sound fadeout 2.0
    scene h193 with dissolve
    n "[Mariana.c] steps out of the shadows, her silhouette cutting through the dimly lit alley as she approaches without a hint of hesitation."
    n "She's poured into a dark pink dress cut so daringly that it leaves very little to the imagination, finished off with sheer stockings and a pair of killer heels."

    scene h194 with dissolve
    n "Her hair is swept up in a dark, glossy style [Zoey.c]'s never seen before, and a pair of sleek glasses rests on her nose. She looks like a movie star. A dangerous one."
    n "[Zoey.c] blinks, taking a moment to process what she's seeing."
    Zoey.tc "Holy... [Mariana.c]?"

    scene h195 with dissolve
    n "[Mariana.c] approaches the bouncer, gently cups his cheek, and leans closer to whisper in his ear."
    Mariana.c "Hello, handsome. Do me a favor and tell Mr. [Pedro.last_name] that Mommy Milkers is here to see him."
    Mariana.c "I'm sure he'll be happy to hear that."
    n "[Mariana.c] glances over her shoulder at [Zoey.c], then turns back to the bouncer."
    Mariana.c "Oh, and the girl behind me? She's with me."

    scene h196 with dissolve
    n "The bouncer immediately steps aside, his previously unreadable expression giving way to a polite smile."
    Security "Of course, ma'am. Please, come right in. Mr. [Pedro.last_name] will be delighted to see you."
    n "[Zoey.c] freezes, staring at [Mariana.c] with wide eyes, completely lost for words."
    Zoey.tc "...Mommy WHAT, now?"
    scene h197 with dissolve
    n "[Mariana.c] reaches for the door handle, then glances back over her shoulder at [Zoey.c]."
    Mariana.c "Well? Are you coming, mija?"
    Zoey.c "Yeah, yeah. I'm coming. And we are SO talking about that nickname later."
    scene h198 with dissolve
    n "As they step inside, [Mariana.c] spots the bartender and greets him with a cheerful wave and a warm smile."
    n "[Zoey.c] glances around the club, taking in every questionable detail. Somehow, the place is even worse than she'd imagined."
    scene h199 with dissolve
    n "They haven't taken ten steps before a red-faced, middle-aged man stumbles off his barstool and drops to his knees right in front of [Mariana.c]."
    Customer.c "MOMMY! You're back! Please tell me you've got some milk for me!"
    n "The man clasps his hands together, shamelessly begging [Mariana.c] to squirt her milk all over his face. Meanwhile, [Zoey.c] stands frozen beside her, staring at the spectacle with wide eyes, still trying to figure out what the hell is going on."

    scene h200 with dissolve
    Mariana.c "Ay, no, no, no, cariño. Mommy's retired."
    Mariana.c "The milk bar is closed. Permanently. Now go home to your wife."
    Customer.c "But she doesn't understand me like you do!"
    Zoey.c "{i}(whispering){/i} [Mariana.c]... What the hell is going on right now?"
    Mariana.c "{i}(whispering){/i} He was a regular. A very... loyal one."    
    scene h201 with dissolve
    n "Two security guards grab the man by the ankles and drag him toward the exit. He kicks and squirms the whole way, reaching back for [Mariana.c] like a toddler being hauled out of a toy store."
    Customer.c "MOMMYYYYY!"
    Zoey.c "I have... so many questions."

    scene h202 with dissolve
    n "A sharply dressed man with neatly styled hair and dark glasses steps up to greet them with a smile."
    Bodyguard.c "Mommy Milkers. In the flesh. The boss is gonna lose his mind."
    Bodyguard.c "And you brought a friend. Welcome, ladies. Mr. [Pedro.last_name] will see you shortly."
    Bodyguard.c "Until then, drinks are on the house. Anything you want."
    scene h203 with dissolve
    Mariana.c "You heard the man. Free drinks."
    Mariana.c "Come, mija. Let's sit."
    scene h204 with dissolve
    Zoey.c "{i}(whispering){/i} Is drinking really a good idea right now? We're kind of on a mission here."
    Mariana.c "Trust me, mija. In a place like this, walk around without a drink and everybody thinks you're an undercover cop."
    scene h205 with dissolve
    n "[Mariana.c] takes a seat at the bar and signals the bartender over."
    Mariana.c "Two Sunset Sins, por favor. Extra cherries."
    scene h206 with dissolve
    n "Two tall glasses land in front of them, glowing orange like liquid sunsets, each topped with a plump cherry speared on a cocktail pick."
    scene h207 with dissolve
    Mariana.c "Remember where we are, mija. In a place like this, everybody is selling something. Smiles. Drinks. Dances. Secrets."
    Mariana.c "So we smile. We sip. We keep our eyes open. We want only one thing tonight: your football man."
    scene h208 with dissolve
    n "She brings the cherry to her lips, tugs it off the toothpick with her teeth, and scans the room through narrowed eyes, like a hawk choosing its dinner."
    n "Out on the street, every other club had a line curling around the corner. In here, half the stools sit empty, and the dancers outnumber the wallets."
    Mariana.c "Hm. Quiet tonight. Where I used to work, at this hour you had to fight a grandpa for a stool."
    Mariana.c "And the grandpa usually won."
    scene h209 with dissolve
    n "[Zoey.c] eyes her own glass. It eyes her back. Neither seems particularly convinced about this arrangement."
    Zoey.tc "Okay, here goes nothing. Please don't let this taste as bad as this place looks."
    scene h210 with dissolve
    n "One sip. That's all it takes for [Zoey.c] to realize she's made a terrible mistake."
    scene h211 with dissolve
    n "The cocktail hits her throat like a chemical weapon. [Zoey.c] doubles over, coughing like her body is desperately trying to spit the entire drink back out."
    Zoey.c "{i}(coughing){/i} Oh my God! That's not a drink! That's straight-up paint thinner with a cherry on top!"
    Mariana.c "{i}(laughing){/i} Sí. That's what the cherry's for."
    scene h212 with dissolve
    n "[Mariana.c] sets down her glass, rises from her stool, and heads toward the back of the club."
    Mariana.c "Come on, mija. Let's meet the big boss."

    scene h213 with dissolve
    n "On the main stage, a dancer climbs the pole, locks her legs around it, and hangs upside down in a graceful spin. Every movement seems designed to loosen a few wallets."
    Zoey.tc "Ah, yes. A real temple of culture and class."

    scene h214 with dissolve
    n "A nearby booth offers a rather enthusiastic demonstration of what passes for entertainment here. [Zoey.c] quickly turns her head the other way. She's seen enough."
    Zoey.tc "I guess the definition of 'entertainment' is pretty flexible around here."

    scene h215 with dissolve
    n "Beyond the main floor, the club changes. The corridors are dimmer, the music more distant, and security seems to be everywhere."
    Zoey.c "{i}(whispering){/i} [Mariana.c]... what kind of place IS this?"
    Mariana.c "{i}(whispering){/i} The kind where you don't ask that question out loud, mija."

    scene h216 with dissolve
    n "Dim blue light fills the room, broken by faint purple glows along the walls. A haze of cigar smoke lingers beneath the ceiling, while the stale smell of liquor hangs thick in the air. For all its expensive touches, the place is just like its owner: flashy on the surface, rotten underneath."
    Mariana.c "Hola, Mr. [Pedro.last_name]."

    scene h217 with dissolve
    n "Behind an enormous desk, [Pedro.c] rises with his arms spread wide. Expensive suit. No tie. One shirt button undone. And sunglasses. Indoors. At night."
    Pedro.c "Mommy Milkers! The legend finally walks into MY house!"
    Pedro.c "Come in, come in! Look at you! You make the whole room brighter. And bigger. Mostly bigger."

    scene h218 with dissolve
    n "He takes [Mariana.c]'s hand and slowly brings it to his lips, holding the kiss far longer than any gentleman should."

    scene h219a with dissolve
    n "His lips remain against her hand as he looks up at her, maintaining eye contact with a smug, lingering smile."

    scene h220 with dissolve
    Mariana.c "Mr. [Pedro.last_name], this is my friend [Zoey.c]. We both want to work here, especially with your VIP clients."
    scene h221 with dissolve
    n "[Pedro.c] turns to [Zoey.c], strokes his chin, and lets his gaze sink straight down to her chest. It settles in like it's planning to stay for the weekend."
    Pedro.c "My, my... What do we have here? Those are quite some assets you've got there."
    Pedro.c "Problem is, chica, I'm not exactly short on assets. I've got girls lined up from here to the parking lot, and every one of them thinks she's the next big thing."
    Pedro.c "So let's see if those puppies are worth the trouble first, eh?"
    n "He chuckles at his own line like it's the best thing he's heard all week."
    Zoey.tc "Don't punch him. Don't punch him. DON'T PUNCH HIM..."
    scene h222 with dissolve
    n "[Zoey.c] opens her eyes, raises both middle fingers, and slowly guides them up to frame her own face."
    Zoey.c "Eyes are up here, Mr. [Pedro.last_name]. Right between the fingers. Hard to miss."
    Zoey.c "Now, about that VIP pass?"
    scene h223 with dissolve
    n "[Pedro.c] throws back his head and laughs, then slings an arm around her shoulders like they're old drinking buddies."
    Pedro.c "Well, well... Aren't you a feisty one? I like that."
    Pedro.c "Pretty face, smart mouth... I can already tell you're going to be trouble. Heh."
    Pedro.c "Come, come. Sit down, ladies. Make yourselves comfortable."


    scene h224 with dissolve
    n "[Zoey.c] and [Mariana.c] settle onto the leather couch across from his desk. [Mariana.c] crosses her legs, slow and unbothered, as if this were her office and [Pedro.c] the one asking for a job."
    Mariana.c "[Pedro.c], cariño. You know what happened at my old club."
    Mariana.c "Every night, a line out the door. Men forget their own anniversaries, but they never forget my schedule."
    Mariana.c "You saw that poor man at the bar. He's just one of them, mijo. There are many, many more."
    Mariana.c "Like my abuela used to say: open a bakery, and you never need to look for hungry people."
    Mariana.c "Give us the VIP room, and in one week, you'll be turning people away at the door."

    scene h225 with dissolve
    n "[Pedro.c] drops back into his leather chair. The grin stays, but his voice cools a few degrees."
    Pedro.c "Ahh, the VIP room. Everybody wants the VIP room."
    Pedro.c "Mommy, you know I adore you. And your friend here, with the fingers... a little angry, but very pretty. You're both beautiful women. Nobody's arguing."
    Pedro.c "But upstairs is full, mi amor. Every pole is taken. I'm not hiring."
    scene h226 with dissolve
    n "[Mariana.c] cups both breasts, her face suddenly serious, like she's laying all her cards on the table. Which, in a way, she is."
    Mariana.c "Full? Ay, [Pedro.c]. Look at me. Really look."
    Mariana.c "You're telling me you have no room for these?"
    Mariana.c "Everybody has room, cariño. You only have to want it enough."
    scene h227 with dissolve
    n "[Pedro.c] pours himself a whiskey, slow and deliberate, without once taking his eyes off her chest. Beside the bottle, two gold cards gleam on the desk. VIP passes."
    Pedro.c "Mmm. Now THAT is a good argument. You should've opened with that."
    Pedro.c "Okay. Maybe I can make a little room. Maybe. But I don't just hand these out, you understand? Every girl in this city wants one of my cards."
    Pedro.c "And every girl in this city wants a little time with [Pedro.c], too. I'm a very busy man. Very in demand."
    Pedro.c "So if I give you something special... it's only fair you give me something special back. Personally."
    n "He grins and takes a slow sip, clearly enjoying himself far more than anyone else in the room."
    Zoey.tc "Did he just throw himself into the deal? Like a bonus prize nobody asked for?"
    scene h228 with dissolve
    n "He picks up one of the cards, rises, and wanders over to the window overlooking the club floor, swirling his glass."
    Pedro.c "You see, my VIP room is not for amateurs. The men upstairs are important men. Rich. Powerful. Married, mostly."
    Pedro.c "Their wives think they're working late. And in a way, they are."
    Pedro.c "Men who don't like to be disappointed. And when they're disappointed, chica... I'm disappointed."
    Pedro.c "And I'm a very sensitive man."
    scene h229 with dissolve
    n "[Zoey.c] sits stiffly on the couch, listening. She already doesn't like where this is going."
    Pedro.c "So before I hand out my precious little cards, I need to know you can handle the job. That you have the... skills."
    scene h230 with dissolve
    n "[Pedro.c] crouches beside [Zoey.c] and dangles the gold card in front of her face like a treat in front of a puppy."
    Pedro.c "So tell me, chica. How badly do you want to work here?"
    Pedro.c "Everybody walks through that door saying they're hungry for it. Then the lights go down, and half of them start crying for their mamá."
    Pedro.c "I don't need words. I need to see it. Show me how much you want this card."
    n "[Zoey.c] understands exactly what he means. Whatever disgust she already felt for this man instantly multiplies by about fifty."
    Zoey.tc "And there it is. There's always a price."
    scene h230choice1 with dissolve
    Harmony.c "[Zoey.short_name], did you see how empty that first floor was? Half the stools had nobody on them."
    Harmony.c "A club that dead doesn't have a VIP room so full it can't fit two more girls. He's bluffing."
    Harmony.c "We don't owe this creep anything. We can just get up, walk out, and find another way to [Charles.full_name]."
    scene h230choice2 with dissolve
    Calysta.c "Oh, please. Walk out, and then what, bubblehead? Wait for Mr. Boner to send you a fan letter?"
    Calysta.c "Tick-tock, [Zoey.c]. Every minute you waste on this couch, your precious [Rachel.c] is out there somewhere. Alone."
    Calysta.c "Scared. Cold. Maybe already dead."
    Calysta.c "One little favor, and you're standing in front of [Charles.full_name] within the hour."
    n "She points two fingers down between her legs, smiling sweetly."
    Calysta.c "Everything you need is right here, darling."
    scene h230 with dissolve
    n "[Pedro.c] leans back, swirling his whiskey, in absolutely no rush. The gold card dangles from his fingers like bait on a hook."
    Zoey.tc "Great. Now what do we have here? A disgusting creep, a golden ticket, and [Rachel.c] somewhere in a cold room waiting to be saved."
    menu:
        "Walk out. Call his bluff.":
            scene h230har2 with dissolve
            n "[Zoey.c] gets to her feet. [Mariana.c] rises right beside her, her face cold and serious."
            Zoey.c "You know what? Sounds like you've already got the best girls in the city, the richest clients, and a VIP room bursting at the seams."
            Zoey.c "So I'm sure you won't miss us. Good luck with all that."
            scene h230har3 with dissolve
            n "She turns on her heel and marches toward the door. [Mariana.c] follows without so much as a backward glance."
            Mariana.c "Adiós, [Pedro.c]."
            scene h230har4 with dissolve
            n "The bodyguard steps smoothly into the doorway, becoming a wall between them and the hallway."
            Zoey.c "Seriously? Are you going to move, or should I call the cops?"
            scene h230har5 with dissolve
            n "Behind them, [Pedro.c] bursts out laughing."
            Pedro.c "Ha-ha! Relax, chica. I was only messing with you."
            Pedro.c "Just wanted to see how you'd handle a little pressure. And damn, you didn't even hesitate. I like that."
            Pedro.c "The VIP room is yours. Both of you. Ms. [Mina.last_name] is waiting for you in the VIP room. Welcome to the family."
            n "He holds out the two gold cards. [Zoey.c] snatches them out of his hand before he can change his mind."
            Zoey.tc "What a lovely family. Can't wait to get the hell out of it."

        "Let [Mariana.c] handle him.":
            scene h230mar1 with dissolve 
            n "Before [Zoey.c] can say a word, [Mariana.c] turns her attention back to [Pedro.c], her eyes narrowed with concern but steady."
            Mariana.c "Mr. [Pedro.last_name], let's make one thing very clear."
            Mariana.c "I do what I have to do. You keep your hands off my girl. And we BOTH walk out of here with gold cards. ¿Trato?"
            Pedro.c "{i}(grinning){/i} You got a deal, Mamacita. Nobody touches your little princess."

            scene h230mar2 with dissolve
            n "[Mariana.c] peels the top of her dress aside and covers herself with both hands. Her glasses slide down her nose as she looks [Pedro.c] dead in the eye."
            Mariana.c "You want a preview, [Pedro.c]? Fine. Let's get this over with."
            Pedro.c "{i}(licking his lips){/i} Oh, Mamacita. You're full of surprises."
            call zvid77 from _call_zvid77
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar3 with dissolve
            n "She spreads her hands, letting her breasts hang free, her nipples already tight in the cool air. [Pedro.c] drops into a crouch in front of her, like a man kneeling at an altar."
            Pedro.c "Madre de Dios..."
            scene h230mar4 with dissolve
            n "[Zoey.c] suddenly finds the carpet very, very interesting."
            Zoey.tc "Okay. Eyes down, mouth shut, and pretend this isn't happening."
            Zoey.tc "I owe [Mariana.c] big time for this."
            Zoey.tc "Seriously, I don't know what I'd do without her."
            scene h230mar5 with dissolve
            n "[Pedro.c] latches onto her breast like a starving man at a free buffet, greedy and graceless."
            n "[Mariana.c] keeps one hand resting on her chest, lets out a heavy sigh, and rolls her eyes toward the ceiling, like she's seen this exact movie a hundred times before."
            call zvid78 from _call_zvid78
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar6 with dissolve
            n "A moment later, he freezes, mouth still on her breast, then pulls back blinking. Milk glistens on his lips as a thin white stream leaks from her nipple."
            call zvid78a from _call_zvid78a
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar7 with dissolve
            n "Somewhere along the way, the boredom slips off [Mariana.c]'s face. Her cheeks go pink. Her breath hitches."
            n "She bites down on her lip, hard, as if she could trap the feeling behind her teeth before anyone notices."
            Mariana.tc "Ay, no. Not now, cuerpo. Not with HIM."

            scene h230mar8 with dissolve
            n "[Pedro.c] wastes no time. He turns [Mariana.c] around and swiftly bends her forward, leaving her braced against the armrests of [Zoey.c]'s chair, her face inches from [Zoey.c]'s."
            Zoey.c "HEY! What the hell?!"
            Zoey.c "Do you seriously have to do this HERE? Right in front of me?"

            scene h230mar9 with dissolve
            Mariana.c "{i}(flushed){/i} It's okay, mija. Really."
            Mariana.c "We do what we have to do. Look at me, not at him. Okay?"
            Zoey.c "Look at you? You're half naked and two inches from my face. I'm not looking at ANYONE in this room ever again."

            scene h230mar10 with dissolve
            n "Behind her, [Pedro.c] grabs a big handful of her ass and squeezes, grinning from ear to ear."
            Pedro.c "Look at you, chica. Front row seat. People in this city pay good money for a view like this."
            Zoey.c "Great. Can I get a refund? Or at least a blindfold?"
            scene h230mar11 with dissolve
            n "[Pedro.c] hikes her dress up over her hips, revealing a pair of sheer lace panties, and grins like a man who just hit the jackpot on his very first pull."
            scene h230mar12 with dissolve
            n "The lace hides absolutely nothing. [Pedro.c] lets out a low whistle."
            Pedro.c "Damn, chica. You really don't believe in leaving anything to the imagination, do you?"
            scene h230mar13 with dissolve
            n "He takes a step back just to admire the view, like a man appraising a sports car he's finally been allowed to drive."
            Pedro.c "Mmm. Now THIS is what I call a VIP package."
          
            scene h230mar14 with dissolve
            n "He hooks his thumbs into the waistband and peels her panties down inch by inch, taking his sweet time, until the lace slips past her knees. [Mariana.c] shivers as the cool air hits her bare skin."
            scene h230mar15 with dissolve
            n "Then he grabs her ass with both hands, spreads her wide, and buries his face between her cheeks so deep that he practically disappears."
            call zvid79 from _call_zvid79
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar16 with dissolve
            n "[Mariana.c]'s eyes flutter shut. A soft, shaky moan slips out of her, the kind she definitely didn't plan on giving him. Her fingers dig into the armrests."
            Mariana.c "{i}(gasping){/i} Ay... Dios..."
            Zoey.tc "You know what? Chasing that guy outside suddenly doesn't sound like such a bad idea anymore."
            scene h230mar17 with dissolve
            n "[Pedro.c] finally comes up for air, wipes his mouth on his sleeve, and unzips. He lifts one of her legs and presses the head of his cock against her pussy, rubbing it slowly up and down, savoring the moment."
            Pedro.c "Hope you're ready for me, Mommy..."
            Mariana.c "Sí, cariño..."
            call zvid80 from _call_zvid80
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar18 with dissolve
            n "He shoves into her in one long thrust, all the way to the root. [Mariana.c] gasps. Then he grabs her hips and starts pounding into her, wild and greedy, while her fingers clamp down on the armrests on either side of [Zoey.c]."
            call zvid81 from _call_zvid81
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar19 with dissolve
            n "He finds a rhythm, and the chair starts to creak along with it. [Mariana.c]'s lips part, her expression worried and flushed all at once."

            scene h230mar19_ani with dissolve
            n "The pace turns rough and steady. [Mariana.c] winces, then melts into it, as if he's reaching somewhere deeper than she expected."
            call zvid82 from _call_zvid82
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar20 with dissolve
            Zoey.c "{i}(staring at the ceiling){/i} Hey, [Pedro.c]. Quick question."
            Zoey.c "Can you just cum already? This was supposed to be a preview, NOT a full-time fucking session."
            Pedro.c "{i}(panting){/i} You can't rush perfection, chica."
            Pedro.c "I have responsibilities to my customers."
            Pedro.c "A satisfied customer is... ahh... a returning customer, chica."
            scene h230mar21 with dissolve
            n "[Pedro.c] grunts with every thrust, sweat beading under the rims of his sunglasses."
            Pedro.c "You watching, chica? Take notes! This is how a professional does it!"
            Zoey.c "Oh, I'm taking notes. Mostly on which of my remaining brain cells I'm willing to sacrifice to erase the last ten minutes."
            n "He grabs her hips tighter and drives himself deeper into her pussy, every thrust harder than the last."
            call zvid83 from _call_zvid83
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar22 with dissolve
            n "Now he's buried all the way to the root, slamming in and out of her, his hips slapping against her ass. [Mariana.c] grips the armrests until her knuckles turn white."
            call zvid84 from _call_zvid84
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar23 with dissolve
            n "With a sharp groan, [Pedro.c] shoves in one last time and starts to cum, hips twitching as he fills her up."
            scene h230mar24 with dissolve
            n "His face goes slack with bliss. His eyes flutter shut. For a moment, he looks like a man who has just seen God."

            scene h230mar25 with dissolve
            n "[Mariana.c] sinks down onto the floor, her back resting against [Zoey.c]'s knees, catching her breath."
            Mariana.c "{i}(panting){/i} There. You got your preview. Now give us the cards, [Pedro.c]."
            scene h230mar26 with dissolve
            n "But [Pedro.c] kneels in front of her, takes hold of her knees, and grins."
            Pedro.c "Easy, mi amor. The best part is still coming."
            Mariana.c "Ay, Dios mío... what are you planning now?"

            scene h230mar27 with dissolve
            n "He spreads her knees apart and admires the mess he's made, like an artist admiring his own painting."
            Pedro.c "You see that, chica? That's what I call art."
            Zoey.c "You've outdone yourself, Picasso. Now, about those VIP cards..."
            Pedro.c "Patience, chica. Every good show needs a little spark before the fireworks."
            Zoey.c "Are you fucking kidding me?"

            scene h230mar28 with dissolve
            Pedro.c "One more, Mamacita?"
            Mariana.c "One more. Then you give us those cards, and we're done."
            call zvid85 from _call_zvid85
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar29 with dissolve
            n "He slides back into her without missing a beat, burying himself deep and settling into a slow, grinding rhythm. [Mariana.c] gasps, her body already answering him."
            call zvid86 from _call_zvid86
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar30 with dissolve
            n "[Mariana.c]'s head rolls back between [Zoey.c]'s knees, her lips parting as a breathless gasp escapes her."
            call zvid87 from _call_zvid87
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar31 with dissolve
            n "[Zoey.c] looks down at her friend's upside-down face in her lap, then up at the ceiling, then down again, both hands spread in helpless disbelief."
            Pedro.c "Don't look so jealous, chica. There's enough of me to go around."
            Zoey.c "Thanks, but I'd rather keep all your body parts away from mine."

            scene h230mar32 with dissolve
            n "[Pedro.c] hoists [Mariana.c]'s legs into the air and keeps going. Then an idea lights up his face, and he turns it on [Zoey.c]."
            Pedro.c "Hey, chica! Don't just sit there looking pretty. Grab her legs and hold 'em up for me."
            Pedro.c "Teamwork, eh? I'll even put it on your résumé."
            Zoey.c "Are you out of your goddamn mind?! I'm not your assistant!"

            scene h230mar33 with dissolve
            Mariana.c "{i}(breathless){/i} It's okay, mija... just do it... the faster he's done, the faster we leave..."
            n "[Pedro.c] drives into her without pause, each thrust stealing the air from [Mariana.c]'s lungs before she can catch it again."
            call zvid88 from _call_zvid88
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230mar35 with dissolve
            n "With a groan of pure misery, [Zoey.c] reaches down and holds [Mariana.c]'s legs, turning her head as far away as it will go and squeezing her eyes shut."
            Zoey.tc "I can't believe I'm actually doing this."
            Zoey.tc "Five seconds ago, I thought I'd reached my lowest point. Somehow, I've managed to dig deeper."

            scene h230mar34 with dissolve
            n "[Pedro.c] drives all the way in, burying himself in the slick, pulsing heat of her as another climax begins to take hold."
            n "[Mariana.c] cries out, her body tightening and trembling around him with every powerful pulse."
            call zvid89 from _call_zvid89
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene h230mar36 with dissolve
            n "[Pedro.c] grips her hips as he reaches the edge once more, his release spilling over like a breached dam, flowing down from her in thick, glistening streams."
            #call zvid90 from _call_zvid90
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h230mar37 with dissolve
            n "With one last, long groan, he empties himself into her, hips shuddering until there's nothing left. Then he finally pulls out and wobbles back a step, completely spent."
            Zoey.tc "Oh, THANK FUCKING GOD. It's finally over."
            scene h230mar38 with dissolve
            n "[Zoey.c] releases [Mariana.c]'s legs and springs to her feet, clearly done with all this nonsense."
            Zoey.c "OKAY! SHOW'S OVER! I'm taking those VIP cards, and we're moving on to the VIP room!"
            scene h230mar39 with dissolve
            n "[Zoey.c] stomps over to the desk and sweeps up both gold cards before [Pedro.c] can even catch his breath."
            Pedro.c "Easy, easy, chica! You're clutching those like they're golden tickets to paradise. Heh!"
            Zoey.c "Bye, [Pedro.c]! Don't be a stranger... Actually, do."
        "Offer him your knee. Nothing else.":
            scene h230z1 with dissolve
            n "[Zoey.c] reaches out and plucks the gold card right out of [Pedro.c]'s fingers. Her eyes are shut and her jaw is tight, like someone about to rip off a very large bandage."
            Mariana.c "Mija, wait, let me..."
            Zoey.c "No. I've got this."
            Zoey.c "Fine, [Pedro.c]. One time. ONE. And I set the rules."
            Zoey.c "You break any of them, we're done here. We'll just head to the next club."
            Pedro.c "Rules? Chica, [Pedro.c] has broken every rule in this city."
            Pedro.c "But for you, chica? Anything. Lo que sea."
            Zoey.c "SHUT UP. Just drop your pants."
            Zoey.tc "I MISS MY GUN!"
            scene h230z2 with dissolve
            n "[Pedro.c] doesn't need to be told twice. His pants hit the floor before she even finishes the sentence, and he waddles over, holding himself proudly in one hand like a man presenting an award. [Zoey.c] snaps her head to the side."
            Pedro.c "Don't be shy, chica. Say hello to Little [Pedro.c]."
            Pedro.c "...Well. Not so little. Everybody says so."
            Zoey.c "{i}(not looking){/i} Wow. Congratulations. Should I get you a medal, or should I just call animal control?"
            call zvid91 from _call_zvid91
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230z3 with dissolve
            n "He reaches for her, clearly expecting the whole buffet. She just crosses one leg tightly over the other and points both hands toward the tiny gap behind her knee, like a flight attendant demonstrating the emergency exits." 
            Zoey.c "Nope. No hands. No mouth. Nothing goes anywhere near anything."
            Zoey.c "Just put it between my knees and get it over with. I don't have all night."
            Pedro.c "A knee job? Ay, chica, you're breaking my heart. But a little disappointment is better than no dessert."

            call zvid92 from _call_zvid92
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230z5 with dissolve
            n "Completely unbothered by the downgrade, [Pedro.c] slides his cock into the crook of her knee and starts thrusting like it's the presidential suite."
            Zoey.tc "[Calysta.c] was right about one thing... I need to find [Rachel.c], and the fastest way is to please Mr. Chica here."
            call zvid93 from _call_zvid93
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230z4 with dissolve
            n "He goes at it with the enthusiasm of a man who has never once been told no and has no intention of starting now."
            Pedro.c "{i}(panting){/i} Ay, chica... so soft... so tight... Who knew a knee had so much to give?"
            Zoey.tc "Could you do this quietly? This is awkward enough without the director's commentary."
            scene h230z6 with dissolve
            Pedro.c "A little help, chica, eh? Use those pretty hands. [Pedro.c] is a team player."
            n "With a long-suffering sigh, [Zoey.c] offers him exactly two fingers, index crossed over middle: the absolute bare minimum a person can contribute and still technically call it helping."
            n "[Pedro.c] grabs her thighs for leverage and keeps going like she just handed him the keys to the city."
            Zoey.c "Two fingers. That's the whole team. Don't get greedy."
            Zoey.tc "Two fingers. I'm already planning their funeral."
            call zvid95 from _call_zvid95
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230z7 with dissolve
            Zoey.c "{i}(not looking){/i} [Pedro.c]. Buddy. Are you going to finish anytime this century? I have a life. Allegedly."
            Pedro.c "Chica, please! You don't rush a fine wine! And [Pedro.c] is like a fine wine!"
            Zoey.c "Yeah. Old, sour, and gives everybody a headache."
            scene h230z8 with vpunch
            n "And then he bucks, groans, and goes off like a shaken soda bottle."
            n "It sprays across her thigh, the hem of her dress, and the back of her hand."
            n "Warm, sticky, and somehow absolutely everywhere. [Pedro.c] keeps twitching, eyes rolled back, like a man watching fireworks only he can see."
            Zoey.c "WHAT THE HELL?! YOU COULDN'T WARN ME BEFORE THAT?!"
            #call zvid96 from _call_zvid96
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h230z9 with dissolve
            n "[Calysta.c] shimmers into existence behind him, draping her arms around his shoulders like he's her favorite new pet. [Zoey.c] keeps her eyes screwed shut."
            Calysta.c "Oh, look at him. Look at his little face."
            Calysta.c "Isn't he precious, darling?"
            Zoey.c "PRECIOUS? Are we looking at the same person?"
            scene h230z10 with dissolve
            n "And the second wave follows, stronger than the first and twice as messy."
            Zoey.c "IS THERE NO OFF SWITCH?! OR CAN YOU AT LEAST AIM THAT THING SOMEWHERE ELSE?!"
            Pedro.c "{i}(blissful){/i} There is no off switch, chica. There is only [Pedro.c]."
            Zoey.c "What? Never mind. Just finish already!"
            scene h230z11 with dissolve
            n "[Zoey.c] stares down at her hand. It's a disaster zone."
            Calysta.c "Go on, my pet. Have a little taste. You know you're curious."
            Calysta.c "You've had worse for breakfast."
            Zoey.c "Taste it? I'm going to cut this hand off, put it in a box, and bury it somewhere in the desert."
            Harmony.c "I'll help you dig."
            scene h230z12 with dissolve
            Zoey.c "OKAY! THAT'S IT! SHOW'S OVER!"
            Zoey.c "I'm taking those VIP cards, and we're moving on to the VIP room!"
            n "She wipes her hand on his leather couch. Twice. Then a third time, hoping to scrub the memory away along with the mess."
            scene h230mar39 with dissolve
            n "[Zoey.c] stomps over to the desk and snatches the second gold card before [Pedro.c] can even catch his breath."
            Pedro.c "Easy, easy, chica! You're clutching those like they're golden tickets to paradise. Heh!"
            Zoey.c "Bye, [Pedro.c]! Don't be a stranger... Actually, do."
        "Give him a hand. Literally.":
            scene h230z1 with dissolve
            n "[Zoey.c] reaches out and plucks the gold card right out of [Pedro.c]'s fingers. Her eyes are shut and her jaw is tight, like someone about to rip off a very large bandage."
            Mariana.c "Mija, wait, let me..."
            Zoey.c "No. I've got this."
            Zoey.c "Fine, [Pedro.c]. One time. ONE. And I set the rules."
            Zoey.c "You break any of them, we're done here. We'll just head to the next club."
            Pedro.c "Rules? Chica, [Pedro.c] has broken every rule in this city."
            Pedro.c "But for you, chica? Anything. Lo que sea."
            Zoey.c "SHUT UP. Just drop your pants."
            Zoey.tc "I MISS MY GUN!"
            scene h230z2 with dissolve
            n "[Pedro.c] doesn't need to be told twice. His pants hit the floor before she even finishes the sentence, and he waddles over, holding himself proudly in one hand like a man presenting an award. [Zoey.c] snaps her head to the side."
            Pedro.c "Don't be shy, chica. Say hello to Little [Pedro.c]."
            Pedro.c "...Well. Not so little. Everybody says so."
            Zoey.c "{i}(not looking){/i} Wow. Congratulations. Should I get you a medal, or should I just call animal control?"
            call zvid91 from _call_zvid91a
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230zj1 with dissolve
            n "[Zoey.c] takes a deep breath, reaches out, and wraps her hand around him with all the warmth of someone grabbing a slimy doorknob."
            Zoey.c "Just my hand. That's it. You so much as breathe in a direction I don't like, and I break it off."
            Pedro.c "{i}(grinning){/i} Feisty chica! My favorite!"
            call zvid98 from _call_zvid98
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230zj1a with dissolve
            n "[Zoey.c] glares at him while she works, like she's trying to kill him with her eyes. Behind her, [Calysta.c] leans over her shoulder, eyes glowing, one breast spilling out of her top."
            Calysta.c "Look at you, darling. You're a natural."
            Calysta.c "But you could be so much faster. Show him a little skin and he'll be done before you can count to ten. Efficiency, my dear. You love efficiency."
            Zoey.tc "God, I hate that she's right... Mr. Chica here is taking his sweet damn time. At this rate, [Rachel.c] will find herself before we're done."
            scene h230zj2 with dissolve
            n "[Zoey.c] hesitates, then uses her free hand to pull the left side of her dress aside, giving him just enough of a peek. She does it with the enthusiasm of someone defusing a bomb with a butter knife."
            Zoey.c "So? You've seen enough. Think you're ready to finish?"
            Pedro.c "Tranquila, chica. [Pedro.c] needs a little more time."
            Zoey.c "No, [Pedro.c]. [Pedro.c] doesn't need more time. [Pedro.c] needs to finish. Right now. Because [Zoey.c] is about two seconds away from losing her fucking mind."
            call zvid99 from _call_zvid99
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230zj3 with dissolve
            n "[Pedro.c] moans like a dying walrus. So she tugs down the other side too and picks up the pace."
            Zoey.c "Okay... whatever that was, I assume you're ready."
            Pedro.c "Oh, yes... that's the way, chica. Keep going... Don't stop!"
            call zvid100 from _call_zvid100
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230zj4_ani with dissolve
            n "He starts thrusting into her fist like a man possessed. [Zoey.c] increases the tempo, silently praying this nightmare has a finish line."
            Pedro.c "Don't slow down now, chica! [Pedro.c] is approaching the finish line!"
            Zoey.c "Would you mind getting there sometime this century? My arm's killing me."
            call zvid101 from _call_zvid101
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h230zj5 with dissolve
            n "It works. A little too well. He finishes all over her chest, a sticky streak landing just below her collarbone."
            Zoey.c "UGH... disgusting. Okay, are we done here? Great. Pleasure doing business with—"
            scene h230zj6 with dissolve
            n "He suddenly lets out one final, forceful spurt. [Zoey.c] throws up her free hand to shield her face, but she's too late. It hits her right in the eye. Behind her, [Calysta.c] bursts into delighted applause."

            scene h230zj7 with dissolve
            Zoey.c "AAAH! MY EYE! You ASSHOLE!"
            Pedro.c "Oops... my bad, chica. Didn't mean to hit your eye."
            scene h230zj7a with dissolve
            n "[Zoey.c] is just about to yell at him when another stream comes flying straight toward her face."
            Zoey.c "ARE YOU KIDDING ME?!"
            scene h230zj8 with dissolve
            n "[Zoey.c] shoots to her feet, dripping, half-blind, and absolutely murderous."
            Zoey.c "We're DONE. You hear me? DONE!"
            Pedro.c "Relajito, chica. You passed the test. [Pedro.c] is very satisfied."
            Pedro.c "Go ahead, take the cards. You've earned them."

            scene h230mar39 with dissolve
            n "[Zoey.c] stomps over to the desk and snatches the second gold card before [Pedro.c] can even catch his breath."
            Pedro.c "Easy, easy, chica! You're clutching those like they're golden tickets to paradise. Heh!"
            Zoey.c "Bye, [Pedro.c]! Don't be a stranger... Actually, do."
    scene h231 with dissolve
    n "Gold cards in hand, [Zoey.c] and [Mariana.c] walk down a narrow hallway toward the VIP club entrance. Their footsteps echo down the corridor, sharp little clicks against the silence."
    Mariana.c "Come on, mija. Let's find this football man of yours."
    Zoey.tc "VIP. Very Important Perverts."
    Zoey.c "Yep. Let's go."

    scene h232 with dissolve
    n "The VIP lounge is another planet. Private booths line the walls behind velvet curtains, each one bathed in pink and blue light. Crystal glasses clink. Somewhere, someone laughs a little too loudly."
    n "Everything up here costs more than [Zoey.c]'s entire life."
    Mariana.c "{i}(whispering){/i} So this is where [Pedro.c] spends all his money."
    Zoey.tc "Normal people go to school, study, get jobs, and do normal things. Meanwhile, my next mission is to find the football man, a.k.a. the Walking Boner, steal his wallet, and hope there's something inside that leads us to the missing girl I love."
    Zoey.tc "And considering my dad's busy investigating UFO sightings, maybe crazy really does run in the family."
    scene h233 with dissolve
    n "A woman steps out of the glow to meet them, a clipboard tucked under one arm, her outfit leaving almost nothing to the imagination. Every hair is in place. Every step is measured."
    n "She looks at them the way a jeweler looks at stones she hasn't decided to buy."
    Mina.c "You must be [Pedro.last_name]'s new girls. I'm [Mina.c], and I'm in charge here."
    Mina.c "Welcome to the VIP lounge. Rule number one: customer satisfaction comes first. Whatever they want, you deliver. No hesitation. No questions."
    Mina.c "Disappoint a customer, and you'll be cleaning toilets. And you can forget about ever setting foot in this room again. Understood?"
    Mariana.c "Loud and clear, querida."
    scene h234 with dissolve
    Mina.c "Our guests include politicians, celebrities, and CEOs of multibillion-dollar companies."
    Mina.c "Discretion is our business. What happens in this lounge stays in this lounge. You hear nothing, you ask nothing."
    Mina.c "The moment you step outside, you'll forget this room even exists."
    Mina.c "Every customer is different, and each has their own needs. Your job is to fulfill them. Now, I don't like what either of you is wearing. Too many clothes make the customers unhappy."
    Mina.c "Now, follow me. Quickly. Time in this room is billed by the minute."
    scene h235 with dissolve
    n "She leads them into a changing room that glitters like the inside of a jewelry box: mirrors on every wall, ring lights everywhere, and racks of costumes made mostly of straps and good intentions."
    Mina.c "This is the dressing room. Get yourselves ready. A little makeup, a pretty face, and a welcoming smile. That's what the customers pay for."
    
    scene h236 with dissolve
    Mina.c "Your outfits are on the hooks. You have five minutes. I'd recommend using four."
    Mina.c "Every minute you spend in here costs [Pedro.last_name] money. And if he loses money, so do I."
    n "{i}Click{/i}, goes her pen."

    scene h237 with dissolve
    n "[Zoey.c] and [Mariana.c] slip into neighboring cabins. [Zoey.c] stares at the scrap of fabric hanging on her hook."
    Zoey.tc "What a lovely woman. Five minutes to change, a dress code designed by a stripper, and a boss with all the charm of a toilet seat."
    Zoey.tc "So this must be the joy of working life. Someone barking orders at you, bright lights drilling holes into your skull, and the smell of corruption everywhere..."

    scene h238 with dissolve
    n "She starts peeling off her dress, talking to the thin wall between them."
    Zoey.c "Hey, [Mariana.c]? Can I ask you something?"
    Zoey.c "How did you end up doing this? I mean, dancing. You're smart. You cook like a goddess."
    scene h239 with dissolve
    Mariana.c "{i}(through the wall){/i} Ay, mija. That's a long story. You sure you want to hear it?"
    Zoey.c "I've got a whole three minutes. That's practically a vacation around here. So, go ahead."

    scene h240 with dissolve
    Mariana.c "When I came to this country, I had one bag, twenty dollars, and maybe fifty words of English. Thirty of them were bad words."
    Mariana.c "No papers. No family. No job. Nobody wants to hire a girl who can't read the application."
    Mariana.c "So it was this, or sleeping on the street and starving."

    scene h241 with dissolve
    Mariana.c "The first night, I cried in the bathroom between every song."
    Mariana.c "By the second week, I was the best girl in the club. When you have nothing, you learn very fast."
    scene h242 with dissolve
    Zoey.c "{i}(quietly){/i} I'm sorry. That sounds awful."
    Mariana.c "It was. But it kept me alive. And in the end, it brought me to your mamá."
    Mariana.c "So I don't hate it. Not completely."
    scene h243 with dissolve

    Zoey.c "I'm glad Mom hired you. Seriously, I don't know what I'd do without you."
    Mariana.c "And I'm glad I got to meet you, mija."
    n "Outside, [Mina.c]'s patience wears thinner by the second."
    Mina.c "Are you two lovebirds planning on leaving those cabins today? Tick-tock."
    scene h244 with dissolve
    n "They line up in front of [Mina.c]. [Mariana.c] stands like she was born in her outfit. [Zoey.c] stands like she's trying to hide behind her own arms."
    Mina.c "Better. Much better."
    Mina.c "Hope you're comfortable in those."

    scene h245 with dissolve
    Zoey.c "Comfortable? We're practically naked here!"
    Zoey.c "Is there a version of this that comes with, I don't know... fabric?"
    scene h246 with dissolve
    n "{i}Click.{/i} [Mina.c]'s pen goes still. Her eyes narrow into two perfectly manicured slits."
    Mina.c "Is there a problem, new girl?"
    scene h247 with dissolve
    n "[Mariana.c] slips an arm around [Zoey.c]'s waist and pulls her in close, all sunshine and smiles."
    Mariana.c "No, no problem! She's new, that's all. First-night nerves."
    scene h248 with dissolve
    Mina.c "Good. Now finish your makeup and meet me in the corridor. Don't keep me waiting."
    Zoey.tc "Breathe. Smile. Do not stab the clipboard lady."
    Mariana.c "We'll be right there, querida. Just give us a minute."
    scene h249 with dissolve
    Mina.c "Once you're ready, I'll walk you through everything. And remember, ladies, those smiles are part of the uniform."
    n "[Mina.c] gives them one last look before turning away, already expecting them to follow."
    scene h250 with dissolve
    n "The moment the door closes, [Mariana.c] draws [Zoey.c] close, one hand resting against her cheek as their bodies press together."
    Mariana.c "Mija, look at me. You can be angry later. Right now, you're an actress."
    Mariana.c "We find the football man. We get what we need. We leave. One thing at a time. ¿Sí?"
    Zoey.c "{i}(sighing){/i} Sí. The football man, the wallet. One thing at a time. Perfect plan."
    
    scene h251 with dissolve
    n "[Mina.c] leads them across the lounge, past a row of booths, each occupied by a man in an expensive suit. They look up from their drinks like sharks catching a whiff of blood."
    Mina.c "No, not these. We'll start with the celebrities first."
    Mina.c "The richer they are, the wilder their kinks. Don't forget that. And neither of you is ready for those yet."
    Mina.c "And remember, confidence is everything. Never let them see you hesitate. Hold your head high, smile, and show them what you've got."
    scene h252 with dissolve
    Mina.c "Lesson one. Watch carefully, because I'm not doing this twice."
    n "She stops beside a private booth, her back to the man in the black shirt. She slips off her glasses and casually opens the front of her outfit."
    n "He grins, clearly enjoying the view, and stretches his arms across the back of the couch like he owns the place."
    Mina.c "First, you give them a taste. Never the whole meal."
    scene h253 with dissolve
    n "[Mina.c] glides toward him, slow and deliberate, every step a promise she has no intention of keeping. Yet."
    n "[Mina.c]'s ass gives a little twitch beneath her outfit, almost like it's trying to communicate with the outside world."
    Zoey.c "And here's my new teacher. Apparently, today's lesson is about black holes."
    scene h254 with dissolve
    n "She curls one hand around the little pole on the table and covers herself with a single fingertip, like she's keeping a secret."
    Mina.c "Make them wait. Waiting is what they pay for."
    Zoey.tc "I really hope this 'waiting' part takes less than five minutes. Wouldn't want Mr. Chica losing money, after all."
    scene h255 with dissolve
    n "Then she backs toward him, inch by inch, until her heels are resting against his chest."
    Mina.c "Never get too close. Let him be the one who wants to come closer."
    scene h256 with dissolve
    n "She lays herself face-down across the tabletop and puts on a show that makes the man forget how to blink."
    Customer.c "Well, butter my boots. Ain't you a pretty sight."
    scene h257 with dissolve
    n "She stays perfectly still, both hands spreading her open like a secret she’s only half willing to share, letting his hunger build."
    Mina.c "Want a bigger tip? Let them stare. Make them want it so badly they can't keep their hands to themselves."
    scene h258 with dissolve
    n "The man grins, rolls a bill between his fingers, and gives her backside an appreciative squeeze."
    Mina.c "Nothing is free in this world, girls. Everything comes at a price. And these men know exactly what they're paying for."
    scene h259 with dissolve
    n "Then he pushes the folded bill straight into her asshole. [Mina.c] doesn't even flinch."
    Mina.c "Remember, there's always another price for crossing another boundary."
    Mina.c "They leave here feeling happier, with lighter wallets and satisfied appetites. Then they go home to their wives and it's back to business as usual the next day."
    Mina.c "In a way, girls, this place is what keeps the world spinning."
    Zoey.tc "And here I thought gravity kept the world spinning. Turns out, it was a strip club called [Pedro.c]'s PP Pumper."
    Zoey.tc "Apparently, all the world needs is a few filthy rich guys, a stack of bills, and Miss Five-Minutes."
    #call zvid103 from _call_zvid103
    #$ config.menu_include_disabled = False
    #$ side_choice = False
    scene h260 with dissolve
    Zoey.c "So, do we have to do this every time, or is it optional?"
    Mina.c "Only if you want tips, new girl."
    Mina.c "And trust me. You want the tips."
    Mina.c "Mr. [Pedro.last_name] takes the biggest cut. We get the extras. The more time you spend in this room, the more you earn."
 
    scene h261 with dissolve
    n "The man takes her nipple into his mouth. [Mina.c] doesn't miss a beat. She keeps lecturing them over his head like a tour guide in a museum."
    Mina.c "Every man comes here looking for something different. Some want power. Others want to give it up."
    Mina.c "You have to know what makes them tick and play along."
    Mina.c "Let them think they're in charge. That's how you stay in control."
    Mina.c "Notice how I'm still in control. He thinks he's leading. He isn't."
    scene h262 with dissolve
    n "She climbs into his lap. His pants are already undone, and his arms lock around her waist."
    Mina.c "All those millions in his bank account, and he can't think about anything but my body."
    Mina.c "Right now, all he wants is to get inside me. Nothing but pure animal instinct."
    Mina.c "This is their little escape. No cameras. No judgment. No one telling them no."
    Zoey.tc "First black holes, now the animal kingdom. I wonder what my next lesson will be."
    call zvid104 from _call_zvid104
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h263 with dissolve
    n "She reaches down to guide him, while he tugs her outfit out of the way."
    Mina.c "Let them discover every inch of you. Give them a taste of what they're paying for."
    Mina.c "A little teasing, a gentle touch... keep them wanting more."
    call zvid105 from _call_zvid105
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h264 with dissolve
    n "Then she slowly lowers herself onto his cock, taking him into her ass without once breaking eye contact with him."
    Mina.c "Once they're inside me, their status means nothing. They only want one thing: to fill me up as quickly as they can."
    Zoey.c "And the biology lesson begins... I've got a pretty good idea where this lesson is heading."
    call zvid106 from _call_zvid106
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h265 with dissolve
    n "Her lips part. Her eyelids grow heavy. Whatever she said about control, she's enjoying every second of it."
    Mina.c "Ohhh... fuck... excuse me, girls. Where was I?"
    Zoey.c "We were somewhere between rich men, fragile egos, and basic animal behavior. Ring a bell?"
    call zvid107 from _call_zvid107
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h266 with dissolve
    n "She rides him in a slow, steady rhythm, his arms wrapped tightly around her."
    Mina.c "Ah, yes... Your next lesson is... Mmhm... never losing control."
    Mina.c "Let your body respond, but don't forget who's in charge."
    call zvid108 from _call_zvid108
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h267 with dissolve
    n "Then the rhythm breaks loose. Faster. Wilder. The booth creaks beneath them."
    Mina.c "He's lost all sense of who he was before."
    Mina.c "Just a machine, with desire at the wheel and lust as its fuel."
    call zvid109 from _call_zvid109
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h268 with dissolve
    n "[Mina.c] twists sideways in his lap, one arm wrapped around his neck, while he buries his face in her chest. Her eyes never leave [Zoey.c] and [Mariana.c]. This is still a lesson."
    Mina.c "A locomotive running at full steam, with no station in sight."
    Mina.c "Once you fire up their engines, there's no turning back."
    call zvid110 from _call_zvid110
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h269 with dissolve
    n "He pulls her down hard one last time, and they cry out together."
    n "Even as he starts to cum, his hips keep moving. Short, hard thrusts drive into her again and again as he empties himself deep inside her."
    n "Each pulse is thick and heavy. She can feel the heat flooding her with every upward snap of his hips, her body clenching around him without permission."
    call zvid111 from _call_zvid111
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h270_ani with dissolve
    n "She’s full. Completely full. Each thrust and each pulse of cum pushes her closer to her limit."
    n "Every room is occupied. The last vacancy is gone, and there's not a single space left. Still, the pressure keeps building."
    call zvid112 from _call_zvid112
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h270 with dissolve
    n "A slow, heavy trickle of cum escapes around the base of his cock. It slides down his length and gathers on his balls before falling in fat drops."
    n "[Mina.c] stays perfectly still on top of him, breathing through it, eyes half-lidded."
    Mina.c "That’s... the last lesson. They always finish like this. Hard. Greedy. Like they think the world ends when they do."
    scene h271 with dissolve
    n "The man sinks back into the cushions, completely spent. [Mina.c] stays perched on his lap and smiles over at the two of them, perfectly composed again, as if she just wrapped up a business presentation."
    n "[Mina.c] keeps moving up and down, determined to drain every last drop out of him."
    call zvid113 from _call_zvid113
    $ config.menu_include_disabled = False
    $ side_choice = False
    scene h272 with dissolve
    n "[Mina.c] climbs off him, smooths her outfit, and walks right up to [Zoey.c], close enough that they're almost touching."
    scene h273 with dissolve
    n "She reaches behind herself and catches a little of what he left behind on her fingertip, like a chef tasting a sauce."
    Mina.c "Rule number two. Nothing goes to waste. Not a drop. Not a dollar."
    Mina.c "Our guests like to see how much we... appreciate their contributions."
    scene h274 with dissolve
    Mina.c "These are their... gifts to us. Presentation matters. You have to enjoy every minute of it."
    Mina.c "Now, tell me, new girl. Are the rules clear?"
    scene h275 with dissolve
    n "She slowly cleans her finger, a faint smile playing on her lips as she watches [Zoey.c]."
    Zoey.c "Got it. Rich men are locomotives, we're riding them, nothing goes to waste, and apparently, the Earth keeps spinning thanks to them. This place is the only thing standing between civilization and total disaster."
    Mina.c "Exactly. You catch on quickly. Now, it's showtime."
    scene h276 with dissolve
    n "And then the room shifts. Heads turn. A man in a green suit with crisp white pinstripes strolls across the lounge like he's stepping onto a field he already owns."
    n "Athletic build. Handsome. A warm, easy smile made for magazine covers. [Zoey.c] recognizes him instantly."
    scene h277 with dissolve
    Zoey.tc "Holy shit... That's him. [Charles.full_name], a.k.a. the Walking Boner."
    Zoey.tc "Time to find out why this asshole's name was on that paper we found at the camp."
    scene h278 with dissolve
    Mina.c "Mr. [Charles.last_name]! What a pleasure. Your usual booth is ready, and I saved the best bottle in the house for you."
    Charles.c "[Mina.c], always a pleasure. You look stunning, as usual."
    scene h279 with dissolve
    n "[Mina.c] slides her arm through his and steers him toward the two girls, displaying her newest arrivals with the pride of a shopkeeper showing off her finest merchandise."
    Mina.c "Ladies, allow me to introduce [Charles.full_name]. I'm sure you recognize the name. He's one of the most famous football stars of his generation, now retired."
    Mina.c "And, Mr. [Charles.last_name], tonight's highlight is something special: two fresh faces, handpicked just for our most distinguished guest."
    Charles.c "Handpicked, you say? Now that's the kind of service I appreciate."
    Zoey.tc "Distinguished guest? More like distinguished asshole. And apparently, I'm today's special offer."
    scene h280 with dissolve
    n "[Mina.c] drapes an arm over [Zoey.c]'s shoulders and presents her like a luxury car at an auction."
    Mina.c "This one's spicy. A little shy, but that's just the wrapping paper. Look at that figure. That waist. And these..."
    n "She turns [Zoey.c] slightly, giving him a better look at her chest."
    Mina.c "...well, I think they speak for themselves."
    Charles.c "They certainly do."
    scene h280choice with dissolve
    Mina.c "{i}(sweetly, through her teeth){/i} Say hello to Mr. [Charles.last_name], new girl."
    Mina.c "Remember the rules, or do you want me to remind you?"
    Zoey.tc "Okay, let's see... What were the rules again?"
    Zoey.tc "Ah, yeah... Smile at the rich, save the world. Easy enough."
    Zoey.tc "Now, what's the best way to handle this?"
    Mina.c "{i}(whispering through her smile){/i} Show him your tits. Now."
    menu:
        "Play along.":
            scene h280choice with dissolve
            Zoey.tc "Fuck... Alright, follow the rules, save the world... God, I'm going to hate myself for this."
            Zoey.c "(whispering) If you want one tit out, you can do..."
            scene h281 with dissolve
            n "Before [Zoey.c] can finish her sentence, [Mina.c] pulls her top aside, revealing her breasts to Mr. [Charles.last_name]."
            Zoey.c "OMG, I was going to ask for one tit, not both!"
            Mina.c "There, Mr. [Charles.last_name]. Quite a lovely sight, wouldn't you agree?"
            Charles.c "Impressive. I can already tell this evening won't disappoint."
            scene h282 with dissolve
            n "[Mina.c] smiles at Mr. [Charles.last_name] and toys with [Zoey.c] like she's adjusting a display in a shop window."
            Mina.c "See? Shy. But very... responsive."
            Charles.c "Now that's what I call a warm welcome."
            Zoey.tc "God, I fucking hate this woman."
            call zvid114 from _call_zvid114
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h283 with dissolve
            n "[Zoey.c] stares hard at the far wall, her cheeks on fire. Her body betrays her just a little, and she hates it a lot."
            Zoey.tc "Okay. Think of something disgusting. Rotten food... Maybe public restrooms? Or [Raymond.c]'s face? HELL NO!"
            scene h284 with dissolve
            n "[Mariana.c] takes her hand and gives it a gentle squeeze, silently telling her to hang in there."
        "Flash him. Stay in character.":
            scene h280f1 with dissolve
            Zoey.tc "Fuck... Alright, follow the rules, save the world... God, I'm going to hate myself for this."
            n "[Zoey.c] takes a deep breath and pulls her top aside. If this is customer service, she clearly isn't getting employee of the month."
            n "She flashes him a smile that says, 'Welcome,' while every other part of her screams, 'Get me out of here.'"
            Zoey.c "Hello, Mr. [Charles.last_name]. I'm [Zoey.c]. Apparently, world peace starts with a good pair of tits."
            Mina.c "Oh, don't mind her, Mr. [Charles.last_name]. She's got quite a mouth on her. I'm sure you'll find she's worth the trouble."
            Charles.c "Well, those are certainly hard to ignore. You've got my attention, [Zoey.c]."
            scene h284 with dissolve
            n "[Mariana.c] takes her hand and gives it a gentle squeeze, silently telling her to hang in there."
        "Just say hi. Like a normal person.":
            scene h280n1 with dissolve
            n "[Zoey.c] raises one hand and gives him a little wave, like she's greeting a neighbor over a fence."
            Zoey.c "Hi! Nice to meet you."
            n "Behind her, [Mina.c]'s smile freezes solid, and her eyes promise a very long conversation later."
            Mina.tc "{i}(whispering){/i} ...Unbelievable."
            scene h284 with dissolve
            n "[Mariana.c] takes her hand and gives it a gentle squeeze, silently telling her to hang in there."


    scene h285 with dissolve
    n "[Charles.c] strokes his chin, smiling like a man reading a menu he already likes."
    Charles.c "[Mina.c], you certainly know how to make a man feel special."
    Charles.c "I like her. There's something real about her. Most girls up here are all polish. This one's got... edges."
    scene h286 with dissolve
    n "[Mariana.c] doesn't wait to be asked. She peels her top down with a warm, practiced smile."
    Mariana.c "Bienvenido, Mr. [Charles.last_name]. Welcome. We're going to take very good care of you tonight."
    Charles.c "Now THAT is a welcome."
    scene h287 with dissolve
    Mina.c "Go ahead and get comfortable in your booth, Mr. [Charles.last_name]. The girls will be right with you."
    Charles.c "Don't keep me waiting too long, ladies."
    Zoey.tc "Oh, we won't. Trust me. We have a lot to talk about."
    scene h288 with dissolve
    n "The moment he disappears behind the velvet curtain, [Mina.c]'s smile switches off like a light."
    Mina.c "Listen to me very carefully. Mr. [Charles.last_name] is one of our most important guests. He doesn't get 'nice.' He gets unforgettable."
    Mina.c "One of you teases. One of you goes all the way. No excuses. No tears. No 'but I'm new.'"
    Mina.c "If he leaves this room anything less than delighted, you both leave this building through the back door. Understood?"
    scene h289 with dissolve
    Mariana.c "Don't worry. Mr. [Charles.last_name] is in good hands. I'll make sure he enjoys every minute."
    scene h290 with dissolve
    n "And of course, that's the exact moment [Zoey.c]'s two roommates decide to show up."
    Harmony.c "Okay. Team meeting."
    Harmony.c "[Mariana.c]'s a pro. Let her work her magic. You slip his jacket off, find his wallet, and we're out of here before the champagne gets warm."
    Harmony.c "Clean. Simple."
    scene h291 with dissolve
    Calysta.c "Oh, darling. What a terribly boring little plan."
    Calysta.c "Let's turn things around, shall we? You keep the gentleman entertained. Let [Mariana.c] take care of his pockets."
    Calysta.c "Besides, wouldn't you rather enjoy yourself for once? You've certainly earned a little reward."
    Harmony.c "The only reward I'd enjoy is you disappearing."
    Calysta.c "Oh, sweetheart. If only wishes were so easily granted."
    scene h292 with dissolve
    Mina.c "Now then, you'll take the lead with Mr. [Charles.last_name], while the new girl helps tease him. Remember, ladies, teamwork is key."
    Zoey.tc "[Harmony.c]'s right. [Mariana.c] knows what she's doing. But this is MY mission. MY girl."
    Zoey.tc "Do I let her handle this, or do I do it myself?"
    menu:
        "Let [Mariana.c] handle him.":
            $ take_lead = False
            scene h293m1 with dissolve
            Mariana.c "Sí, [Mina.c]. Don't worry, cariño. I take good care of him."
            Mina.c "{i}(click){/i} Fine. Don't disappoint me."
            n "[Mina.c] walks off, already scribbling something on her clipboard."
            scene h293m2 with dissolve
            n "A few minutes later, the three of them are squeezed onto one couch, [Charles.c] sitting between them like a king between two very bored bookends. A bottle of champagne sweats on the table."
            n "[Mariana.c] holds a pink drink with a little umbrella in it, wondering if [Charles.c]'s story has an ending at all."
            Charles.c "...so it's fourth and goal, eight seconds left on the clock, and Coach looks me dead in the eye and says, '[Charles.short_name], it's all you.'"
            Charles.c "And I say, 'Coach, it's ALWAYS been all me.' And then I just... walked it in. Untouched. Like the Red Sea had parted just for me."
            Zoey.tc "If he says 'fourth and goal' one more time, I'm going to fourth-and-goal myself straight out the window."
            Mariana.c "{i}(sipping){/i} Wow. Fascinating. Such big... yards."
            scene h293m3 with dissolve
            n "[Mariana.c] decides she's heard enough football for one lifetime. She sets her drink down, turns toward him, and pulls her top aside."
            Mariana.c "Ay, Mr. [Charles.last_name]. All this talk about balls! Let's talk about something more interesting, no?"
            Charles.c "{i}(grinning){/i} I'm all ears."
            scene h293m4 with dissolve
            n "She rises up onto her knees beside him, giving him a view that wipes every play out of his playbook. His eyes lock on and don't come back."
            Mariana.c "I know a few more interesting positions we can discuss, cariño."
            scene h293m5 with dissolve
            n "He buries his face against her breast, his hand claiming the other. Above him, [Mariana.c] sends [Zoey.c] a silent signal. The perfect distraction. {i}Now.{/i}"
            Zoey.c "Okay. Operation Sticky Fingers is a go."
            call zvid115 from _call_zvid115
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m6 with dissolve
            n "[Zoey.c] slips behind him and eases the jacket off his shoulders, wearing her best 'I do this every night' smile."
            Zoey.c "{i}(sweetly){/i} Here, let me take this. You look so... much better already."
            scene h293m7 with dissolve
            n "She turns her back to him, glances over her shoulder once to make sure he's busy, and runs her fingers through the pockets. Gum. Keys. A pen. A business card for a dentist."
            Zoey.tc "Come on, come on, where are you..."
            scene h293m8 with dissolve
            n "Her fingers close around a fat leather wallet. She can't stop the grin."
            Zoey.tc "Bingo!"
            scene h293m9 with dissolve
            n "Meanwhile, things are heating up behind [Zoey.c]. [Mariana.c] climbs into his lap, making sure his attention stays exactly where she wants it."
            Mariana.c "Easy, cariño. I'm not going anywhere."
            call zvid116 from _call_zvid116
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m10 with dissolve
            n "[Zoey.c] looks around for somewhere to hide it. The outfit has no pockets. The outfit barely has an outfit. So she tucks the wallet into the only hiding spot she has left: right between her cheeks."
            Zoey.tc "There. Who knew Miss Clipboard's little black hole demonstration would come in handy?"
            scene h293m11 with dissolve
            n "On the couch, [Charles.c] buries his face in [Mariana.c]'s chest while she bites her lip. Somewhere along the way, this stopped being entirely an act."
            Mariana.c "Mmm... I think we're getting a little carried away, cariño."
            scene h293m12 with dissolve
            n "[Zoey.c] retreats to the couch across from them to wait it out. She isn't alone for long."
            n "[Calysta.c] slips into the empty space beside her, all effortless grace and quiet amusement. Her fingers drift over her breasts as her eyes settle on [Zoey.c], like a cat watching a trapped bird."
            Calysta.c "Enjoying the show, [Zoey.c]? Or wishing you were the one getting all that attention?"
            scene h293m13 with dissolve
            n "With a careless tug, [Calysta.c] shifts the fabric of her swimsuit aside, letting her hand vanish beneath it. A wicked little smile plays on her lips as she watches [Zoey.c] from the corner of her eye."
            Calysta.c "Mmm. This 'football man' is quite the catch, isn't he, [Zoey.c]?"
            Calysta.c "And your friend... those curves certainly seem to be working their magic. Look at him. He's completely forgotten about you."
            call zvid117 from _call_zvid117
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m14 with dissolve
            n "She crawls across the couch on all fours, fire blazing in her yellow eyes, like a predator closing in on its prey. Then she leans in and whispers into [Zoey.c]'s ear."
            Calysta.c "Don't worry, dear. You still have me right here."
            Calysta.c "Remember what your clipboard queen said? One teases. One goes all the way."
            Calysta.c "Your friend is certainly doing her part. And you? You're just sitting here watching. That's not teasing. That's slacking."
    
            scene h293m15 with dissolve
            n "[Harmony.c] suddenly appears on [Zoey.c]'s other side, looking utterly disgusted."
            Harmony.c "Don't you have anything better to do? Like, I don't know, shut the hell up?"
            scene h293m16 with dissolve
            n "[Calysta.c] climbs right into [Zoey.c]'s lap and cups her face in both hands. Her voice coils around each word, soft as a whisper, sharp as a fang."
            Calysta.c "What if he looks over here and gets suspicious?"
            Calysta.c "You could end up in prison... if you're lucky. And if you're not? Well, how exactly do you plan to find [Rachel.c] then?"
            Calysta.c "Your dear girlfriend will be left wondering why you never came. And her sister here will happily throw me under the bus to keep her own hands clean."
            n "[Zoey.c]'s face is a battlefield, every word from [Calysta.c] hitting another weak spot."
            scene h293m17 with dissolve
            n "[Harmony.c] slides in behind [Zoey.c] and wraps her arms around her shoulders. With [Calysta.c] in front and [Harmony.c] behind, [Zoey.c] is stuck in the middle like the filling in a very weird sandwich."
            Harmony.c "Don't let her get under your skin, [Zoey.c]. That's exactly what she wants. Besides, your wallet is... well, it's somewhere safe. Nothing's going to happen."
            Calysta.c "Oh, how comforting. Let's see how reassuring you sound when the handcuffs click shut."
            Harmony.c "You know, for someone who claims not to care, you seem awfully invested in what happens to [Zoey.c]."
            Calysta.c "If she goes to prison, there'll be no distractions. No one to chase, no [Rachel.c] to find. Just the three of us."
            Calysta.c "How long do you think it'll take before she loses her mind? A few days? A week?"
            Calysta.c "A pretty face like hers behind bars... Well, someone will see that as a very generous gift."
            Calysta.c "Oh, I'll be enjoying the show either way. Every little crack, every desperate attempt to hold herself together... until she finally begs me to take the wheel."
            Harmony.c "Keep dreaming. That's never going to happen."
            scene h293m18 with dissolve
            n "[Zoey.c] squeezes her eyes shut. Two voices. One head. And another difficult choice."
            Zoey.tc "Shut up. Both of you. Let me think."
            Zoey.tc "Okay, finally. Some silence. And I hate to admit it, but the walking nightmare has a point... getting caught would be a complete disaster."
            Zoey.tc "On the other hand, taking advice from the devil is probably how you end up selling your soul."
            menu:
                "Give in. Just this once.":
                    scene h293m18c1 with dissolve
                    n "Slowly, almost without permission, [Zoey.c]'s hand starts to drift downward. [Calysta.c] smiles and strokes her thigh, coaxing her along."
                    Zoey.c "The stakes are too high. No prison. No handcuffs. I can't lose [Rachel.c]."
                    Calysta.c "That's it. That's my girl."
                    Harmony.c "[Zoey.c], NO!"
                    call zvid118 from _call_zvid118
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m18c2 with dissolve
                    n "[Calysta.c] rests her chin on [Zoey.c]'s shoulder, her voice slipping into [Zoey.c]'s ear like a slow, sweet venom."
                    n "Across the room, [Mariana.c] has the football star right where she wants him, hanging on her every word and every move."
                    Calysta.c "Watch them, darling. Watch how much fun they're having. Don't you want a little for yourself?"
                    Calysta.c "Just make sure you know how to play your part. If you're faking it, he'll notice. Men aren't nearly as stupid as they look."
                    scene h293m18c3 with dissolve
                    n "[Zoey.c] fishes the wallet out of its hiding place, sets it down beside her, and lets her knees fall open."
                    Calysta.c "See? There's nothing to be afraid of."
                    Calysta.c "Let those doubts fade away. You're doing just fine."
              
                    scene h293m19 with dissolve
                    n "On the other couch, things are moving on to the main event. [Mariana.c] lifts her hips in [Charles.c]'s lap as he guides himself into position, his other hand firmly gripping her ass."
                    Mariana.c "Forget the world outside this little couch, querido. Now it's just you and me."

                    call zvid125 from _call_zvid125_1
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m20 with dissolve
                    n "She lowers herself slowly, carefully guiding the head of his cock to her entrance. The thick tip presses against her, then pushes in just enough to slip past her lips, the head of him nestled inside her and no more."
                    n "She holds herself there, hips hovering, deliberately staying on just the tip."
                    Mariana.c "{i}(breathing){/i} Mmm... just the head, cariño. Feel that?"
                    n "[Charles.c] groans, one hand gripping her ass as the head of his cock throbs inside her, barely inside."
                    n "She rocks her hips in small, teasing movements, letting the head slip in and out by only an inch, keeping him right at the edge without taking him any deeper."
                    Mariana.c "Not yet... I want you to feel only this a little longer. Keep your eyes on me."
                    n "[Mariana.c] keeps her gaze locked on his, making sure he's not looking anywhere but at her as she holds him right at the tip."
                    call zvid126 from _call_zvid126_1
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m18c4 with dissolve
                    n "[Zoey.c] leans back, one hand on her breast, squeezing gently as she watches the other couch."
                    Calysta.c "Mmm. Look at that. You can’t help yourself."
                    Calysta.c "Such a pretty little liar. Keep touching. Don’t stop."
                    Zoey.c "Shut the fuck up. I’m doing this so we don’t get caught."
                    Calysta.c "Of course you are. Keep telling yourself that while your hand stays right there."
                    call zvid119 from _call_zvid119
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m21_ani with dissolve
                    n "He grips her hips as [Mariana.c] starts to ride him, lowering herself in slow, steady motions, like she’s drawing him into a game only she knows how to win."
                    Mariana.c "This is more interesting than the fourth quarter, no, Mr. [Charles.last_name]?"
                    Charles.c "Hell yes. Best fourth quarter I've ever had."
                    call zvid127 from _call_zvid127_1
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m22 with dissolve
                    n "She bites down on her lip and begins to bounce harder, the slow game turning into something quicker, needier."
                    Mariana.c "Mmm. Don't stop, querido."
                    Mariana.tc "Fuck... hope [Zoey.c]'s okay back there. Sooner this ends, the sooner we get out. I've gotta move faster."
                    call zvid128 from _call_zvid128_1
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene h293m18c5 with dissolve
                    n "She rubs tight, slow circles across her lips and clit, staying on the surface, still half-convincing herself this is necessary. Her breath catches."
                    Calysta.c "Stalling won't save you. Your fingers already know what they want."
                    #call zvid121 from _call_zvid121
                    #$ config.menu_include_disabled = False
                    #$ side_choice = False

                    scene h293m18c6 with dissolve
                    n "Then her finger sinks inside, and a shaky sound leaves her throat like a secret she didn't mean to tell."
                    Zoey.c "{i}(quiet){/i} Fuck."
                    Calysta.c "Doesn't feel so bad, does it?"
                    Calysta.c "Focus on that hunger. Let it pull you deeper."
                    call zvid122 from _call_zvid122
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene h293m18c7 with dissolve
                    Calysta.c "Look at her. Taking every inch without hesitation."
                    Calysta.c "You want to feel that same pleasure, don't you? Every little movement tells me just how much you want it."
                    Zoey.c "...Shut up..."

                    scene h293m23 with dissolve
                    n "He buries his face between her tits as they start fucking harder. [Mariana.c] rides him with short, urgent strokes."
                    Mariana.c "Mmm... there. Keep going. Just like that."
                    call zvid129 from _call_zvid129_1
                    $ config.menu_include_disabled = False
                    $ side_choice = False
 
                    scene h293m18c4_ani with dissolve
                    Calysta.c "Breaking rules, stealing, risking everything... all for [Rachel.c]."
                    Calysta.c "And now here you are, sitting on a couch, watching your new best friend get fucked by a celebrity while your fingers are buried between your legs."
                    Calysta.c "Oh, she'd be so proud of you."
                    Zoey.c "Don't. Say. Her. Name."
                   
                    scene h293m18c8 with dissolve
                    n "[Zoey.c] takes it further, adding another finger as her movements shift from slow, teasing circles to something far more urgent."
                    Calysta.c "{i}(whispering){/i} If she doesn't, I certainly will."
                    call zvid123 from _call_zvid123
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m18c9 with dissolve
                    n "[Calysta.c] rests her forehead against [Zoey.c]'s. [Zoey.c]'s eyes are closed, her body drawn tight like a string about to snap."
                    Zoey.c "{i}(gasping){/i} Fuck... I'm gonna..."
                    Calysta.c "Don't fight it. Let go."
                    scene h293m18c10 with dissolve
                    n "It hits her all at once. [Zoey.c] cums hard, a broken moan tearing from her lips as she squirts, her thighs quivering beneath her."
                    Zoey.c "{i}(breathless){/i} Oh God... oh my God..."
                    Calysta.c "Good girl. Mmm... I feel better already."
                    scene h293m18c11 with dissolve
                    n "For a moment, everything else falls away. No mission. No [Rachel.c]. Just the raw pulse still running through her."
                    Zoey.tc "Oh, fuck..."
                    Zoey.tc "Fuck...I can't believe I let that happen."
                    
                "Listen to [Harmony.c].":
                    scene h293m18h1 with dissolve
                    Zoey.c "Nice try, [Calysta.c], but it's not going to happen."
                    Zoey.c "[Mariana.c] knows exactly what she's doing, and he's currently operating on about two brain cells."
                    Zoey.c "We'll be just fine."
                    n "[Harmony.c] flips [Calysta.c] off with a huge grin on her face."
                    Harmony.c "Aw, what's with the long face? Didn't your little plan work out, Your Majesty?"
                    scene h293m18h3 with dissolve
                    n "[Calysta.c] vanishes in a huff, and [Harmony.c] throws her arms around [Zoey.c]."
                    Harmony.c "I'm so proud of you! You had me worried there for a second. I thought you were really going to give in."
                    Zoey.c "Wow, you really had so little faith in me?"
                    Harmony.c "Hey! I was just being realistic!"
                    Zoey.c "Yeah, well, let's not celebrate just yet. I still have a wallet stuffed between my ass cheeks."

                    scene h293m19 with dissolve
                    n "On the other couch, things are moving on to the main event. [Mariana.c] lifts her hips in [Charles.c]'s lap as he guides himself into position, his other hand firmly gripping her ass."
                    Mariana.c "Forget the world outside this little couch, querido. Now it's just you and me."
                    call zvid125 from _call_zvid125
                    $ config.menu_include_disabled = False
                    $ side_choice = False

                    scene h293m20 with dissolve
                    n "She lowers herself slowly, carefully guiding the head of his cock to her entrance. The thick tip presses against her, then pushes in just enough to slip past her lips, the head of him nestled inside her and no more."
                    n "She holds herself there, hips hovering, deliberately staying on just the tip."
                    Mariana.c "{i}(breathing){/i} Mmm... just the head, cariño. Feel that?"
                    n "[Charles.c] groans, one hand gripping her ass as the head of his cock throbs inside her, barely inside."
                    n "She rocks her hips in small, teasing movements, letting the head slip in and out by only an inch, keeping him right at the edge without taking him any deeper."
                    Mariana.c "Not yet... I want you to feel only this a little longer. Keep your eyes on me."
                    n "[Mariana.c] keeps her gaze locked on his, making sure he's not looking anywhere but at her as she holds him right at the tip."
                    call zvid126 from _call_zvid126
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m21_ani with dissolve
                    n "He grips her hips as [Mariana.c] starts to ride him, lowering herself in slow, steady motions, like she’s drawing him into a game only she knows how to win."
                    Mariana.c "This is more interesting than the fourth quarter, no, Mr. [Charles.last_name]?"
                    Charles.c "Hell yes. Best fourth quarter I've ever had."
                    call zvid127 from _call_zvid127
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m22 with dissolve
                    n "She bites down on her lip and begins to bounce harder, the slow game turning into something quicker, needier."
                    Mariana.c "Mmm. Don't stop, querido."
                    Mariana.tc "Fuck... hope [Zoey.c]'s okay back there. Sooner this ends, the sooner we get out. I've gotta move faster."
                    call zvid128 from _call_zvid128
                    $ config.menu_include_disabled = False
                    $ side_choice = False
                    scene h293m23 with dissolve
                    n "He buries his face between her tits as they start fucking harder. [Mariana.c] rides him with short, urgent strokes."
                    Mariana.c "Mmm... there. Keep going. Just like that."
                    call zvid129 from _call_zvid129
                    $ config.menu_include_disabled = False
                    $ side_choice = False
            scene h293m24 with dissolve
            n "Without missing a beat, she shifts around in his lap. His hands quickly find their way to her curves, and the tables are slowly turning on her."
            Mariana.c "Mmm... so you don't like playing by the rules, Mr. [Charles.last_name]."
            Charles.c "Rules? I thought we were making our own rules tonight."
            #call zvid130 from _call_zvid130
            #$ config.menu_include_disabled = False
            #$ side_choice = False

            scene h293m25 with dissolve
            n "He pulls her all the way down onto him. A broken sound escapes her like something finally gave way."
            Mariana.c "¡Ay! ¡Dios mío!"
            scene h293m26 with dissolve
            n "Little by little, [Mariana.c] realizes [Charles.c] is nowhere near finished. She lets out a quiet sigh, knowing this may take longer than she'd planned."
            n "[Mariana.c] leans back against his chest, continuing to ride him at a slower pace as she tries to catch her breath."
            call zvid131 from _call_zvid131
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m27 with dissolve
            n "He grabs her thighs with both hands and lifts her legs up. She has no control left. He starts pounding into her, hard and fast."
            Mariana.c "Ahh... Mr. [Charles.last_name]... maybe we should slow down a bit..."
            call zvid132 from _call_zvid132
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m28 with dissolve
            n "The language barrier between [Mariana.c] and [Charles.c] is getting worse by the second. Every time she hopes he'll slow down, [Charles.c] only picks up the pace."
            n "[Mariana.c] is left breathless, struggling to keep up with a man who clearly has no intention of taking it easy."
            call zvid133 from _call_zvid133
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m29 with dissolve
            n "[Charles.c] guides her onto her hands and knees, then reaches around to the front of her neck and gently pulls her back toward him."
            Charles.c "Let's try something a little more... adventurous."
            Mariana.c "Adventurous? Mr. [Charles.last_name], last time a man said that to me, I ended up in a different country."

            call zvid134 from _call_zvid134
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m30 with dissolve
            n "He leans in and spits. A thin strand of saliva stretches from his mouth to her ass, hanging like water dripping in a dark cave."
            Zoey.tc "Seriously, [Rachel.c], after all this, you owe me BIG TIME."
            #call zvid135 from _call_zvid135
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293m30a with dissolve
            n "The thin strand of spit slides into her asshole. [Mariana.c] glances back over her shoulder, her breath catching in surprise."
            Mariana.c "Mr. [Charles.last_name]... I don't usually... are you sure?"
            n "She feels the spit moving inside her, coating her walls and starting to make everything wet."
            Mariana.c "Ay, Dios. Mr. [Charles.last_name]... bad idea. Very, very bad."
            Charles.c "I've got you. We'll take it slow. Are you ready?"
            Mariana.c "Sí... but try to go slow, cariño."
            scene h293m31 with dissolve
            n "[Charles.c] presses the tip of his cock against her tight entrance. Even the slightest pressure makes [Mariana.c] tense, her body trying to keep him out."
            n "Despite her efforts to brace herself, he pushes forward. The head of his cock forces its way inside. [Mariana.c] lets out a strained gasp, fingers gripping the couch."
            Mariana.c "FUCK...! MR. [Charles.last_name!u]...!"
            call zvid136 from _call_zvid136
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m33 with dissolve
            n "He closes the final inch between them, and the sudden intensity steals the breath from both of them."
            Mariana.c "AAAH! Dios mío..."
            Charles.c "That's what I'm talking about!"
            scene h293m34 with dissolve
            n "Worry creeps higher as [Charles.c] grips her hips. He's preparing for another 'adventure,' and [Mariana.c] already knows it won't be gentle."
            scene h293m35 with dissolve
            n "He presses her flat against the couch, cock still buried in her ass, and settles his whole weight on top of her."
            Charles.c "There. That's better."
            #call zvid137 from _call_zvid137
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293m36 with dissolve
            n "[Charles.c] begins to fuck her properly. Each thrust lands with a loud, wet smack, echoing off the walls."
            Zoey.c "God... I'm taking [Mariana.c] out for the fanciest dinner my wallet can survive."
            call zvid138 from _call_zvid138
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m37 with dissolve
            n "His fingers push into her mouth as he cums. One pulse, then another. Thick cum fills her ass while she stays pinned beneath him, with nowhere left to go."
            Charles.c "{i}(loud groan){/i} FUCK...! Take it...!"
            Mariana.c "{i}(muffled moan){/i} Mmmph...!"
            #call zvid139 from _call_zvid139
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293m38 with dissolve
            n "He keeps thrusting until he's empty. [Mariana.c]'s ass is at its limit, barely able to hold everything he's pumped into her."
            n "A soft, wet sound fills the quiet as he continues to move inside her."
            call zvid140 from _call_zvid140
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m39 with dissolve
            n "He empties everything he has into her. Her asshole stretches around him, and cum begins to push out, wet and messy, running down between her cheeks."
            Zoey.c "Yeah, dinner's not gonna cut it. Maybe a car? A small yacht?"
            #call zvid141 from _call_zvid141
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293m40 with dissolve
            n "He drops his full weight onto her, an arm hooked around her throat. His hips keep moving in slow, shallow strokes. [Mariana.c] stays beneath him, flushed and breathing hard."
            Zoey.c "Forget the car. She's getting her own island."
            call zvid142 from _call_zvid142
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293m41 with dissolve
            n "At last, he pulls away and slumps back, utterly spent, leaving quite a mess behind."
            Zoey.tc "Wallet: secured. Football star: destroyed. [Mariana.c]: an absolute hero."
            Zoey.tc "Time to get the hell outta here."
            call zvid142a from _call_zvid142a
            $ config.menu_include_disabled = False
            $ side_choice = False
        "Take the lead yourself.":
            $ take_lead = True
            scene h293z1 with dissolve
            Zoey.c "No worries, I've got Mr. [Charles.last_name]. [Mariana.c] can handle the warm-up."
            Mariana.c "{i}(whispering){/i} Mija, no. Let me do this, I..."
            Zoey.c "{i}(whispering){/i} No. My mission. My call."
            Mina.c "Are you sure about that, new girl?"
            Zoey.c "Oh, I think I know exactly what makes him tick."
            Mina.c "Fine. But if anything goes wrong, you'll answer for it."
            Zoey.c "Got it. I'll make sure he has nothing to complain about."
  
            scene h293z2 with dissolve
            n "A few minutes later, the three of them are squeezed onto one couch, [Charles.c] sitting between them like a king between two very bored bookends. A bottle of champagne sweats on the table."
            n "[Mariana.c] holds a pink drink with a little umbrella in it, wondering if [Charles.c]'s story has an ending at all."
            Charles.c "...so it's fourth and goal, eight seconds left on the clock, and Coach looks me dead in the eye and says, '[Charles.short_name], it's all you.'"
            Charles.c "And I say, 'Coach, it's ALWAYS been all me.' And then I just... walked it in. Untouched. Like the Red Sea had parted just for me."
            Zoey.tc "If he says 'fourth and goal' one more time, I'm going to fourth-and-goal myself straight out the window."
            Mariana.c "{i}(sipping){/i} Wow. Fascinating. Such big... yards."
            scene h293z3 with dissolve
            Zoey.tc "Okay, enough football. Time to give this guy something else to focus on."
            n "She brushes her fingers along his cheek and turns his face toward hers."
            Zoey.c "Hey, superstar. Eyes up here."
            Zoey.c "We've heard all about your big plays. Care to show us one?"
            Charles.c "{i}(grinning){/i} You asking for a demonstration?"
            Zoey.c "Depends. Are you as good as everyone says?"
            scene h293z4 with dissolve
            Zoey.c "We've heard you're pretty good under pressure too."
            Zoey.c "They say you always find a way to get past the defense."
            Zoey.c "{i}(whispering in his ear){/i} Think you can do that with us?"
            n "Surrounded by two gorgeous women, [Charles.c] feels the temperature rising. And judging by the look on his face, he's already losing this game."
            scene h293z5 with dissolve
            n "[Mariana.c] slips her top down. [Charles.c]'s eyes go wide, like a kid who just found two extra presents under the tree."
            Mariana.c "Let's make your evening one to remember, Mr. [Charles.last_name]. What do you say?"
            Charles.c "Well, hello there."
            n "While keeping [Charles.c] distracted, [Zoey.c] gives [Mariana.c] a quick, knowing glance. It's time."
            scene h293z6 with dissolve
            Zoey.tc "Time to find Mr. Boner's weak spot. He's not gonna know what hit him."
            n "[Charles.c] is caught in a whirlwind of smiles, teasing touches, and unexpected surprises. Like a quarterback caught in a blitz, he barely has time to process one before the next comes along."
            Mariana.c "{i}(playfully){/i} So hot in here, no? Let me help you with this."
            n "In one smooth motion, she slides the jacket off his shoulders. Another layer gone, another crack in his defenses."

            scene h293z7 with dissolve
            n "With [Charles.c] completely lost in the moment, [Mariana.c] quietly begins her little treasure hunt through his jacket pockets."
            Mariana.tc "Now... where is it?"
            Mariana.tc "Ay, men. Always making simple things complicated."

            scene h293z8 with dissolve
            Mariana.tc "Bingo! Now, let's get you somewhere safe..."
            n "Her fingers finally find their prize. A small victory... but the trouble is just beginning as [Charles.c] starts turning toward her."
            Charles.c "Tell me, ladies. Do you always make a man feel this special?"
            scene h293z9 with dissolve
            Zoey.tc "Oh, shit. OH SHIT. He's turning around!"
            scene h293z10 with dissolve
            n "In a moment of pure, blind panic, [Zoey.c] does the only thing she can think of."
            n "[Mina.c]'s instructions flash through her mind. Keep him entertained. Keep his attention. That was the whole idea."
            n "Skipping a few steps, [Zoey.c] grabs the nearest available distraction."
            Charles.c "WHOA!"
            scene h293z11 with dissolve
            n "His head snaps right back to her. She grabs his chin with her free hand and holds his gaze, smiling like her life depends on it. Which, to be fair, it kind of does."
            Zoey.c "Eyes on me, big guy... We don't roll out the red carpet for just any pretty face."
            Zoey.c "Only the winners get the special treatment."
            Zoey.c "Especially the brave ones nobody can stop."
            Charles.c "You ladies certainly know how to motivate a man."
            scene h293z12 with dissolve
            n "She glances down, takes a breath, and gets on with it, doing her best not to dwell on the situation."
            Zoey.tc "Okay... keep him distracted. That's all that matters."
            Zoey.tc "You're welcome, [Rachel.c]..."

            #call zvid144 from _call_zvid144
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293z13 with dissolve
            Zoey.tc "Okay... up and down. Gotta move faster. The sooner he finishes, the sooner I'm out of this nightmare."
            Charles.c "I have to say, you've got a real talent for this."
            Zoey.c "Well, I wouldn't want to disappoint a star player."
            Zoey.tc "Great. Another skill to add to my résumé. First, sneaking into a secret club for rich assholes, and now this."
            call zvid145 from _call_zvid145
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z14 with dissolve
            n "Behind him, [Mariana.c] has a big problem: nowhere to hide the wallet. She looks around. No purse, no pockets in sight. She needs to think fast before they get caught."
            Mariana.tc "Ay, this is not good. Not good at all."
            n "A moment later, a terrible idea takes shape."
             
            scene h293z15 with dissolve
            n "One quick rip, and her dress has a brand-new pocket."
            n "Ventilation and storage, all in one."

            scene h293z16 with dissolve
            Charles.c "Damn... I knew I was in good hands, but this is something else."
            Zoey.c "Oh, you have no idea, Mr. [Charles.last_name]."
            n "Behind [Charles.c], [Mariana.c] waits nervously, holding the wallet and hoping [Zoey.c] can keep him distracted a little longer."
            scene h293z17 with dissolve
            n "[Mariana.c] tucks the wallet snugly between her cheeks and lets out a long breath. Hidden. Sort of."
            Mariana.tc "Okay... now I just have to remember where I put it."
           
            scene h293z18 with dissolve
            n "Then she slinks back to his side as if nothing happened, the wallet riding along in its brand-new home."
            Mariana.tc "Alright... back to the football man. Let's keep that smile on his face."

            scene h293z20 with dissolve
            Zoey.c "{i}(sweetly){/i} So, [Charles.short_name]... are we getting close? I can't wait to see you finish."
            Charles.c "Patience, sweetheart. Good things come to those who wait."
            Zoey.tc "Good things come to those who hurry the hell up, asshole."
            scene h293z21 with dissolve
            n "[Mariana.c] slips behind his seat and places her hands on his shoulders, giving them a slow, playful squeeze."
            Charles.c "Mmm. Now THIS is service."
            Mariana.c "Ay, Mr. [Charles.last_name]. All those years playing football... these poor shoulders, they never get a vacation, no?"
            Charles.c "Tell me about it. For years, the only hands on these shoulders belonged to guys trying to tackle me. This is a welcome change."
            scene h293z22 with dissolve
            n "[Zoey.c] decides it's time to go all in. One hand wasn't getting the job done, so she's doubling down."
            n "[Mariana.c] joins the operation from behind, turning a one-woman show into a full team production."
            Zoey.tc "Look at us. Teamwork makes the dream work. The CEO of Sex with Glasses would be so proud."
            Zoey.c "Hope you're ready, Mr. [Charles.last_name]. You're getting the deluxe package tonight."
            Charles.c "Oh, fuck... Hell yeah! Don't slow down now."
            n "[Charles.c] grips the couch, his breathing growing heavier. The finish line is finally in sight, and he's running out of reasons to hold back."
            call zvid146 from _call_zvid146
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z23_ani with dissolve
            n "The final whistle blows. [Charles.c]'s head falls back, and a long, satisfied groan escapes him."
            call zvid146b from _call_zvid146b
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z23 with dissolve
            n "All that built-up pressure finally breaks free. A sudden arc sails through the air, suspended for a heartbeat before gravity takes over."
            Charles.c "FUCK...! I'M COMING!"
            Zoey.tc "About time."
            scene h293z24 with dissolve
            n "Hot cum coats her hand as she keeps stroking him through the final pulses. He's still hard, his body twitching beneath her touch. Another wave is already building."
            Zoey.tc "God. What a mess. And it's so thick and warm. Just lovely."
            Mariana.c "That's it, Mr. [Charles.last_name]! Let it all out. Don't hold back, cariño!"
            Zoey.tc "Oh, great. Because my hand definitely wasn't covered enough already. Thanks, [Mariana.c]."
            scene h293z25 with dissolve
            n "[Charles.c] erupts again, sending another powerful spray dangerously close to [Zoey.c]'s head. She barely tilts out of its path."
            Zoey.tc "Is this a man or a fire hose?!"

            scene h293z26 with dissolve
            n "[Charles.c] tips his head back, eyes closed, completely lost. Behind him, [Mariana.c] hugs his shoulders and flashes [Zoey.c] a big, proud thumbs-up. {i}Nice work, mija.{/i}"
            Charles.c "Ohhh... that's so good..."
            Zoey.tc "Mission accomplished. Now I just need to soak my hands in bleach and get the hell out of here."

            scene h293z27 with dissolve
            n "Cum drips from her fingers, leaving both hands completely covered."
            Zoey.tc "Okay, seriously? Not a single fucking napkin in this room?"
            
            scene h293z28 with dissolve
            Charles.c "Now, now... after all that hard work, you wouldn't want to waste the reward, would you?"
            
            scene h293z29 with dissolve
            Zoey.c "Uh... I'm good, thanks."
            n "Behind her, a pen clicks. [Zoey.c] doesn't need to turn around to know who it is."
            Mina.c "Excuse me? NEW GIRL! A word, please."
            scene h293z30 with dissolve
            Mina.c "Did I hear that right? A guest makes a simple request, and you tell him, 'I'm good'?"
            Mina.c "What did I tell you, new girl? NOTHING goes to waste. Not a drop. Not a dollar."
            Mina.c "Do you have any idea who this man is?"
            Mina.c "One word from him could get us all fired, and you nearly gave him a reason to say it."

            scene h293z31 with dissolve
            Mariana.c "[Mina.c], por favor. First night. She froze on the rule."
            Mariana.c "Mira. Look at his face. He's smiling. Happy men don't fire anybody."
            scene h293z32 with dissolve
            n "[Charles.c] lounges on the couch at her back, low enough to see everything. [Mariana.c] clamps her palm over the wallet pinched between her cheeks and forgets how to breathe."
            Mariana.tc "Don't look down, señor. Don't look down. Nothing to see here."
            Mina.c "A smile is not a yes. I heard her. So did he."

            scene h293z33 with dissolve
            n "[Mina.c] gives them a cold look, her pen clicking once more."
            Mina.c "One of you is going to clean her hand with your mouth. I don't want a single drop left."
            Mina.c "You've got sixty seconds. Understood?"
            Mariana.c "Her hand. I'll do it. Sí... yes. Prometo."

            scene h293z34 with dissolve
            n "[Zoey.c] looks at [Mariana.c]. The cum on her fingers hangs between them like unfinished business. Neither of them moves."
            Zoey.tc "Okay... I can't say I like where this is going."
            Zoey.tc "But the mission comes first. We can't risk blowing our cover now."

            scene h293z35 with dissolve
            n "[Mariana.c] takes [Zoey.c]'s wrist like a hot plate coming off the fire. Careful. No dropping it."
            Mariana.c "{i}(whispering){/i} It's okay, mija. Let me."
            Zoey.tc "Sixty seconds. That's all. Then we can finally get the hell out of here."

            scene h293z36 with dissolve
            n "[Mariana.c] takes her time, carefully cleaning every trace from [Zoey.c]'s fingers. [Zoey.c] can't look away, her face burning."
            n "Behind them, [Charles.c] leans closer, his earlier grin returning with renewed appetite."
            Zoey.tc "Okay, [Mariana.c]. Part of me is impressed by your vacuuming skills. The other part is wondering how the hell I ended up here."
            Zoey.tc "Oh, right. The pen lady. One little click, and suddenly [Mariana.c]'s on cleanup duty."

            scene h293z37 with dissolve
            n "Apparently, the show worked a little too well. His cock is already hard again, and [Charles.c] wastes no time wedging himself between their thighs."
            Charles.c "Don't mind me, ladies."
            Zoey.tc "Seriously? AGAIN?!"

            scene h293z38 with dissolve
            n "His hand wanders lower, getting dangerously close to the wallet. [Mariana.c] freezes like a deer caught in headlights, every breath suddenly too risky."
            Mariana.tc "No, no, no. Not the wallet. Por favor, not the wallet."

            scene h293z39 with dissolve
            n "After licking every last drop from [Zoey.c]'s hand, [Mariana.c] keeps it all in her mouth, her cheeks puffed out like a chipmunk. [Charles.c] reaches up and gives one of her bulging cheeks an affectionate pat."
            Charles.c "Hey, now. Don't be greedy, gorgeous. Your friend earned that. Share it with her."
            Zoey.tc "...NO. NO FUCKING WAY."
            n "[Mariana.c] hesitates, her eyes meeting [Zoey.c]'s as she silently waits for her answer."
            Zoey.c "{i}(through gritted teeth){/i} Yes... [Mariana.c]. I'd like to get what I earned, please."
            scene h293z40 with dissolve
            n "[Zoey.c] and [Mariana.c] go down together, knees in the carpet, faces tight, eyes closed. The next part is already in [Mariana.c]'s mouth. They both know what they have to do."
            Zoey.tc "Fuck. I should've just licked it off my own hand. That would've been the less disgusting option."
            scene h293z41 with dissolve
            n "[Mariana.c] cups [Zoey.c]'s face in both hands. [Zoey.c] slowly opens her eyes. [Mariana.c]'s warm brown eyes meet hers, silently asking her to shut out everything else. {i}Just look at me.{/i}"
            Zoey.c "Okay. Deep breath. Think of it as sharing a bowl of ice cream. Just... without a spoon."
            scene h293z42 with dissolve
            n "[Mariana.c] leans closer, her hands still cradling [Zoey.c]'s face. Their lips meet, and she gently tilts her head, letting the kiss linger."
            n "From a distance, the tenderness between them could easily pass for a lovers' embrace."
            n "In reality, [Mariana.c] is carefully passing along what she's been holding. [Zoey.c]'s face does its best to remain neutral, but every passing second makes that look harder to maintain."
            Zoey.c "NOPE. NOT EVEN REMOTELY LIKE SHARING A BOWL OF ICE CREAM."
            n "[Zoey.c] tries to swallow as quickly as she can, but the sheer amount of cum overwhelms her, leaving her struggling to keep up."
            Zoey.c "OH MY GOD, IT'S TOO FUCKING MUCH!"
            call zvid147 from _call_zvid147
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z43 with dissolve
            n "Their chests press together as [Zoey.c] swallows, fast, like a kid taking cough syrup."
            n "Suddenly, the quiet corridor is broken only by [Zoey.c]'s soft, repeated gulps."
            Zoey.c "Jesus... I don't think I'll be hungry again for at least a week."
            n "One final gulp, and it's over. Another small sacrifice to keep the world from tipping into disaster."
            scene h293z44 with dissolve
            Charles.c "Now that... that is what I call teamwork."
            Charles.c "But I'd hate to miss what's underneath all that pretty fabric."

            scene h293z45 with dissolve
            n "[Mina.c] is already off greeting her next guest. Meanwhile, [Zoey.c] and [Mariana.c] remain on their knees, staring up at [Charles.c]."
            n "After everything they've been through, nothing has changed. He's still hungry for more, and the night seems to stretch on endlessly."
            Charles.c "Well, don't keep me waiting, ladies."
            Zoey.tc "At this rate, we'll be here until fucking Christmas."
            call zvid147a from _call_zvid147a
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z46 with dissolve
            n "Together they pull their tops aside, revealing their soft, heavy breasts in a clear invitation, hoping the sight will get [Charles.c] ready for another round."
            Charles.c "Beautiful. Absolutely beautiful."
            call zvid147b from _call_zvid147b
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z47 with dissolve
            n "[Charles.c] wraps a hand around his cock, already hard and ready for round three. Precum drips steadily from the tip as he flashes the girls a grin that says he's just getting started."
            Zoey.c "{i}(forcing a smile){/i} We're hoping this will be the last round, Mr. [Charles.last_name]!"
            Charles.c "The last round? You can't call it quits when the game gets interesting!"
            Zoey.tc "Of fucking course..."

            scene h293z48 with dissolve
            n "As he strokes himself, his cock keeps twitching and sputtering cum. Looks like it's hoping to find somewhere warm and cozy."
            n "Meanwhile, the girls begin peeling off their clothes, raising the temperature in the room with every passing second."
            Zoey.c "So, how's retirement treating you, Mr. [Charles.last_name]?"
            Charles.c "Can't complain. No more training schedules, no exhausting matches. Just good food, new experiences, and plenty of time to enjoy life."
            scene h293z49 with dissolve
            n "The last shoe slips off and lands beside the rest of their clothes. With that, the undressing is complete."
            n "Two naked women, one stolen wallet, and a long VIP corridor where the pink neon glows against the dark walls. One wrong move, one unfortunate angle, and this entire operation is going to fall apart."
            Zoey.c "Have you picked up any other hobbies since retiring?"
            Zoey.tc "Like kidnapping people or shooting them in the back?"
            Charles.c "I've gotten into collecting antiques. Old paintings, rare pieces... I've even met someone quite extraordinary along the way."
            Zoey.c "Oh? Someone special enough to make the antiques collection even more interesting?"
            Charles.c "You could say that."
            scene h293z50 with dissolve
            n "[Mariana.c] wraps her fingers around his cock, the skin hot and slick with precum under her palm as she strokes slowly."
            Zoey.tc "Well, that's not suspicious at all. He's definitely hiding something."

            call zvid148 from _call_zvid148
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z51 with dissolve
            Mariana.c "[Zoey.c], could you give me a hand here, mija?"
            Zoey.c "(With exaggerated enthusiasm) Yep. Can't wait to get my hands on Mr. [Charles.last_name]'s dick again..."

            scene h293z52 with dissolve
            Zoey.tc "Now, isn't that interesting? A horny retired football star who's suddenly developed a taste for antiques."
            Zoey.tc "Makes me wonder if his precious little collection has something to do with that military camp we barely escaped from."

            scene h293z53 with dissolve
            Zoey.tc "I have a feeling we've barely scratched the surface, considering how secretive these dickheads are."
            Zoey.tc "And the deeper I dig, the stickier this situation gets."
            Charles.c "Since you're so curious, why not give it a taste?"

            scene h293z54 with dissolve
            Zoey.c "Before that, how about a little deal, Mr. [Charles.last_name]? One juicy secret in exchange for a little extra attention."
            Charles.c "Hmm, I'm not sure about that."
            Zoey.c "You're talking to a random naked girl in the middle of a VIP hallway... practically waiting to suck your soul out through your dick."
            Zoey.c "Promise, I won't bite."
            Charles.c "Alright, fair enough. What the hell? You'll be hearing about it soon enough anyway."

            scene h293z55 with dissolve
            Charles.c "I'm thinking about getting into politics, and the person I mentioned earlier is helping me make it happen."
            Zoey.c "Wait, WHAT? Are you telling me I'm going to suck a future president's dick now?"
            Charles.c "Well, let's see how the campaign goes. But it's certainly possible."
            Zoey.tc "What a career milestone... for me."
            call zvid149b from _call_zvid149b
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z56 with dissolve
            Zoey.tc "The longer this night goes on, the more [Mina.c]'s words start to make sense."
            Zoey.tc "Maybe we're actually saving the world right now, and we don't even realize it."
            call zvid149 from _call_zvid149
            $ config.menu_include_disabled = False
            $ side_choice = False
            
            scene h293z57 with dissolve
            Zoey.tc "Okay, but why was his nickname on a list with a bunch of other nicknames at some secret military camp?"
            Zoey.tc "It's like I've got one piece of a thousand-piece puzzle, and no way to see the big picture without the other pieces."

            call zvid150 from _call_zvid150
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z58 with dissolve
            n "[Zoey.c] takes things a little further than planned, then remembers she's supposed to keep a low profile."
            Zoey.tc "Okay, maybe I should stop pushing my luck before he gets suspicious."

            call zvid151 from _call_zvid151
            $ config.menu_include_disabled = False
            $ side_choice = False
            #zvid151a
            scene h293z59 with dissolve
            n "Meanwhile, [Charles.c] lets his hand wander to [Mariana.c]’s breast, cupping its soft, full weight as he slowly rolls her nipple between his fingers. She covers his hand with her own, pressing it closer against her and keeping it exactly where she wants it."
            Mariana.c "Enjoying yourself, señor presidente?"
            Charles.c "Very much, actually."
            Mariana.c "Then just relax and let me take care of you."
            scene h293z60 with dissolve
            n "But his other hand slips around to her backside, giving it a squeeze dangerously close to the wallet."
            Mariana.c "Oh, crap! Not there, not there. We're going to get caught!"

            scene h293z61 with dissolve
            n "[Mariana.c] feels his fingertips nearing the wallet. Her eyes widen, her heart skipping a beat."
            Mariana.tc "That wallet has to go. NOW!"

            scene h293z62 with dissolve
            n "[Mariana.c] improvises a little magic trick: one distraction disappears, another takes its place. [Charles.c]'s cock is now trapped between her thighs, hopefully keeping his attention away from the wallet."
            n "Unfortunately, her little trick has one glaring flaw: both his hands are now firmly planted on her backside, and his cock is barely an inch away from the wallet."
            Zoey.tc "[Mariana.c]! What the hell?!"

            scene h293z63 with dissolve
            n "She strokes his cheek, dragging his attention back up to her face."
            Mariana.c "{i}(purring){/i}Careful, señor presidente. Those hands are going to make history someday."
            Charles.c "What happens if I'm not careful?"
            Mariana.c "Wouldn't want your first scandal before the election, cariño."

            scene h293z64 with dissolve
            n "Two hands, one twitching cock, one wallet dangerously close to disaster, and once again, everything is about to go to shit."
            n "[Zoey.c] narrows her eyes like a cat stalking her prey, waiting for the perfect moment to strike."
            Zoey.tc "Alright, steady hands. Avoid the cheeks, dodge the dick, and we're golden."

            scene h293z65 with dissolve
            n "In one quick motion, [Zoey.c] snatches the wallet free. At that exact moment, [Charles.c]'s cock springs back to life. Another split second and she would have been caught."
            Zoey.tc "Got it. FUCKING GOT IT!"
            scene h293z66 with dissolve
            n "Their victory lasts about as long as a snowflake in hell. At the far end of the corridor, [Mina.c] is already making her way back after entertaining another guest."
            scene h293z67 with dissolve
            n "[Zoey.c] goes rigid, the stolen wallet clutched in her hand like a ticking bomb. Without missing a beat, [Mariana.c] presses herself back against [Charles.c], keeping his attention firmly trapped between her thighs."
            Zoey.tc "Shit. Shit, shit, shit!"
            scene h293z68 with dissolve
            n "Out of hiding spots and running on pure panic, [Zoey.c] makes her ass the last safe deposit box in the building."
            Zoey.tc "Let's hope nobody tries to pick my pocket now."
            scene h293z69 with dissolve
            n "And to sell the act, [Zoey.c] gets right back to work, taking [Charles.c]'s cock into her mouth again while it remains nestled between [Mariana.c]'s thighs, as if she'd never stopped."
            Zoey.tc "Big smile. Everything's perfectly normal. Just another day at the office."
            #call zvid152 from _call_zvid152
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293z70 with dissolve
            Mina.c "Mr. [Charles.last_name]! I see the new girls are taking very good care of you."
            Charles.c "[Mina.c], where on earth have you been hiding these two? They're incredible."

            scene h293z71 with dissolve
            Charles.c "Tell [Pedro.c] they deserve a raise. Hell, give them two!"
            Mina.c "{i}(pleased){/i} I'll make sure [Pedro.c] hears about that."

            scene h293z72 with dissolve
            n "With [Mina.c] practically breathing down her neck, [Zoey.c] reaches back and gives the wallet a careful shove, pushing it further out of sight."
            Zoey.tc "Don't you dare slip now. I've sacrificed enough for this little heist."

            scene h293z73 with dissolve
            Mina.c "So, how are you finding your new workplace?"
            n "She looks up at [Mina.c] and flashes her a big, bright thumbs-up."
            Zoey.c "Five stars! I feel like I'm already changing the world!"
            Mina.c "{i}(narrowing her eyes){/i} Hm. Let's make sure it stays that way."
            scene h293z74 with dissolve
            n "[Mina.c] decides to supervise personally. She takes one side of [Charles.c], [Mariana.c] takes the other, and [Zoey.c] stays on her knees right in the middle."
            Mina.c "Mind if I join the party, Mr. [Charles.last_name]?"
            Charles.c "Oh, absolutely! The more, the merrier!"
            Zoey.tc "Yep, why the hell not? It's not like things could get any worse."
            scene h293z75 with dissolve
            n "[Zoey.c] keeps her hand busy and flashes [Charles.c] a customer-service smile, the kind that says 'Happy to help!' while the rest of her screams 'Nobody breathe!'"
            Zoey.tc "Next move? Don't move. Just keep smiling."
            call zvid153 from _call_zvid153
            $ config.menu_include_disabled = False
            $ side_choice = False
     
            scene h293z76 with dissolve
            n "[Mina.c] places a firm hand on the back of [Zoey.c]'s head. A moment later, [Mariana.c]'s hand joins hers, gentler and almost apologetic. Together, they guide [Zoey.c] back toward [Charles.c]."
            Mina.c "That's it, sweetheart. Make sure Mr. [Charles.last_name] gets the full VIP treatment."
            call zvid154 from _call_zvid154
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z77 with dissolve
            Zoey.tc "Let's see... a stolen wallet jammed in my ass, management watching my every move, and presidential meat in my mouth."
            Zoey.tc "If I don't get Employee of the Month after this, the whole system is rigged."
            call zvid155 from _call_zvid155
            $ config.menu_include_disabled = False
            $ side_choice = False

            scene h293z78 with dissolve
            n "All it takes is one little nudge from [Mariana.c] to bring [Charles.c]'s cock right back to [Zoey.c]'s throat."
            Zoey.tc "{i}(squeezing her eyes shut){/i} Love the teamwork, [Mariana.c]. Really feeling the support here."
            call zvid156 from _call_zvid156
            $ config.menu_include_disabled = False
            $ side_choice = False
            #zvid156a
            scene h293z79 with dissolve
            Mina.c "Looks like you could use a little extra attention, Mr. [Charles.last_name]. Shall we take care of that for you?"
            Charles.c "And what exactly did you have in mind?"
            Mina.c "I think you'll enjoy it more if I show you."
            scene h293z80 with dissolve
            n "Kneeling on either side of [Charles.c], [Mina.c] and [Mariana.c] let their tongues do the talking."
            n "Between [Mina.c] and [Mariana.c] taking care of his balls and [Zoey.c] handling the business up front, [Charles.c] has officially run out of reasons to complain."
            #call zvid157 from _call_zvid157
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293z81 with dissolve
            n "Wet, rhythmic slurping sounds fill the room as [Mina.c] and [Mariana.c] eagerly suck on [Charles.c]'s balls from either side."
            Zoey.c "Wonderful. A group project. Let's hope he doesn't ask for another round."

            call zvid158 from _call_zvid158
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z82 with dissolve
            Zoey.tc "Holy shit, I can feel his cock twitching in my mouth. He's really worked up."
            Zoey.tc "Don't worry, buddy. I've got you. Just keep your eyes off my ass."

            call zvid159 from _call_zvid159
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z83 with dissolve
            n "The future president looks like he's already winning by a landslide, and the campaign hasn't even started."
            Zoey.tc "Damn, his cock is practically radiating heat. I can taste his cum already. He's not going to last much longer."
            call zvid160 from _call_zvid160
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z84 with dissolve
            Charles.c "Wait, wait, wait! I've got an idea! All of you, get on all fours! Let me see those feet!"
            Zoey.c "{i}(coughing){/i} Our... FEET?"
            Mina.c "Mr. [Charles.last_name] has very... specific tastes."
            Mina.c "But we don't ask questions. We're just here to make him happy. Isn't that right, new girl?"
            Zoey.c "Uh-huh. Yeah. Absolutely."
            scene h293z87 with dissolve
            n "While everyone's focused on [Charles.c], [Zoey.c] quietly retrieves the wallet and slips it beneath the pile of their clothes, right beside her shoe. Finally, her ass can clock out."
            Zoey.tc "Okay, you stay right there. Don't move until the coast is clear."
            scene h293z85 with dissolve
            n "[Charles.c] finds himself surrounded by exactly what he asked for: pretty feet up front and three lovely asses stealing the show behind them."
            Charles.c "Oh, this is perfect. Keep those pretty feet right where they are."

            call zvid161 from _call_zvid161
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h293z86 with dissolve
            n "Six pretty feet begin to dance slowly around [Charles.c]’s cock, toes flexing and brushing lightly against his shaft and balls in soft, teasing touches. "
            n "He can’t decide where to look, his eyes jumping from one pair to another as his cock throbs harder with every little contact."
            #call zvid162 from _call_zvid162
            #$ config.menu_include_disabled = False
            #$ side_choice = False

            scene h293z88 with dissolve
            Charles.c "Here it comes... here it COMES!"
            n "All that teasing and friction finally catch up with [Charles.c]. He's seconds away from an explosive finish."
            Zoey.tc "Finally! And for the love of God, let this be the last round."
      
            call zvid163 from _call_zvid163
            $ config.menu_include_disabled = False
            $ side_choice = False
            
            scene h293z89 with dissolve
            n "The fuse finally runs out. [Charles.c] erupts, sending thick ropes of cum sailing through the air toward [Zoey.c]'s feet."
            Zoey.c "Holy... that's one hell of a load."
            Charles.c "HHHNNNGH... AAAAAH!"
            #call zvid164 from _call_zvid164
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h293z90 with dissolve
            Zoey.tc "As flattered as I am to have presidential cum on my feet, once I find [Rachel.c], I'm not leaving the shower for at least a week."
            n "[Charles.c] is starting to look like Santa on Christmas morning, handing out sticky little presents. [Mina.c] watches eagerly, hoping she's next on his list."
            Mina.c "And don't forget your favorite, Mr. [Charles.last_name]."
            scene h293z92 with dissolve
            n "Another thick stream of cum suddenly heads [Mina.c]'s way. Judging by her expression, she couldn't be happier."
            Charles.c "TAKE IT! AHHHH!"
            scene h293z93 with dissolve
            Mina.c "Thank you, Mr. [Charles.last_name]. Very generous of you."
            n "Two down, one to go. [Charles.c] clearly isn't ready to wrap things up, and [Mariana.c] is next on the menu."

            scene h293z94 with dissolve
            Charles.c "OH, FUCK! HERE IT COMES... AAAAAH!"
            n "Another big load heads straight between [Mariana.c]'s tits. The retired football star looks younger with every passing round. Energetic, relentless, and seemingly unstoppable."
            scene h293z95 with dissolve
            n "Looks like [Charles.c] has secured two votes out of just three people in the room. Now that's a landslide."
            scene h293z96 with dissolve
            Zoey.c "Thanks for all the lovely presents, Mr. [Charles.last_name], but [Mariana.c] and I really should get going. Hope you understand."
            scene h293z97 with dissolve
            n "Before [Zoey.c] can finish her polite little farewell, [Charles.c] has one last gift to give. His final shot lands right in [Zoey.c]'s eyes, abruptly turning her goodbye into a very messy blackout."
            Zoey.c "ARE YOU...!?"
            scene h293z98 with dissolve
            n "Seeing murder in [Zoey.c]'s eyes, [Mariana.c] gently takes her hand and gives it a reassuring squeeze, silently reminding her to stay focused on the mission."
            Zoey.tc "...The wallet. Right. Focus on the wallet. Not murder. Breathe."
            scene h293z99 with dissolve
            Charles.c "[Mina.c], I don't say this lightly, but that was the best night I've had since the championship."
            Charles.c "Please pass my gratitude along to Mr. [Pedro.last_name]. I certainly hope these two lovely ladies will be here again during my next visit."
            scene h293z100 with dissolve
            Mina.c "Of course, Mr. [Charles.last_name]. Anything for you."
            Mina.c "I'll make sure Mr. [Pedro.last_name] hears how much you enjoyed your evening."
    scene h294a with dissolve
    n "Once [Charles.c] makes his way toward the exit, [Mina.c] turns to the two women, a thick stack of bills neatly bundled in her hand."
    Mina.c "Mr. [Charles.last_name] was very... generous tonight."
    Mina.c "And I thought you two deserved a little something for your trouble."
    scene h295 with dissolve
    n "She peels off a single bill and holds it out between two fingers."
    Mina.c "Here you go, sweetheart. Don't spend it all at once."
    scene h296 with dissolve
    n "[Zoey.c] studies the lonely bill, trying to imagine what it could possibly buy her. Even her imagination can't stretch it very far."
    Zoey.c "Careful, [Mina.c]. Don't bankrupt the place with all that generosity."
    
    scene h297 with dissolve
    Mina.c "First night and already expecting a fortune? Don't get ahead of yourself, sweetheart."
    Mina.c "Mr. [Charles.last_name] was kind enough to leave you two a little extra. That's more than most newcomers get."
    Mina.c "Now, if you'll excuse me, I have other clients to attend to."
    Mina.c "Get some rest. And if you ever feel like making a little extra money, you know where to find us."
    call screen transition_screen(_("LATER THAT NIGHT. OUTSIDE THE CLUB.")) with dissolve
    scene h298 with dissolve
    n "The moment they step outside, the cold night air hits them like a breath of freedom. They waste no time making their getaway, practically looking over their shoulders like two criminals fleeing a crime scene."
    n "Their little heist couldn't have gone better."
  
    scene h299 with dissolve
    Zoey.c "Okay, okay, we're in the clear now."
    Zoey.c "Time to find out what this dickhead was hiding."
    scene h300 with dissolve
    n "She flips the wallet open. An ID card stares back at her."
    Zoey.c "Alright, let's see what we've got..."
    Zoey.c "[Charles.full_name]. Thirty-two. Single."
    Zoey.c "Well, so far, nothing particularly interesting."
    Zoey.c "Here, take a look."

    scene h301 with dissolve
    n "[Mariana.c] takes the card and gives [Charles.c]'s smug little grin a closer look."
    if take_lead:
        Zoey.c "Okay, I think I've got something. Remember that presidential crap he mentioned? Looks like someone's giving him two and a half million to fund a political campaign."
        Zoey.c "It's from Hedonterra. Strange. Didn't know science companies were in the business of funding politicians."
        Mariana.c "Two and a half million... All this political business... Something smells fishy, no?"
        Zoey.c "Yep. Very fishy."
    else:
        Zoey.c "Okay, I think I've got something. Looks like someone's giving him two and a half million dollars to fund a political campaign."
        Zoey.c "It's from Hedonterra. Strange. Didn't know science companies were in the business of funding politicians."
        Mariana.c "Two and a half million... All this political business... Something smells fishy, no?"
        Zoey.c "Yep. Very fishy."

    scene h302 with dissolve
    n "A couple of credit cards. A gym membership. A Polaroid with a lipstick kiss stamped on it. And a folded letter tucked away inside. The wallet is finally spilling its secrets."
    n "[Zoey.c] unfolds the letter and begins to read."
    Zoey.tc "'Hey handsome...'"
    Zoey.tc "Come see me at the mansion when you get a chance. I've got something special waiting for you."
    Zoey.tc "And about the other matter... I hope what I sent over was enough."
    Zoey.tc "If not, don't worry. I'm sure we can work something else out."
    Zoey.tc "Kisses, C."
    n "She pauses, her eyes lingering on the last few lines."
    Zoey.tc "An address, a secret girlfriend, and a suspicious love letter. Now we're getting somewhere."
    
    scene h303 with dissolve
    Zoey.c "Jackpot!"
    Zoey.c "Well, well. Looks like our football star has a secret girlfriend."
    Mariana.c "A secret girlfriend?"
    Zoey.tc "'You know where to find me. C...' Hmm. That's quite a few tattoos. Wonder what her story is..."
    
    scene h304 with dissolve
    Zoey.c "Here, take a look."
    Zoey.c "Seems like [Charles.c] was sneaking around with someone."
    Zoey.c "There's some kind of love letter here, and an address underneath. It's only a three-hour drive from here."
    Zoey.c "This is it, [Mariana.c]. We finally have a lead."

    scene h305 with dissolve
    Mariana.c "Ay, finally! We have somewhere to start!"
    Mariana.c "But it's too late to go chasing addresses tonight, mija. Let's get some sleep. We'll make a plan in the morning."
  
    scene h306 with dissolve
    Zoey.c "No. No more waiting, no more plans, and no more pretending that getting some sleep will magically solve everything."
    Zoey.c "I'm getting my gun and going after [Rachel.c]. Tonight."

    scene h307 with dissolve
    n "She rushes down the street at a furious pace, every step carrying the weight of two weeks of unanswered questions, the wallet clenched in her fist."
    Mariana.c "[Zoey.c]! Wait! ¡Espérame!"
    scene h308 with dissolve
    n "Back home, [Zoey.c] peels off the club outfit like it's radioactive, her mind still miles away."
    Zoey.tc "...Hang on a little longer, Rach... I'm coming."

    scene h309 with dissolve
    play sound "audio/sfx/door3.ogg"
    n "The door creaks open. [Mariana.c] sneaks inside, one hand shielding her eyes, the other pointing toward the wardrobe, careful not to set off the storm standing in the room."
    Mariana.c "Um, [Zoey.c]? ¿Puedo entrar? I need to get something from your wardrobe."


    scene h310 with dissolve
    Zoey.c "Look, [Mariana.c]. I know you're going to try to talk me out of this."
    Zoey.c "But [Rachel.short_name] is out there. Somebody took her. She's alone, and she's scared, and she's probably hurt. And every hour I sit here, she's still out there."
    Zoey.c "I have to find her. And I have to find out who's behind all this."
    scene h311 with dissolve
    Mariana.c "Talk you out of it? Ay, no, mija."
    n "[Mariana.c] pulls the wardrobe open and starts rummaging through it."
    Mariana.c "I'm coming with you. We're going to save your friend together. [Rachel.c], ¿sí? That's her name?"
    Zoey.c "{i}(softly){/i} Yeah. That's her name."
    scene h312 with dissolve
    n "[Mariana.c] pulls a worn leather jacket off a hanger and holds it out."
    Mariana.c "First, you're putting this on. It's cold outside, and I don't need you catching a cold on top of everything else."
    Mariana.c "Second, tell me your plan."

    scene h313 with dissolve
    Zoey.c "The plan's simple. We take the gun, go to that address, and I shoot until somebody tells me where [Rachel.c] is."

    scene h314 with dissolve
    Mariana.c "Okay, slow down, cowgirl."
    Mariana.c "That's not a plan. That's a funeral with extra steps."
    Mariana.c "Why don't we call the cops instead, ¿sí?"
    
    scene h315 with dissolve
    n "[Zoey.c] shrugs on the jacket, keeping her back to [Mariana.c]."
    Zoey.c "The cops? Are you serious?"
    Zoey.c "The people who took her were wearing real military uniforms, [Mariana.c]. Real guns. And they weren't afraid to use them."
    Mariana.c "What do you mean military uniforms?"
    Zoey.c "Let's just say their idea of a warm welcome involves a lot of bullets."

    scene h316 with dissolve
    Zoey.c "We'll go there, find this mystery woman, and have a nice little chat about [Rachel.c]. Preferably one where she does most of the talking."
    n "[Zoey.c] reaches for the revolver, the final piece of her little conversation kit."

    scene h317 with dissolve
    Mariana.c "{i}(sighing){/i} Ay, Dios mío... Fine, no cops. But how do we get there? It's the middle of nowhere, and no buses run this late."
    Zoey.c "Don't worry. I've got an idea."
    Zoey.c "Just follow me."
    scene h318 with dissolve
    n "The city feels almost abandoned at this hour. A few distant streetlights struggle against the darkness as [Zoey.c] walks ahead, a small key spinning lazily around her finger."
    Mariana.c "So where exactly are we going?"
    Zoey.c "You'll see. We're almost there."
    scene h319 with dissolve
    n "They crouch in front of a battered garage door in a dimly lit alley, a single red bulb buzzing overhead."
    Zoey.c "Here we are."
    Mariana.c "Mija... we're not stealing anything, are we? I almost got arrested once already this year. There was a horse involved. Don't ask."
    Zoey.c "Steal? Pfft. Of course not. This is my dad's garage. And this is his key."

    scene h320 with dissolve
    n "Inside, the stale air carries the smell of motor oil and years of accumulated dust."
    n "Tools line the pegboards beneath faded posters from an era long gone. An ancient calendar hangs crookedly on the wall, its pages curling at the edges."
    Zoey.c "When I was a kid, I wanted roller coasters, cotton candy, the whole amusement park experience. You know, normal little girl stuff."
    Zoey.c "But Dad kept dragging me here instead, convinced I was having the time of my life. Spoiler alert: I wasn't."
    Zoey.c "He'd spend hours rambling about motorcycles, carburetors, and all that 'manly stuff,' while I was just sitting there wondering when I could go home and dye my hair."
    Zoey.c "Considering I have no friends and terrible social skills, I'm definitely blaming him for this."
    Zoey.c "Still, I have to give him credit. He taught me more about bikes than I ever wanted to know. Never thought I'd actually need any of it until tonight."

    scene h321 with dissolve
    n "She grips the dusty cover and pulls it away in one swift motion. A cloud of dust swirls through the dim garage."
    Zoey.c "Ta-daaa!"
    n "Beneath it rests an aging motorcycle, its faded paint and scratched frame bearing the marks of years gone by. Worn, perhaps, but far from forgotten."
    Mariana.c "Ay, Dios mío! It's beautiful!"

    scene h322 with dissolve
    Mariana.c "But... mija. Do you actually know how to drive this thing?"
    Zoey.c "Of course I do. Dad showed me. Like, twice. When I was fourteen."
    Mariana.c "Oh, sí. Very reassuring."

    scene h323 with dissolve
    n "A metallic clink breaks the garage's stillness as [Zoey.c] picks up an open-end wrench, a small grin tugging at her lips."
    Zoey.c "All she needs is fresh oil and some gas. Then we're good to go."
    Zoey.c "Why don't you look around while I take care of this? Ten minutes, tops."

    scene h324 with dissolve
    n "[Mariana.c] wanders along the wall, studying the faded photos pinned there, until one catches her eye. She points to it."
    Mariana.c "Oh! Is this your papá? When he was young?"
    Zoey.c "{i}(not looking up){/i} Yep. He had some crazy hair back then."
    Zoey.c "Honestly, I can't decide which of his haircuts was the worst. But my vote goes to the eighties. Definitely the eighties."
    Zoey.c "I still don't know how Mom fell for him with hair like that. Guess love really was blind back then."
    Mariana.c "So, has your family always been in the restaurant business?"
    scene h325 with dissolve
    Zoey.c "Not exactly. Dad used to say he did some kind of delivery work back then. Whatever that meant. I never really got a straight answer."
    Zoey.c "Mom's a different story. Whenever I ask about her past, she shuts down. Her whole mood changes, and suddenly we're talking about something else."
    n "[Zoey.c] is already elbow-deep in the engine, searching for the oil cap with grease-stained fingers."
    Zoey.c "Okay... this looks important. Better not touch. And this one... no idea."
    scene h326 with vpunch
    n "One confident twist. One very wrong bolt."
    n "The engine retaliates with a powerful gush of black oil, right across her face."
    scene h327 with dissolve
    n "While chaos unfolds on the other side of the garage, [Mariana.c] remains happily distracted by the old photographs."
    Mariana.c "Ay, the eighties. Big hair, loud music, everybody dancing... It must have been so cool to live back then, no?"
    scene h328 with dissolve
    n "She turns around. Whatever she was about to say dies on her lips."
    Mariana.c "...Ay, Dios mío. [Zoey.c]... what happened to your face?"

    scene h329 with dissolve
    n "[Zoey.c] stands there, black from her forehead to her fingertips, blinking two very white eyes."
    Zoey.c "Okay, NO panic. We're just going to need a few more minutes."
    Zoey.c "I know which bolt NOT to touch now, so we're good."
    call screen transition_screen(_("FIVE HOURS LATER...")) with dissolve

    scene h330 with dissolve
    n "[Mariana.c] has all but melted onto the garage floor, surrounded by scattered old magazines. She's exhausted every last page. Twice."
    n "Across the room, the motorcycle continues to win the argument. Every few seconds, a metallic clink is followed by another creative variation of 'FUCKING HELL!' from [Zoey.c]."

    scene h331 with dissolve
    Zoey.c "Okay. Okay. Everything's in place. Everything's tight. Everything's... probably fine."
    n "[Zoey.c] gives the motorcycle a final motivational speech before climbing onto it."

    scene h332 with dissolve
    n "She swings a leg over the seat, squeezes her eyes shut, and grips the handlebars like her life depends on it."
    Zoey.c "Okay. Here goes nothing."
    Zoey.c "Come on... please work this time. Please, you piece of shit. PLEASE!"

    scene h333 with dissolve
    n "She twists the throttle. The engine coughs. Sputters. And then ROARS to life, belching a fat cloud of smoke out the back."

    scene h334 with dissolve
    Zoey.c "FUCK YES!"
    Zoey.c "OH, YOU BEAUTIFUL PIECE OF SHIT!"
    Zoey.c "THANK YOU, GOD! THANK YOU!"

    scene h335 with dissolve
    n "[Mariana.c] practically launches herself off the floor and throws her arms around [Zoey.c], grease and all."
    Mariana.c "Look at you, mija! You did it! I'm so proud of you!"

    scene h336 with dissolve
    n "She cups [Zoey.c]'s cheek in one hand and pulls a pack of tissues out of her pocket with the other."
    Mariana.c "But first, let's get you cleaned up. Right now, you look like the motorcycle's evil twin!"
    Zoey.c "Well, at least one of us is finally running."

    scene h337 with dissolve
    n "[Mariana.c] attacks the grease on [Zoey.c]'s face with a little too much enthusiasm."
    Zoey.c "Ow! Ow. Okay. Ow."

    scene h338 with dissolve
    Mariana.c "There. Beautiful again."
    Mariana.c "Now let's go find your [Rachel.c]."

    scene h339 with dissolve
    n "[Zoey.c] takes the handlebars while [Mariana.c] climbs on behind her, holding tight around her waist. The motorcycle rumbles down the narrow alley, breaking the stillness of the early morning as pale sunlight begins creeping over the rooftops."
    call screen transition_screen(_("EARLY MORNING. THE HIGHWAY TO BUSHFIELD COUNTY.")) with dissolve
    scene h340 with dissolve
    n "The city is now little more than a distant smudge on the horizon. Ahead, the road stretches beneath a wide, cloudless sky, with the morning sun warming the asphalt."
    n "For once, neither of them has anything to say. They're too busy enjoying the ride, grinning behind their sunglasses."

    scene h341 with dissolve
    n "The faster they go, the higher [Mariana.c]'s skirt climbs. At this rate, it will reach the speed limit before they do."
    scene h342 with dissolve
    n "[Mariana.c] wraps her arms even tighter around [Zoey.c]'s waist, as if that alone could keep them from flying off the bike."
    
    scene h343 with dissolve
    Mariana.c "{i}(shouting over the wind){/i} [Zoey.c]?! Aren't we going a little fast?!"
    scene h344 with dissolve
    Zoey.c "Nope! We have to keep the engine happy. Too slow, and she'll start choking!"
    Mariana.c "¡Dios santo! Next time, we're taking a taxi!"
    scene h345 with dissolve
    n "[Zoey.c] flashes a wicked grin and gives the throttle another twist."
    scene h347 with dissolve
    n "By the side of the highway, a little spider sits on a rock, minding its own business. Nearby, a police pickup truck is parked in the shade, half-hidden behind a building."
    scene h348 with dissolve
    n "The motorcycle roars past at a hundred miles an hour, sending a powerful gust of wind across the roadside. The little spider scurries off its rock and disappears on the other side."
    scene h350 with dissolve
    n "In the truck, somebody spits out his coffee. Moments later, the engine roars to life, and the pickup surges onto the highway in pursuit."
    scene h351 with dissolve
    n "Red and blue lights flicker in the rearview mirror, growing brighter as a police siren tears through the morning air."
    Mariana.c "[Zoey.c]! That's the police! Please tell me you have a plan!"
    Zoey.tc "Okay, let's see... no license, no registration, a loaded gun, and a stolen motorcycle. Well... borrowed. We are really overachieving today."
    Zoey.tc "I could pull over, have a nice little chat with the sheriff, and possibly end up in a prison cell... or I could turn this little joyride into a full-blown getaway."
    menu:
        "Floor it.":
            scene h352n1 with dissolve
            Zoey.c "Hang on tight!"
            Mariana.c "[Zoey.c!u], NO!"
            n "[Zoey.c] glances at the rearview mirror, then cranks the throttle wide open."
            scene h352n2 with dissolve
            n "The motorcycle lets out a furious howl and lunges forward, its tailpipe belching a thick cloud of smoke."
            n "The once-quiet highway now echoes with roaring engines, screaming sirens, and the thunder of a high-speed chase."
            scene h352n3 with dissolve
            n "But the truck is catching up, inch by inch, its headlights growing larger in the rearview mirror."
            Zoey.tc "Okay, brain think! We need a plan. A good one. Preferably one that doesn't involve handcuffs or a body bag."
            scene h352n4 with dissolve
            n "[Zoey.c]'s brain wastes no time replacing one terrible idea with another."
            n "[Zoey.c] steers the motorcycle off the road. Unfortunately, the police car follows right behind her, proving that even her worst ideas have loyal followers."
            scene h352n5 with dissolve
            n "The dirt road quickly turns into a minefield of jagged rocks. [Zoey.c] steers through the gaps while [Mariana.c]'s skirt flaps wildly behind her like a white flag of surrender."
            scene h352n6 with dissolve
            n "The police truck attempts to follow, but its off-road ambitions quickly meet reality. One boulder is all it takes to leave it stranded, its tires clawing desperately at the dirt but gaining no traction."
            scene h352n7 with dissolve
            Mariana.c "Oh my God! They're stuck! [Zoey.c], look!"
            Zoey.c "Yep! That's what happens when you mess with a genius!"

        "Pull over.":
            scene h352s1 with dissolve
            n "[Zoey.c] finally gives up and pulls over. The police truck swings around and parks right in front of them, as if making absolutely sure they don't change their minds."
            Zoey.tc "Okay, act normal. Just two perfectly innocent girls out for an early morning motorcycle ride. Nothing suspicious going on here."
            scene h352s2 with dissolve
            n "A man steps out of the truck, his face shaded by a cowboy hat and his eyes hidden behind mirrored sunglasses. If suspicious were a profession, this guy would be employee of the month."
            scene h352s3 with dissolve
            Sheriff "Mornin', ladies."
            Sheriff "Name's Duke N. Ballsack. Sheriff of Bushfield County."
            Zoey.tc "...I'm sorry. His name is WHAT?"
            Sheriff "Now, do y'all have any idea how fast you were goin' on my road?"
            Sheriff "From where I was sittin', it looked like the devil himself was chasin' you."
            scene h352s4 with dissolve
            n "[Calysta.c] appears beside him in a flicker of darkness, casually draping herself over his shoulders like a luxurious fur stole."
            Calysta.c "Oh, my. What a handsome sheriff. And here I was, thinking I'd gone unnoticed."
            Calysta.c "Also, 'Ballsack'? I like him already."
            scene h352s5 with dissolve
            Zoey.c "Morning, Sheriff... Ballsack. Lovely name, by the way. We're just on our way to visit our sick aunt. Very sick. Like, emergency-room sick."
            Zoey.c "So... is there a problem?"
            n "Behind her, [Mariana.c] flashes a smile so fake it deserves its own police interrogation."

            scene h352s6 with dissolve
            Sheriff "A sick aunt, huh? Sure. And I'm a damn astronaut."
            Sheriff "Y'all on drugs or somethin'? Your eyes look funny. Lemme see a license and registration."
            Zoey.c "We, uh... left them at home."
            Sheriff "'Course you did."

            scene h352s7 with dissolve
            n "Then the sheriff spots the revolver tucked into [Zoey.c]'s skirt. Her cover story is officially on life support."
            scene h352s8 with dissolve
            n "And just like that, their little family emergency takes a very sharp turn toward an actual emergency."
            Sheriff "HANDS! Let me see 'em! Both of y'all, off the bike, NOW!"
            scene h352s9 with dissolve
            Zoey.c "Whoa, whoa! Are you fucking kidding me?! We're not criminals!"
            Sheriff "Yeah, yeah. We'll see about that, missy."
            scene h352s10 with dissolve
            Sheriff "Hands on the truck. Spread 'em. Wide."
            n "Two women. One stolen motorcycle. One loaded gun. And a growing list of things they simply can't explain to the county sheriff."
            scene h352s11 with dissolve
            n "He steps behind [Zoey.c], keeping his gun trained on her as he pulls the revolver from her skirt."
            Sheriff "Well, ain't that somethin'. A little lady with a big surprise."

            scene h352s12 with dissolve
            Zoey.c "Can't a girl carry a weapon to protect herself?"
            Sheriff "Course you can, long as you've got a valid permit for it. But you ain't got one, do ya?"
            scene h352s13 with dissolve
            n "He flips open the cylinder and lets out a long, low whistle."
            Sheriff "Well, well. Fully loaded and ready to dance."
            scene h352s14 with dissolve
            Sheriff "Speedin' like maniacs. No license. No registration. Unregistered firearm. Y'all fixin' to go collect a debt or somethin'?"
            Sheriff "Way I see it, you're either drug addicts, or you're drug dealers. Can't be both at the same time."
            Zoey.c "That's some top-notch police work. Accuse us of every crime you can think of and hope something eventually sticks!"
            Zoey.c "How many times do I have to say it?! We're not criminals! WE DON'T HAVE ANY DRUGS!"
            Sheriff "We'll see about that, missy. Regulations say I gotta do a full search. Every pocket. Every crevice. Every... hole."
            Sheriff "We can get it done here, nice and quick, or you can come down to the station and have it handled there. Which works for y'all?"
            Harmony.c "Did he just say 'every hole'? Did a police officer just say that out loud?"
            Calysta.c "Oh, I'm keeping this one."
            menu:
                "Bluff. Drop a scary name.":
                    $ z05_sheriff_bluff = True
                    scene h352s15n1 with dissolve
                    n "[Zoey.c] straightens up, turns around, and steps right into the sheriff's personal space."
                    Zoey.c "Sheriff. Do you like your job?"
                    Sheriff "{i}(narrowing his eyes){/i} I do. What of it?"
                    scene h352s15n2 with dissolve
                    n "She rests a hand against his chest. Gentle. Almost friendly."
                    Zoey.c "A man who knows so much about drugs... I bet you've heard of a man named [Victor.c]."
                    n "Under the sunburn, the sheriff's face goes a little pale."
                    scene h352s15n3 with dissolve
                    n "She leans closer, both hands resting on his shoulders. Her voice drops to a quiet, confidential whisper."
                    Zoey.c "He's my uncle. Uncle [Victor.c]. Nice guy. Very generous. Always making sure the local police have a little extra in their budget."
                    Zoey.c "Let us go, give me my gun back, and I'll tell him what a charming, professional sheriff you are. I'm sure he'll find some way to thank you."
                    Zoey.c "But if you insist on making this difficult... well, Uncle [Victor.c] has a long memory. And people who disappoint him tend to find their opportunities around here drying up rather quickly."
                    Zoey.c "So, Sheriff Ballsack... are we walking away as friends, or am I about to make your morning very interesting?"
                    scene h352s15n4 with dissolve
                    n "She holds out her hand, palm up, and smiles sweetly. The sheriff hesitates. A bead of sweat trickles down from under his hat."
                    scene h352s15n5 with dissolve
                    Sheriff "{i}(clearing his throat){/i} Well, now. No need to bother your uncle with somethin' this... minor."
                    n "He places the revolver in her palm."
                    Zoey.c "Smart choice, Ballsack."
                    Sheriff "Y'all have a nice day. Drive safe. And give [Victor.c] my best."
                    Zoey.c "Of course. I'll tell him you were very cooperative."

                    scene h352s15x19yes38 with dissolve
                    n "The sheriff scrambles into his truck and tears off, leaving the two women in a cloud of dust, their skirts fluttering in his wake. The revolver glints in [Zoey.c]'s hand."
                    scene h352s15x19yes39 with dissolve
                    Mariana.c "Uncle [Victor.c]?! Mija, who on earth is [Victor.c]?!"
                    Zoey.c "{i}(shrugging){/i} Just a local psychopath Dad happens to owe money to."
                    Mariana.c "Every time I think your life can't get any crazier, you prove me wrong."
                "Get the search over with.":
                    scene h352s15x1 with dissolve
                    Zoey.c "Fine! FINE. Search us. But when you're done, we walk. No arrests, no paperwork. Got it?"
                    Mariana.c "We agree, señor. Just make it quick, por favor."
                    Sheriff "Well, ain't y'all sweethearts when you wanna be. Now, let's get this search done proper."
                    scene h352s15x2 with dissolve
                    n "The sheriff crouches behind them as they lean over the truck bed, taking his sweet time looking them over. A little too much time for a routine search."
                    Sheriff "Gonna have to be a little more thorough now. Can't have anything slipping past me."
                    Zoey.c "Could you just hurry up? You're making this whole thing weirder than it needs to be."
                    scene h352s15x3 with dissolve
                    n "He slips his fingers beneath the waistband and slowly eases the skirt down, letting the fabric glide over her hips."
                    Sheriff "I already found one surprise on you, missy. Makes me wonder what else you're hiding."
                    Zoey.c "I'M NOT HIDING ANY—! Ugh! Just get it over with! I've got places to be!"
                    Sheriff "Funny how folks with nothin' to hide are always in such a hurry."
                    scene h352s15x4 with dissolve
                    n "Then he grabs a generous handful of her backside."
                    Sheriff "You'd be mighty surprised what folks try to smuggle through the ol' back door, missy."
                    Sheriff "They all think they're clever, sneakin' things past the law. But they ain't foolin' old Duke N. Ballsack!"
                    Zoey.c "Yeah, I feel safer already. Nothing like having a world-class detective breathing down my ass. Literally."
                    scene h352s15x5 with dissolve
                    n "And then her panties go down, too."
                    Sheriff "Ain't all traffic stops and shiny badges, missy. Sometimes you gotta reach into places even a flashlight wouldn't wanna visit."
                    Zoey.c "Yep. A real hero, risking it all one pair of panties at a time."
                    scene h352s15x6 with dissolve
                    Zoey.c "So, am I free to go, Sheriff Ballsack, or is my ass still under investigation? Because we're kinda in a hurry here!"
                    scene h352s15x7 with dissolve
                    Sheriff "Easy there, missy. Justice ain't fast food. You can't just order it and expect it pronto."
                    scene h352s15x8 with dissolve
                    n "He pulls a flashlight from his belt and tosses it into the air with a flourish."
                    Sheriff "Stolen bike, illegal gun, reckless drivin'. Y'all are rackin' up quite the collection. Can't exactly give a case like this a half-assed search."
                    scene h352s15x9 with dissolve
                    n "And catches it. One-handed. He looks extremely pleased with himself."
                    Sheriff "A case this juicy deserves the whole nine yards, don't ya think, missy?"
                    scene h352s15x10 with dissolve
                    n "Unfortunately, the morning sun is behind him, casting his rather impressive shadow right over the very spot he's trying to inspect."
                    Sheriff "Funny thing about darkness. All it takes is a little light to expose what's hidin' in there."
                    scene h352s15x11 with dissolve
                    n "So he clicks the flashlight on and takes a much closer look. Way, way closer."
                    Sheriff "Then it'll spill all its secrets like a sinner at Sunday confession, missy."
                    scene h352s15x12 with dissolve
                    n "He wedges the flashlight between his teeth, freeing both hands for a more... thorough inspection."
                    Sheriff "{i}(mumbling around the flashlight){/i} Mm-hmm. Mm-hmm."
                    scene h352s15x13 with dissolve
                    Zoey.c "So... Ballsack, find what you're looking for yet?"
                    Sheriff "Hard to say without a hands-on inspection, missy. But from what I can see, nothin' suspicious so far."
                    Sheriff "Now, let's see what your friend's been hidin' from me."
                    Mariana.c "No hiding, señor. You go ahead."
                    scene h352s15x14 with dissolve
                    n "He moves on to [Mariana.c], slowly sliding her skirt down."
                    Sheriff "Looks like this one's got a little more real estate to search."
                    scene h352s15x15 with dissolve
                    n "Her panties follow, and the sheriff lets out a low whistle, as though he's just discovered a whole new stretch of country."
                    Sheriff "Well, I'll be. That's a whole lotta ground to cover. Good thing I ain't afraid of a little fieldwork."
        
                    scene h352s15x16 with dissolve
                    n "He takes hold of her thighs with both hands like a man inspecting a melon at the market."
                    Sheriff "Just like my daddy always used to say, you never know what you'll find till you start diggin', darlin'."
                    scene h352s15x17 with dissolve
                    n "And then he gets down to business with his trusty flashlight."
                    Mariana.c "Señor. Find anything interesting? Treasure? Gold?"
                    Sheriff "Ain't spotted any treasure just yet, darlin'. Might have to look a little closer."

                    scene h352s15x18 with dissolve
                    n "At last, he straightens up. [Zoey.c] and [Mariana.c] quickly cover themselves with their hands, both looking up at Ballsack to see what comes next."
                    Sheriff "Well. Y'all look clean. On the outside, anyhow."
                    Zoey.c "ON THE OUTSIDE?! We're practically half-naked already!"

                    scene h352s15x18a with dissolve
                    n "He holds up the revolver, suddenly very serious."
                    Sheriff "Now, carryin' a loaded weapon and ridin' a motorcycle without a license are already a couple of red flags. I gotta make sure you two are upstandin' citizens."
                    Sheriff "My daddy always used to say, 'Son, if you want a job done right, you gotta get your hands dirty.'"
                    Zoey.c "Yeah, your daddy sounds like a real character. Should I be worried about the rest of your family?"
                    Sheriff "Now, if y'all don't mind, I'd like to finish my search. You both still alright with that?"
                    scene h352s15x19 with dissolve
                    Zoey.tc "Great. Now we've got ourselves a full-blown detective, and apparently he won't let us go until he's satisfied."
                    Zoey.tc "[Charles.c] has probably figured out his wallet's gone by now. Meanwhile, I'm stuck at a roadside comedy show with Sheriff Ballsack. [Rachel.c], please don't get into any more trouble before I get there."

                    scene h352s15x19yes1a with dissolve
                    Harmony.c "Why don't you rattle his cage a little? Let's see how tough he is when he's the one sweating."
                    Harmony.c "While you were snooping around in my memories, I got a peek at yours, too. Remember that big mafia guy your parents owe money to?"
                    Harmony.c "And seeing how Sheriff Ballsack seems awfully interested in drugs, I'd bet he knows a few people in that business. Maybe dropping a certain name would make him a little less enthusiastic about his search."
        
                    scene h352s15x19yes1b with dissolve
                    n "[Calysta.c] drapes an arm around [Harmony.c]'s shoulders. [Harmony.c] looks like she'd rather be hugged by a cactus."
                    Calysta.c "Or, darling, you could simply give the nice lawman what he wants."
                    Calysta.c "Men like him are easy. A little smile, a little skin, and he'll let you drive away with his truck."
                    Calysta.c "And since our dear sheriff seems so eager to uncover secrets, why not give him a mystery worth solving? Ask him about [Rachel.c], darling. Let's see if his talents extend beyond roadside inspections."
                    Harmony.c "Get. Your. Arm. Off. Me."
                    scene h352s15x19 with dissolve
                    n "With brilliant ideas coming at her from both sides, [Zoey.c] weighs her options."
                    Zoey.tc "Okay, let's see... let Officer Grabby keep treating my ass like a crime scene, lie to his face and risk a jail cell, or flash him my tits and hope his brain short-circuits. What a lovely set of options."
                    menu:
                        "Fine. Let him finish the search.":
                            scene h352s15x19yes1 with dissolve
                            Zoey.c "FINE! You can search my asshole, but that's as far as this goes. Not a word to anyone. Got it?"
                            Mariana.c "Sí, señor. We'll cooperate with the search, but this stays between us, ¿sí?"
                            Sheriff "Cross my heart, ladies. Now, lemme grab my search kit outta the truck."
                            scene h352s15x19yes1a1 with dissolve
                            n "He snaps on a pair of blue rubber gloves, one finger at a time, never once taking his eyes off them."
                            Sheriff "My daddy always said, 'A job worth doin' is worth doin' with the right tools.'"
                            Zoey.c "Did your philosopher daddy also teach you to hurry the fuck up, so we don't end up attracting an audience here?"
                            scene h352s15x19yes1a2 with dissolve
                            n "He pulls a small bottle from his kit and squeezes a generous drop of clear lubricant into his gloved palm."
                            Sheriff "Now, a fella learns to keep the essentials close at hand. Never know when a job might get a little slippery."
                            scene h352s15x19yes1a3 with dissolve
                            n "He rubs his hands together like a man about to carve a Thanksgiving turkey."
                            Sheriff "There we go. Ain't no point doin' a tough job the hard way, darlin'."
                            scene h352s15x19yes1a4 with dissolve
                            n "[Mariana.c] gets her turn next. The sheriff looks about as pleased as a man who's just found an excuse to extend his coffee break."
                            Sheriff "You wouldn't believe how much stuff can be tucked away in a little spot like this."
                            Sheriff "Now, the trick is gettin' folks to relax. The more they tense up, the harder the job gets."
                            call zvid165a from _call_zvid165a
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes1a5 with dissolve
                            Sheriff "Always start with one finger. Like coaxin' a stubborn mule through a narrow gate. Push too hard, and nobody's havin' a good day."

                            #call zvid165 from _call_zvid165
                            #$ config.menu_include_disabled = False
                            #$ side_choice = False
                            scene h352s15x19yes1a6 with dissolve
                            Mariana.c "Señor! Careful! There's nothing in there but me!"
                            scene h352s15x19yes1a7 with dissolve
                            Sheriff "Relax, darlin'. I'm goin' easy on ya. Just pray there's nothin' to find. Saves us both a heap of trouble."
                            scene h352s15x19yes1a8 with dissolve
                            n "The longer his finger stays buried in her ass, the more [Mariana.c]’s body starts to give. The tight ring of her hole slowly loosens around him, her breathing steadies, and the sharp tension in her thighs gradually melts away."
                            Sheriff "There we go. Told ya there was a method to the madness. Daddy didn't raise no impatient fool."
                            Zoey.c "Another pearl of wisdom from Daddy Ballsack. I'm truly blessed."

                            #call zvid166 from _call_zvid166
                            #$ config.menu_include_disabled = False
                            #$ side_choice = False
                            scene h352s15x19yes1a9 with dissolve
                            n "A warm flush spreads across [Mariana.c]'s cheeks, turning them pink as she presses her lips together and looks away."
                            Mariana.tc "Ay, Dios mío... Not now, please."
                            scene h352s15x19yes1a10 with dissolve
                            n "The sheriff feels [Mariana.c]’s asshole finally go soft around him."
                            n "He slides a second finger in beside the first and spreads her open, stretching the tight ring wide from both sides until it gives completely."
                            Sheriff "Well look at that. Hole’s wide open and clean as a whistle. Ain’t nothin’ in there, and nothin’s fallin’ out."
                            call zvid167 from _call_zvid167
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes1a11 with dissolve
                            n "[Mariana.c] slaps a hand over her mouth, but a soft, tiny moan still slips out between her fingers."
                            Zoey.c "You okay, [Mariana.c]?"
                            Mariana.c "Sí, sí! I'm perfectly fine! Don't worry about me!"

                            scene h352s15x19yes1a12 with dissolve
                            Sheriff "See? Piece of cake, ladies. Y'all were worryin' over nothin'."
                            scene h352s15x19yes1a13 with dissolve
                            Sheriff "Well, let's pop the trunk and see what kinda cargo we're haulin', darlin'."
                            Sheriff "Daddy always said, 'A good truck ain't just about what's under the hood. Sometimes the real prize is in the back.'"
                            call zvid167b from _call_zvid167b
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes1a14 with dissolve
                            Zoey.c "Does the Ballsack Bible have a verse about keeping your mouth shut, or is that forbidden knowledge?"
                            Sheriff "Well, sure does, darlin'. But Daddy always said silence is golden, and I ain't never been much for leavin' money on the table."
                            scene h352s15x19yes1a15 with dissolve
                            n "The sheriff notices the lubricant on his gloves is starting to dry up, and the bottle is nearly empty. After a moment's thought, he settles on the only solution he can think of: using every last drop."
                            Sheriff "Now, darlin', this bottle's about empty. Mind if I use what's left directly? It'll save us a little trouble."
                            Zoey.c "Sure, whatever. Just shut up and get it over with."
                            scene h352s15x19yes1a16 with dissolve
                            n "He brings the tip of the bottle to the entrance of her backdoor and gets ready to squeeze, aiming to push the remaining lubricant directly inside."
                            call zvid167d from _call_zvid167d
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes1a17 with vpunch
                            n "He gives the nearly empty bottle one final, forceful squeeze. A sharp 'PSSSHHT!' escapes the nozzle as the remaining lubricant bursts out, catching [Zoey.c] completely off guard."
                            n "The last of the lube shoots straight into her, the force of it making the cold liquid slap and coat the sensitive walls of her backdoor."
                            Zoey.c "WHAT THE HELL?! I said go ahead, not FIRE AT WILL!"
                            scene h352s15x19yes1a18 with dissolve
                            n "[Zoey.c] spins toward the sheriff like a match striking a fuse, quick and all but ready to explode."
                            Zoey.c "THAT'S ENOUGH! Search is over. You've found exactly what I told you you'd find: NOTHING. Now hand over my gun."
                            n "The sheriff retreats half a step, like a stray cat that just knocked over a wasp nest and heard it buzzing."
                            Sheriff "Alright, alright! Daddy always said, 'Never pick a fight with a mountain lion unless you're tired of having all four legs.'"
                            Zoey.c "Well, look at that. A Ballsack family saying that doesn't make me lose brain cells. Progress!"
                            scene h352s15x19yes36 with dissolve
                            n "[Mariana.c] and [Zoey.c] quickly get dressed."
                            Zoey.c "You seem pretty familiar with the drug business. Surely the name [Victor.c] rings a bell?"
                            Zoey.c "Yeah, that's my uncle. Uncle [Victor.c]. I'm sure he'd just love to hear how you've been treating his niece."
                            Sheriff "{i}(clearing his throat){/i} Well... fine, fine! Take it! No need to get your uncle involved over somethin' this... minor."
                            Zoey.c "{i}(holding out her hand){/i} My gun. NOW."
                            scene h352s15x19yes37 with dissolve
                            n "The sheriff hesitates for a moment before handing the revolver back."
                            Zoey.c "Smart choice. Maybe your daddy didn't waste all those years after all."
                            Sheriff "Y'all have a nice day. Drive safe. And give [Victor.c] my best."
                            Zoey.c "Of course. I'll tell him you were very cooperative."
                        "Seduce him. Get it over with.":
                            scene h352s15x19yes37 with dissolve
                            Zoey.c "(whispering) Alright, [Mariana.c]. Follow my lead."
                            scene h352s15x19yes2a with dissolve
                            Zoey.c "Now, Sheriff, can't we find a little shortcut here? I'm sure there's a way for both of us to walk away happy."
                            Sheriff "Well, you've got me curious. Let's hear this little proposition of yours."
                            scene h352s15x19yes3a with dissolve
                            n "Both women shift their tops aside. [Zoey.c] looks away, her jaw tense, while [Mariana.c] holds the sheriff's gaze, her eyes slightly narrowed."
                            Sheriff "{i}(swallowing, grinning){/i} Well... that's two mighty convincing arguments. Hard to say no to either one."
                            scene h352s15x19yes4a with dissolve
                            Zoey.c "Here's the deal. We take my gun, hop on our bike, and get the hell out of here. You saw nothing. No traffic stop, no report, no paperwork, and definitely no more searching."
                            Zoey.c "And you, Sheriff... Ballsack. Well, let's just say we've got a few tricks that'll make your day a whole lot better. Deal?"
                            Sheriff "{i}(grinning){/i} My daddy used to say, 'A fool follows the law. A clever man knows when to negotiate.'"
                            Zoey.c "I'm guessing 'honest living' wasn't a popular subject at your dinner table."
                            scene h352s15x19yes5a with dissolve
                            n "The sheriff gets his pants down at lightning speed, wasting no time getting himself ready for the next step."
                            Sheriff "Well? I ain't gettin' any younger, ladies. Let's get this show on the road."
                            scene h352s15x19yes6 with dissolve
                            n "[Mariana.c] reaches down, tightly grips his cock in a firm hold and flattens it against his own stomach, like she’s putting a wild animal under control."
                            call zvid168 from _call_zvid168
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes7 with dissolve
                            Mariana.c "{i}(sweetly dangerous){/i} Let's make this easy, Señor Ballsack. You keep your promise, we keep you happy, and nobody has a bad day, sí?"
                            Sheriff "{i}(gulping){/i} Y-yes, ma'am. No bad days. I promise."
                            scene h352s15x19yes8 with dissolve
                            n "Without letting go of his cock, she slowly lowers herself to her knees in front of him."
                            n "[Mariana.c] begins sliding her hand up and down his cock in slow, teasing strokes, her fingers flexing with each pass."
                            Mariana.c "No need be nervous. Just stay nice and calm, sí?"
                            call zvid169 from _call_zvid169
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes9 with dissolve
                            n "[Zoey.c] catches the tip of his cock between two fingers, giving it a slow, teasing squeeze."
                            Zoey.c "So, Sheriff... judging by how eager you are, I'm guessing there's no Mrs. Ballsack waiting at home."
                            Sheriff "{i}(sighing){/i} Nope. Ain't got a wife, ain't got kids. Just me, a cold dinner, and an empty house waitin' for me every night."

                            call zvid170 from _call_zvid170
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes10 with dissolve
                            Zoey.c "That's almost heartbreaking. Then again, if your idea of flirting is a roadside cavity search, I can see why you're still eating dinner alone."
                            Zoey.c "But if you play nice and cooperate, we'll take care of you. So let's make this quick, alright?"
                            scene h352s15x19yes11 with dissolve
                            Mariana.c "Sí, señor. For next five minutes, you can pretend we your wives. Lucky man, sí?"
                            n "After years of lonely dinners and empty Christmases, Ballsack is finally experiencing what he imagines married life must be like."
                            n "Two hands on his cock at once. For Ballsack, it was almost too good to be true."
                            call zvid171 from _call_zvid171
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes12 with dissolve
                            n "[Mariana.c] holds his shaft tightly, one hand stroking while the other carefully rolls and squeezes his balls, as [Zoey.c] traps the tip between two fingers and gives him light, sensitive touches."
                            
                            call zvid172 from _call_zvid172
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes13 with dissolve
                            Zoey.c "So, husband... enjoying married life? Better than those lonely Christmas dinners, I bet."
                            Sheriff "{i}(breathless){/i} Hoo boy... yeah. This is a helluva lot better. Both of you workin' on me at once? A man could get used to this real quick."

                            scene h352s15x19yes14 with dissolve
                            n "[Mariana.c] shifts on her knees, finding a comfortable position for what comes next. Her curves sway gently with the movement, like waves rolling beneath warm sunlight."

                            scene h352s15x19yes15 with dissolve
                            Mariana.c "{i}(teasingly){/i} Eyes on me, señor. Remember our little deal, sí?"
                            Mariana.c "You do your husband duty, and we be good wives. Then we all forget this day ever happened."
                            scene h352s15x19yes16 with dissolve
                            n "[Mariana.c] leans closer, her eyes never leaving the sheriff's. A teasing smile plays on her lips as she slowly takes the tip of his cock into her mouth, making his confident grin melt away."
                            call zvid173 from _call_zvid173
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes17 with dissolve
                            n "She slowly takes him deeper, until the entire head of his cock disappears into her mouth and her lips slide further down toward the shaft."

                            call zvid174 from _call_zvid174
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes18 with dissolve
                            Zoey.c "Are we making you happy, husband?"
                            Sheriff "Hoo boy... yeah. Happier than a dog with two tails. Y’all are doin’ just fine."
                            Zoey.c "But you're not doing fine, are you? Seems like you're just stalling us."
                            Sheriff "Just like my daddy used to say, 'If you ain't got a wife waitin' at home, you better make the most of wherever you are.'"
                            Zoey.c "Cute speech, husband. But the clock's ticking, and unlike your daddy's wisdom, our patience isn't unlimited."
                            scene h352s15x19yes19 with dissolve
                            n "[Mariana.c] slowly moves her head forward, taking him deeper until she’s almost at the base."
                            n "Her lips stretch tight around him as she struggles with the size, eyes wide and worried while she looks up, throat tightening with every careful inch she takes."
                            Sheriff "{i}(breathless){/i} That's it, darlin'! Keep goin'! Just like that!"
                            call zvid175 from _call_zvid175
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes20 with dissolve
                            n "[Mariana.c] grips the sheriff's thigh as she reaches her limit. The thick head of his cock presses against the back of her throat, bringing tears to her eyes as she struggles to hold her position."
                            Sheriff "{i}(groaning){/i} Oh, sweet Lord! YES!"
                            n "At the same time, [Zoey.c] moves her free hand lower, gently cupping his balls before giving them a slow squeeze."
                            call zvid176 from _call_zvid176
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes21 with dissolve
                            n "[Mariana.c] slowly draws back, the thick length sliding free of her lips with a soft, wet sound. A thin strand of spit stretches between her lower lip and the head for a moment before breaking as she pulls away completely."
                            n "She lowers her head without pause, turning her attention to his balls and beginning to lick them with slow, careful strokes of her tongue."
                            Zoey.c "Hope you're getting close, husband. As much as we're enjoying married life, I'd rather not spend our entire honeymoon on the side of the highway."
                            Sheriff "{i}(grinning){/i} The other wife just needs a little help gettin' into the spirit of marriage, if ya know what I mean."
                            Zoey.c "Is that so? Fine, I'll play the loving wife. Now quit yappin' and focus on finishing, husband."

                            #call zvid177 from _call_zvid177
                            #$ config.menu_include_disabled = False
                            #$ side_choice = False
                            scene h352s15x19yes22 with dissolve
                            n "[Zoey.c] joins [Mariana.c], and suddenly Sheriff Ballsack finds himself caught between two perfectly synchronized vacuums, completely overwhelmed by the suction coming from both sides."
                            Zoey.tc "Well, getting married wasn't exactly how I planned to spend my day. But here we fucking are."

                            call zvid178 from _call_zvid178
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes23 with dissolve
                            Zoey.tc "Look at us, almost like a family. I can't imagine what another five minutes would do to this marriage."
                            n "The wet slurping sounds grow louder from both sides as the Sheriff gets closer and closer to the edge."

                            call zvid179 from _call_zvid179
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes24 with dissolve
                            Zoey.c "Hope you're ready, Sheriff. Time's up!"
                            Sheriff "{i}(breathless){/i} Yeah, yeah! Almost there! Now don't go rushin' me, ladies!"
                            Zoey.c "Fine, two more minutes. But that's your final extension. Don't push your luck."
                            Sheriff "{i}(grinning){/i} Now, how 'bout a little kiss between the missuses? Gotta make this a proper family!"
                            Zoey.c "How about a punch in the face? That's the only kiss you're getting from us."
                            scene h352s15x19yes25 with dissolve
                            n "With his two-minute extension secured, the sheriff gets straight to work. The countdown is on!"
                            Mariana.c "No kiss, señor. Friends, yes. Lovers, no!"
                            call zvid179a from _call_zvid179a
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes26 with dissolve
                            Mariana.c "How about we hold hands instead, señor? That's romantic too, sí?"
                            Sheriff "{i}(pleased){/i} Now that's more like it! A little romance goes a long way, ladies!"
                            scene h352s15x19yes27 with dissolve
                            Sheriff "Here it comes, darlin's! YEEHAW!"
                            Zoey.tc "Did he just say 'yeehaw'?"
                            call zvid180 from _call_zvid180
                            $ config.menu_include_disabled = False
                            $ side_choice = False
                            scene h352s15x19yes28 with dissolve
                            n "A deep groan escapes the sheriff as his head falls back. [Mariana.c] slowly bites down on her lower lip, watching him with wide eyes as the first thick strand shoots through the air before falling toward her face."
                            Sheriff "AAAHH! OH, HELL YEAH!"
                            scene h352s15x19yes29 with dissolve
                            n "The first splash lands on [Mariana.c]'s face, while [Zoey.c] quickly covers her eyes, bracing herself for the next one."
                            scene h352s15x19yes30 with dissolve
                            n "The next wave is even bigger and more explosive than the first, shooting straight toward [Zoey.c]'s face."
                            Sheriff "HNNNGH—AAAAAH!"
                            scene h352s15x19yes31 with dissolve
                            n "The cum ends up covering [Zoey.c]'s face and hair. Judging by her expression, she's considerably less impressed with the outcome than the sheriff, though she's at least glad she remembered to cover her eyes."
                            scene h352s15x19yes32 with dissolve
                            Zoey.c "Well, Sheriff, it's been... an experience. But this marriage ends here, so let's not make a habit of seeing each other. Bye!"
                            scene h352s15x19yes33 with dissolve
                            n "Before she can finish, another sudden splash catches her completely off guard. Her eyes widen as she realizes she hasn't covered her face after all."
                            Sheriff "{i}(shouting){/i} AHHHH! TAKE IT, DARLIN'!"
                            Zoey.c "OH, FUCK!"
                            scene h352s15x19yes34 with dissolve
                            n "A fresh splash of cum lands squarely on [Zoey.c]'s face, spreading across her cheek and covering one eye."
                            Zoey.c "ARE YOU FUCKING SERIOUS?!"
                            scene h352s15x19yes35 with dissolve
                            Sheriff "Well, I'll be damned! Best five minutes of married life a man could ask for!"
                            Sheriff "Just like my daddy used to say—"
                           
                            scene h352s15x19yes36 with dissolve
                            n "[Zoey.c] quickly gets dressed, wanting nothing more than to get the hell out of there."
                            Zoey.c "Not another damn word. Give me my gun."
                            Zoey.c "NOW!"
                            scene h352s15x19yes37 with dissolve
                            n "The sheriff hesitates for a moment before handing the revolver back."
                            Sheriff "Of course, of course! Pleasure doin' business with y'all, ladies. Drive safe, now."
                        "Bluff. Drop a scary name.":
                            $ z05_sheriff_bluff = True
                            scene h352s15n1 with dissolve
                            n "[Zoey.c] straightens up, turns around, and steps right into the sheriff's personal space."
                            Zoey.c "Sheriff. Do you like your job?"
                            Sheriff "{i}(narrowing his eyes){/i} I do. What of it?"
                            scene h352s15n2 with dissolve
                            n "She rests a hand against his chest. Gentle. Almost friendly."
                            Zoey.c "A man who knows so much about drugs... I bet you've heard of a man named [Victor.c]."
                            n "Under the sunburn, the sheriff's face goes a little pale."
                            scene h352s15n3 with dissolve
                            n "She leans closer, both hands resting on his shoulders. Her voice drops to a quiet, confidential whisper."
                            Zoey.c "He's my uncle. Uncle [Victor.c]. Nice guy. Very generous. Always making sure the local police have a little extra in their budget."
                            Zoey.c "Let us go, give me my gun back, and I'll tell him what a charming, professional sheriff you are. I'm sure he'll find some way to thank you."
                            Zoey.c "But if you insist on making this difficult... well, Uncle [Victor.c] has a long memory. And people who disappoint him tend to find their opportunities around here drying up rather quickly."
                            Zoey.c "So, Sheriff Ballsack... are we walking away as friends, or am I about to make your morning very interesting?"
                            scene h352s15n4 with dissolve
                            n "She holds out her hand, palm up, and smiles sweetly. The sheriff hesitates. A bead of sweat trickles down from under his hat."
                            scene h352s15n5 with dissolve
                            Sheriff "{i}(clearing his throat){/i} Well, now. No need to bother your uncle with somethin' this... minor."
                            n "He places the revolver in her palm."
                            Zoey.c "Smart choice, Ballsack."
                            Sheriff "Y'all have a nice day. Drive safe. And give [Victor.c] my best."
                            Zoey.c "Of course. I'll tell him you were very cooperative."

                    scene h352s15x19yes38 with dissolve
                    n "The sheriff scrambles into his truck and tears off, leaving the two women in a cloud of dust, their skirts fluttering in his wake. The revolver glints in [Zoey.c]'s hand."
                    scene h352s15x19yes39 with dissolve
                    Mariana.c "Uncle [Victor.c]?! Mija, who on earth is [Victor.c]?!"
                    Zoey.c "{i}(shrugging){/i} Just a local psychopath Dad happens to owe money to."
                    Mariana.c "Every time I think your life can't get any crazier, you prove me wrong."
    scene h353 with dissolve
    n "After nearly an hour on the motorcycle, the winding road finally brings them to the outskirts of the estate. The surroundings have grown increasingly deserted: no houses, no passing cars, not even a sign of life."
    n "An old, weather-beaten bridge comes into view ahead. Its rusted railings and cracked surface show years of neglect."
    Zoey.c "Alright, the letter says to cross the bridge, take the road on the right, and keep going until the mansion comes into view."

    scene h354 with dissolve
    n "After another fifteen minutes on the motorcycle, the dirt road simply... ends. Ahead, half-swallowed by fog and dead trees, the mansion looms in the distance."
    Mariana.c "[Zoey.c], look! This must be the place, no?"
    Zoey.c "Yep. Unless there's another creepy mansion hiding around the corner, this has to be it."


    scene h356 with dissolve
    n "[Zoey.c] parks the motorcycle near the edge of the muddy grounds. Bare, twisted trees surround the estate, their tangled branches hanging over the neglected property."
    n "Thick fog drifts slowly between the trunks, blurring the outline of the mansion. Several crows perch along the rooftop, their harsh calls breaking the silence."
    Mariana.c "[Zoey.c], what's the plan? Should we knock first, mija?"
    scene h357 with dissolve
    n "[Zoey.c] pulls out the revolver, gripping it firmly while keeping her eyes fixed on the mansion."
    Zoey.c "I've got a better idea. Stick close and follow me."
    Mariana.c "Mija, this place gives me the creeps. Please, be careful. I have a bad feeling about this."

    scene h358 with dissolve
    n "They cross a small, rickety wooden bridge and walk toward the front steps. No birdsong. No bugs. Just the crows and a cold wind whispering through the grass."
    Zoey.c "Yep. Something's definitely off about this place. Keep your eyes open."
    scene h359 with dissolve
    n "The entrance is surrounded by a bizarre collection of human skulls, animal bones, rusted cages, and antlers. The entire display screams one thing: STAY THE HELL OUT."
    Zoey.c "I have to say, the decor is... unforgettable. Really makes you feel at home."
    Mariana.c "Sí... very welcoming. I just hope the inside is a little less disturbing."

    scene h360 with dissolve
    Mariana.c "[Zoey.c]... there's not a soul around for miles. Are you sure you don't want to call the police?"
    Zoey.c "No cops. We can't scare them off before we get some answers. Besides, don't forget how much trouble we went through just to find this place."

    scene h361 with dissolve
    n "At the front door, strange markings cover its weathered surface, their twisted shapes forming patterns neither of them recognizes."
    Mariana.c "[Zoey.c], have you ever seen anything like this?"
    Zoey.c "Probably just some fancy way of saying, 'Come on in. We promise we're mostly harmless.' Let's see if this thing opens."
    n "[Zoey.c] grips the doorknob and gives it a firm twist. The handle rattles, but the door doesn't move. It's locked tight."
    Mariana.c "Maybe we should look around for another entrance, sí?"

    scene h362 with dissolve
    Zoey.c "Or we could just give the door a little motivation."
    n "[Zoey.c] raises the revolver and takes aim at the lock. Beside her, [Mariana.c] squeezes her eyes shut and clamps both hands over her ears."
    Mariana.c "¡Dios mío! Be careful, [Zoey.c]!"
    Zoey.c "Yep. Don't worry. I got this."

    scene h363 with hpunch
    n "{b}BANG!{/b}"
    scene h364 with dissolve
    n "The gunshot tears through the silence. Its echo rolls across the estate before fading away, while the crows perched along the rooftop burst into flight."
    n "Their cries echo across the grounds, blending into one long, haunting shriek that seems to rise from the mansion itself."
    Zoey.c "See? Much better than knocking. Now let's get inside and find out where [Rachel.c] is."
    scene h365 with dissolve
    n "The door creaks open, revealing darkness within. The air is stale and cold, as though no one has breathed it in years."
    Mariana.c "I can't see anything."
    Zoey.c "Same here. Let's find something to light this place up."
    scene h366 with dissolve
    n "[Mariana.c] spots an old lantern on a side table, beside a box of matches. She reaches for both."
    Mariana.c "Oh! Wait, look over here. Maybe we can use this."

    scene h367 with dissolve
    n "She strikes a match, and a tiny flame flickers to life. It casts a warm glow across [Mariana.c]'s face and brings a faint smile to her lips."
    Mariana.c "There we go! A little light is better than none, sí?"
    Mariana.c "Now, let's get this old lantern lit."
    scene h368 with dissolve
    n "The flame catches, spilling warm, flickering light across the dusty floorboards and peeling wallpaper."
    Mariana.c "Ah, much better! Now let's go find your girl, shall we, mija?"
    Zoey.c "Thanks for coming with me, [Mariana.c]. I owe you one. Probably several, actually."
    scene h369 with dissolve
    Mariana.c "I see that fire in your eyes, mija. I know how badly you want to find [Rachel.c]. But when people want revenge, they do foolish things. I don't want you getting hurt, sí?"
    n "They move toward the living room. Thin beams of daylight cut through the gaps in the boarded windows, and dust floats in the air like snow. Dried wax coats every surface."
    n "It looks as though no one has set foot here for years."
    scene h370 with dissolve
    n "They find a coffee table beside an old couch. Old books are piled everywhere, along with a deck of playing cards with words scribbled on them."
    n "But there's also a bag. A NEW bag. And several notebooks that look too new for this place."
    Zoey.c "Looks like someone's been staying here recently."
    Mariana.c "Wait... do you think [Rachel.c] was here?"
    Zoey.c "I wish. But I don't think these belong to her."
    Mariana.c "Okay, lantern stays here. I'll look around the room. You see if you can find anything useful, mija."
    scene h371 with dissolve
    Zoey.tc "Alright, let's see what we've got here..."
    Zoey.tc "Hmm... looks like a diary."
    n "[Zoey.c] turns to the first page and begins reading the handwritten entries."
    n "{i}\"Entry 1. Another day, another missing person. That's eleven in just four months.\"{/i}"
    n "{i}\"The locals all tell the same story: the mansion is haunted. People wander too close to these woods and never come home. Most believe it's ghosts, but I think there's something else going on here.\"{/i}"
    n "{i}\"Entry 2. The police showed up this morning. They barely spent an hour searching before calling it off. Their report claims they searched the entire property and found nothing.\"{/i}"
    n "{i}\"Then they told me to go home and sealed off the front entrance. Just like that. Another case closed.\"{/i}"
    n "{i}\"Eleven people don't just disappear for no reason. Something is going on here, and I will uncover it before anyone else. I'm not letting Ryan get this story before me. Not this time.\"{/i}"

    scene h372 with dissolve
    n "{i}\"Entry 3. I finally got inside. Had to break a rear window to do it, but it was worth it. This place is even creepier up close.\"{/i}"
    n "{i}\"I've decided to stay on the ground floor and go through everything I can find: old books, papers, anything that might give me a clue. But something about this place doesn't add up. I keep hearing noises coming from beneath the floorboards. I've searched every corner, but there's no sign of a basement entrance. No stairs, no hatch, nothing. So where the hell are those sounds coming from?\"{/i}"
    n "{i}\"Entry 4. Last night, I heard a motorcycle pull up outside. I stayed hidden and watched from the window, but I couldn't get a good look at whoever was riding it. By morning, they were gone.\"{/i}"
    n "{i}\"Entry 5. I won't make the same mistake twice. Tonight, I'll wait outside and hope that motorcycle comes back. I'll find out who's coming here, and finally, I'll have a story worth publishing.\"{/i}"
    n "That's the last entry."
    scene h373 with dissolve
    Zoey.tc "So either someone forgot their diary, or this place has a nasty habit of keeping its guests."
    Zoey.c "Hey, [Mariana.c]... someone was clearly investigating this place. Do you remember if [Charles.c] ever owned a motorcycle?"

    scene h374 with dissolve
    Mariana.c "Hmm, I don't think so. He had a very expensive sports car, sí."
    Mariana.c "Oh, and look at these books... they're old. Really old... Someone scratched out all the names. Every single one. Some pages even torn out."
    Mariana.c "It's like someone wants to hide something... or maybe they just want to forget it all."
    scene h374a1 with dissolve
    n "One moment, the couch is empty. The next, [Calysta.c] is seated there, as if darkness itself has taken her shape. A small flame curls in her open palm, while a pure-white spider climbs her other wrist."
    Calysta.c "Mmm... there's something different about this place."
    Zoey.c "What do you mean?"
    Calysta.c "Dust, secrets, promises... and dark desires buried beneath centuries of silence."
    scene h374a2 with dissolve
    Calysta.c "I can still hear them... the desperate screams, the pleas for freedom, the final kiss... the last goodbye that came too late."
    Zoey.c "Right. That clears up absolutely nothing. Thanks."

    scene h375 with dissolve
    n "[Zoey.c] picks up one of the playing cards. The Queen of Spades. Someone has written on it in elegant, faded ink:"
    n "{i}\"Your love is a game I will always lose, but I will keep playing for you, my wicked queen.\"{/i}"
    Zoey.tc "Okay, I have no freaking idea what it means."
    Zoey.tc "Either someone was trying to be romantic, or we're actually dealing with a queen."
    Zoey.tc "I'm already struggling with one royal headache. I really can't afford another."
    
    scene h374a3 with dissolve
    n "Across the room, [Harmony.c] sits curled up on the couch, completely absorbed in the pages of the journalist's diary."
    scene h374a4 with dissolve
    Harmony.c "[Zoey.c], what if the journalist was right? What if there's really something down there?"
    Harmony.c "And seeing how excited [Calysta.c] is about all this... please be careful, okay?"
    scene h376 with dissolve
    n "Meanwhile, [Mariana.c] is crawling halfway into the old fireplace, squinting up into the darkness."
    Mariana.c "[Zoey.c], I think there's something in here..."
    scene h377 with vpunch
    n "A crow bursts out of the chimney in an explosion of soot and feathers!"
    Mariana.c "¡AY, MADRE DE DIOS!"
    n "[Mariana.c] tumbles backward onto the floor, her legs kicking wildly in the air as she lets out a terrified scream."
    scene h378 with dissolve
    n "[Zoey.c] flinches as the crow swoops past, its wings brushing dangerously close to her head."
    Zoey.c "Okay! Okay. It's just a bird. A very rude bird. Nothing to panic about."

    scene h379 with dissolve
    n "The crow soars upward toward the shattered skylight and vanishes into the gray sky."

    scene h380 with dissolve
    n "[Mariana.c] starts whispering a frantic series of prayers in Spanish, calling on every saint she knows to keep the demons away. Then she crawls right back into the fireplace."
    Zoey.c "Uh, [Mariana.c]... everything okay? Or should I start looking for an exorcist?"
    Mariana.c "Don't worry, mija! I'm okay."
    Mariana.c "There are books hidden in here... maybe someone wanted to get rid of them. But look, they're not even burned."
    n "[Mariana.c] reaches into the fireplace and tries to move the books aside. Her fingers brush against something small and metallic, hidden beneath them."
    Mariana.c "Wait... what's this?"

    scene h381 with dissolve
    n "A moment later, she backs out holding a candle in one hand and an old, heavy iron key in the other."
    Mariana.c "Look what I found, mija! Now we need to find the door for this little thing."
    Zoey.c "Let me guess. It opens a door to an even creepier room."
    scene h382 with dissolve
    n "[Zoey.c] digs through the new bag and pulls out a keychain with a tiny flashlight attached. She clicks it on. It works."
    Zoey.c "And look what I found. The world's smallest flashlight."
    Zoey.c "Now we can see all the horrible things waiting for us."

    scene h383 with dissolve
    Zoey.c "As far as I can tell, there's no secret basement entrance here. Let's check upstairs. There might be something useful."
    Mariana.c "Okay, mija. But let's stay close, alright?"

    scene h384 with dissolve
    n "Keeping her gun ready, [Zoey.c] takes the lead as they cautiously approach the dusty, dark staircase."
    Zoey.tc "Two girls, one long, dark staircase... Here we go."

    scene h385 with dissolve
    n "The old stairs groan under every step. Each creak sends an eerie sound echoing through the silence."
    scene h386 with dissolve
    n "At the top of the stairs, [Zoey.c] sweeps the tiny flashlight across the walls. Portraits. Dozens of them. Kings. Queens. Generals. Men and women from every century."
    n "The mansion feels like a place frozen in time, preserving the remnants of an era long gone."
    Zoey.c "Am I missing something, or does nobody here look like they're from the same family?"
    Mariana.c "You're right, querida. They don't look related at all."
    scene h386a1 with dissolve
    n "Sitting atop the upper railing, legs crossed, [Calysta.c] gazes at the ceiling, a faint smile playing on her lips. Beside her, her loyal companion sits silently, its glowing red eyes watching."
    Calysta.c "Mmm... I'd almost forgotten how wonderful this feels."
    Zoey.c "You mean living in this shitty, dusty old mansion where we can barely breathe?"
    Calysta.c "You can say that. Though it's not the mansion I'm enjoying, darling. It's the little desires still lingering in these walls..."
    Zoey.c "That explains everything. Now shut the hell up and disappear. This place is creepy enough without your face adding to the atmosphere."

    scene h386a2 with dissolve
    n "A dark little visitor crawls along the railing as [Zoey.c] and [Mariana.c] make their way toward another door behind it."
    Zoey.c "Let's see what's behind this one."

    scene h387 with dissolve
    n "They step into what was once the dining room. Faint daylight filters through the dusty windows, doing little to soften the room's cold, lifeless atmosphere."
    Zoey.c "Well, at least this room gets a little daylight. Let's not waste time. Look around for anything unusual, maybe a hidden door or something."
    Mariana.c "Sí, I'll take a look around."

    scene h388 with dissolve
    n "A long table stretches across the room, its days of hosting meals long forgotten."
    n "Scrolls, books, and brittle parchments cover its surface, mingling with melted candles and yellowed maps that hint at secrets buried in the past."
    Zoey.c "Wow, someone really went down a rabbit hole here. These maps look centuries old."
    
    scene h389 with dissolve
    n "[Zoey.c] sets her gun aside and draws one of the open books closer. [Mariana.c] places the lantern beside it."
    n "The handwriting is elegant. Careful. And some of the pages have been torn out."
    n "{i}\"Another night, another visit. Her words remain unchanged, and neither does my answer. Yet she keeps coming back.\"{/i}"
    n "{i}\"She tells me there is nothing to fear, that he'll be safe. And yet, I cannot seem to put my doubts to rest.\"{/i}"
    n "{i}\"'All you must do is walk into the fire and never look back,' she whispered.\"{/i}"
    n "{i}\"There was something different in her voice this time. Beneath all those promises, I heard something I had never heard from her before... fear.\"{/i}"
    n "{i}\"She speaks of a fading flame, of a final threshold drawing near... one from which there may be no return.\"{/i}"
    n "{i}\"If only she had asked for something else. Anything but this...\"{/i}"
    n "{i}\"Tomorrow night, I'll tell her no, once and for all. Then I'll throw the ring into the river and leave all of this behind. It has to end.\"{/i}"
    Zoey.tc "Wait... [Rachel.c] stole a ring at the camp. Could it be the same one?"
    n "[Zoey.c] flips through several more pages, skimming toward the end. Several entries are missing, while others remain scattered across the remaining pages."
    n "{i}\"She wants more. Always more. I told her we couldn't continue this way, not with so many eyes beginning to turn our way. But my concerns seem to mean little to her.\"{/i}"
    n "{i}\"But I have another idea. A way to put an end to her endless hunger for good... and a way to see him again.\"{/i}"
    Zoey.tc "Okay... I'm not sure what I just read, but this looks like someone's diary."
    scene h390 with dissolve
    Zoey.c "[Mariana.c], do we know anything about this mansion? I mean, its history?"
    Mariana.c "While you were fixing the bike, I checked on my phone. Qué raro... this mansion doesn't show up on any map. I couldn't find any record of it, either."
    Mariana.c "I only found a few reports about people going missing in the woods around here. Nothing else."
    Zoey.c "According to the other diary, the police searched the whole place but came up empty-handed."
    Zoey.c "And yet, there's not a single mention of this mansion online. Kinda fishy, don't you think?"
    Mariana.c "Sí. Too many things here don't make any sense."

    scene h391 with dissolve
    n "[Mariana.c] holds up an old photograph. The glass is shattered, and the woman's face has been viciously scratched away."
    Mariana.c "[Zoey.c], look! This is the same woman, no? The one from [Charles.c]'s wallet. Look at her tattoos!"

    scene h392 with dissolve
    Zoey.c "Yeah, that's definitely her. Judging by all the dust, this picture's been here for years."
    Zoey.c "I wonder who scratched out her face... and why."
    Zoey.c "And more importantly, why was [Charles.c], of all people, meeting this woman in a creepy mansion?"
    scene h392a1 with dissolve
    n "[Harmony.c] steps in front of [Zoey.c], her usual playful expression replaced by an unusually serious look."
    Harmony.c "Call it a hunch, but I doubt she was just some random stripper [Charles.c] was dating."
    Harmony.c "And I have a feeling this goes much deeper than some secret meeting, [Zoey.c]."
    Harmony.c "Just... keep your guard up, okay? We have no idea what we're walking into."
    
    scene h393 with dissolve
    n "[Mariana.c] picks up the lantern and crosses the room, heading for the door at the far end."
    Mariana.c "Come on, [Zoey.c]. Let's keep going."
    Mariana.c "I don't think we'll find our answers in this room, cariño."

    scene h393a1 with dissolve
    n "A pitch-black corridor stretches beyond the door, its far end swallowed by darkness. Only the faint glow of [Mariana.c]'s lantern and [Zoey.c]'s flashlight stand between them and the dark."
    n "This corridor feels strangely different from the rest of the mansion. The walls are crowded with portraits, but not a single face remains untouched."
    n "It's almost as if someone wanted to erase them from existence."

    scene h393a2 with dissolve
    n "[Mariana.c] raises the lantern toward a portrait of a queen. Her face has been brutally scratched away, leaving deep, jagged marks that make her unrecognizable."
    Mariana.c "Do you see one picture here where the face is NOT scratched?"
    Zoey.c "Nope. Guess someone wasn't a fan of portraits."

    scene h393a3 with dissolve
    Zoey.c "Okay, let's just hope nothing jumps out of the darkness. Preferably nothing undead."
    Zoey.c "[Rachel.c!u]! CAN YOU HEAR ME? [Rachel.c!u]!"
    n "Her voice echoes through the corridor. No footsteps. No reply. Just silence."
    scene h394 with dissolve
    n "At the end of the corridor, the lantern's wavering glow and [Zoey.c]'s flashlight beam spill into another room as they cautiously step inside."
    Zoey.c "Great. Another room, another thick layer of dust and mold."
    Zoey.c "I really hope [Rachel.c]'s okay. God knows what kind of mess she's gotten herself into."
    scene h395 with dissolve
    n "As they move deeper into the room, the portraits lining the walls become increasingly disturbing."
    Zoey.c "Imagine opening your eyes in the middle of the night and seeing all these faces staring back at you."
    n "[Mariana.c] quickly crosses herself and begins whispering another prayer in Spanish."
    Zoey.c "Yep. Better safe than sorry. Throw in a few extra prayers for me, too."
    scene h396 with dissolve
    n "[Mariana.c] sets the lantern down and carefully searches through the nightstand drawers. Across the room, [Zoey.c] continues looking around for any clues that might lead them to [Rachel.c]."
    Zoey.c "I wonder who owned this mansion. I mean, look past all the dust and decay, and this place looks like it belonged to royalty. Don't you think?"
    
    scene h397 with dissolve
    Mariana.c "Sí... you don't build a place like this for just anyone. Must've belonged to someone very important."
    Mariana.c "Maybe someone with a few dark secrets to hide, sí?"

    scene h398 with dissolve
    n "[Zoey.c] searches the room with her flashlight, hoping to find something that might explain what happened here."
    scene h399 with dissolve
    n "Then the light lands on something. And [Zoey.c]'s blood starts to boil."
    Zoey.tc "Wait a second. WAIT. A. SECOND."
    scene h400 with dissolve
    n "An oil painting of a woman hangs on the wall, her lips curled into a cold, sinister smile. Her eyes carry an eerie, unnatural glow."
    Zoey.tc "No. Freaking. Way. This one is WAY too familiar."
    scene h401 with dissolve
    n "[Zoey.c] reaches up and yanks the portrait off its hook."
    Zoey.tc "No wonder Her Majesty's been so happy since we got here. Looks like she's got herself a little fan club."
    scene h402 with hpunch
    n "[Zoey.c] casually tosses the portrait onto the floor. It lands with a satisfying crack."
    Zoey.c "Whoops. How clumsy of me."
    scene h403 with dissolve
    n "A familiar voice calls out from the other side of the room, interrupting [Zoey.c]'s little moment of triumph."
    Calysta.c "Oh, how very mature of you, [Zoey.c]. Do you honestly think that changes anything?"
    
    scene h404 with dissolve
    n "[Zoey.c] gives the painted face a little stomp, then twists her heel for good measure."
    Zoey.c "Your face under my boot? Hell yeah. That changes everything."

    scene h405 with dissolve
    Harmony.c "Okay, I have to admit... that was ridiculously satisfying."
    Harmony.c "One less ugly face on display. I'd call that a win. Plus, the room looks much better already."
    Calysta.c "How amusing. Is this the best the two of you can manage?"
    Harmony.c "Not at all. We haven't even gotten to the good part."
    Harmony.c "Anyway, we've got more important things to worry about. Like figuring out what that little lock the portrait was hiding opens."

    scene h406 with dissolve
    Zoey.c "[Mariana.c]! Come take a look at this!"
    Zoey.c "There's a lock here. Think it opens a safe or something? Maybe even a secret room?"
    scene h407 with dissolve
    n "[Mariana.c] pulls the old iron key from her skirt and holds it up with a big smile."
    Mariana.c "Let's see if this little key brings us closer to your girl, sí?"
    Mariana.c "Here you go, cariño. You should be the one to open it."
    scene h408 with dissolve
    Zoey.c "Thanks, [Mariana.c]. I really hope this is it."
    n "For the first time in ages, the worry on [Zoey.c]'s face finally gives way to a genuine smile."
    scene h409 with dissolve
    Zoey.tc "A mysterious lock, a key from a fireplace... I'm pretty sure nothing could possibly go wrong."
    n "[Zoey.c] slides the key into the lock. It fits perfectly."
    n "She slowly turns the key. A low, rusty groan comes from somewhere inside the wall, followed by a sharp metallic click."
    Zoey.c "Uh-oh."
    scene h410 with dissolve
    n "A deep mechanical groan rumbles beneath their feet. Somewhere behind the walls, metal grinds against metal."
    n "{i}CLUNK.{/i}"
    scene h411 with dissolve
    Zoey.c "Uh... did we just set something off? Because that didn't sound good."
    Mariana.c "I don't know, cariño! Perhaps we should've left that lock alone!"
 
    scene h412 with vpunch
    n "The blue rug suddenly drops away as the hidden trapdoor beneath it swings open."
    Zoey.c "AAAAAAH!"
    Mariana.c "¡ZOEEEEY!"
    n "They plunge through the opening into the darkness below, with [Calysta.c]'s portrait tumbling after them."
    scene h413 with dissolve
    n "Two heavy thuds echo through the darkness as they crash onto the floor."
    n "Both lie motionless, unconscious."
    scene black with dissolve
    pause 1.5
    scene h414 with dissolve
    n "[Mariana.c] slowly stirs awake, pain aching through every inch of her body. She turns her head and spots [Zoey.c] lying motionless beside her."
    Mariana.c "{i}(groaning){/i} [Zoey.c]?"
    scene h415 with dissolve
    n "[Mariana.c] crawls on top of [Zoey.c], grabs her by the shoulders, and shakes her frantically."
    Mariana.c "[Zoey.c]! [Zoey.c], wake up! Please, mija, don't scare me like this!"

    scene h416 with dissolve
    n "No response. [Mariana.c] cups [Zoey.c]'s face in both hands, desperately searching her expression for any sign of a response. Her voice begins to tremble."
    Mariana.c "No, no... don't you dare do this to me, mija. Come on, please... open your eyes. I can't lose another one."
    Mariana.c "WAKE UP!"

    scene h417 with dissolve
    n "At last, [Zoey.c] takes a shaky breath and then slowly opens her eyes."
    Zoey.c "I'm up! I'm up! What... where are we?!"
    Mariana.c "{i}(exhaling){/i} Gracias a Dios."
    scene h418 with dissolve
    Mariana.c "Looks like we've found that basement from the diary, mija."
    Zoey.c "Yeah. Remind me to leave a one-star review for whoever designed that entrance."
    
    scene h419 with dissolve
    n "They push forward. Strangely, the electricity still works down here. The lights overhead emit a steady, irritating buzz, occasionally flickering as their pale glow cuts through the dusty haze."
    n "It should make the place feel less unsettling. Somehow, it only makes the darkness around them feel more oppressive."
    Zoey.c "Well, that's unexpected. Didn't think this place had working electricity."

    scene h420 with dissolve
    n "A hidden trapdoor, working electricity, and now skeletons. This place really has it all."
    Zoey.c "Why do I suddenly get the feeling we're trapped down here?"
    Mariana.c "Let's not panic just yet, cariño. There has to be a way out of here."
    Zoey.c "I mean, looks like Buckethead and his buddy found their own way out."
    scene h421 with dissolve
    Mariana.c "[Zoey.c]... look, there's another one."
    Zoey.c "Great. More skeletons. As if this place wasn't scary enough already."
    scene h422 with dissolve
    n "In the corner, a skeleton rests against the wall, its clothes still hanging from its bones. A message is scrawled beside it:"
    n "{b}SHE'S WATCHING{/b}"
    Zoey.c "This place just screams five-star hospitality. Dead bodies, a creepy warning on the wall, and a possible stalker. What's not to love?"
    Zoey.c "And look, another mysterious diary. Just what we needed."
    scene h423 with dissolve
    Zoey.c "Alright, let's see what we've got here. Hmm... another diary."
    n "{i}\"Entry 6. I waited outside, just as I had planned. A little while later, I heard the motorcycle approaching. It slowed, then came to a stop nearby.\"{/i}"
    n "{i}\"After that, everything went quiet. For several minutes, not a single sound could be heard.\"{/i}"
    n "{i}\"Then a gunshot cracked through the silence. Before I could react, a bullet struck me in the chest.\"{/i}"
    n "{i}\"Entry 7. When I finally opened my eyes, I found myself lying on the cold floor of an unfamiliar room.\"{/i}"
    n "{i}\"A tattooed woman was kneeling beside me, gently stroking my cheek. My chest wound had been cleaned and carefully bandaged. She smiled as if nothing unusual had happened and told me I was safe.\"{/i}"
    n "{i}\"I wasn't the only one being held down here. There were two other men: a husband who'd cheated on his wife and a thief who'd been caught fleeing from the police.\"{/i}"
    n "{i}\"And judging by the skeletons scattered around us, we weren't the first people to end up here. Both men told me they'd tried to escape, but there was simply no way out.\"{/i}"
    n "{i}\"Entry 8. A man came by every day, bringing us food and water. Given the circumstances, things were almost... tolerable. We had food, water, and somewhere to sleep. For a while, we began to settle into a routine.\"{/i}"
    n "{i}\"Then the tattooed woman visited us again. She asked if we'd ever wanted to go to Heaven. We all answered without hesitation. Hell yes.\"{/i}"
    n "{i}\"She smiled and told us she knew of a place beyond this world. A place without rules, governments, presidents, or taxes.\"{/i}"
    n "{i}\"A place where nothing mattered except our desires. Endless pleasure, with nothing to hold us back.\"{/i}"
    n "{i}\"It all sounded too good to be true. We exchanged confused looks. At first, we thought she was joking. One of us even asked if she was serious. Then her eyes began to glow a deep, unnatural red.\"{/i}"
    n "{i}\"Her expression suddenly changed. She looked straight at us and quietly said, 'No.' Then she turned around and left.\"{/i}"
    n "{i}\"Entry 9. She returned the following day and told us the time had come. She spoke of a ritual. A sacrifice to a goddess who lives in another world called Nocthera.\"{/i}"
    n "{i}\"Only the strongest among us would be chosen, she said. Those willing to do whatever it took to serve her.\"{/i}"
    n "{i}\"In return, she promised us a world beyond the restrictions of our own. A place where we could embrace our true selves, follow our desires, and live without anyone judging or holding us back. A paradise, she called it.\"{/i}"
    n "{i}\"Entry 10. The night finally came. The tattooed woman returned for the two men who had accepted her offer.\"{/i}"
    n "{i}\"She kissed each of them on the lips before leading them away. Neither seemed particularly afraid. If anything, they looked eager to follow her.\"{/i}"
    n "{i}\"Before leaving, she came to me and asked for my answer. I told her no. She simply smiled, turned around, and walked away. I haven't seen her since.\"{/i}"
    n "{i}\"It's been three days since she left. The man who used to bring us food and water hasn't come back. I've run out of everything. I've even tried forcing the hatch open with a crowbar, but it won't budge.\"{/i}"
    n "{i}\"I don't know how much longer I can hold on. The cold is seeping into my bones, and I'm so weak I can barely hold this pen anymore.\"{/i}"
    n "{i}\"Ryan... if you ever find this, I'm sorry. You didn't deserve what I did to you. I let my jealousy get the better of me, and now I don't even know if I'll live long enough to make things right.\"{/i}"
    n "{i}\"I can barely keep my eyes open anymore. I don't think I can write much more. Goodbye, Ryan.\"{/i}"
    scene h424 with dissolve
    n "[Mariana.c] is holding a rusty crowbar she found nearby. Her hands are shaking."
    Mariana.c "Dios mío... what does all this mean, [Zoey.c]? All these rituals and sacrifices... Are we really going to die down here?"
    scene h425 with dissolve
    Zoey.c "No. Nobody's dying. We're getting out of here, [Mariana.c]. You hear me?"
    Zoey.c "I'll find a way out, I promise. Then we'll get [Rachel.c] and bring her home, too. Okay?"
    n "[Mariana.c] takes a shaky breath and gives a small nod, tightening her grip on the crowbar."
    Mariana.c "Okay, mija. I trust you."
    Zoey.c "I'll see if I can pry this thing open. Meanwhile, look around. There might be something else we can use."
    n "[Zoey.c] takes the rusty crowbar from [Mariana.c] and heads toward the hatch."
    scene h426 with dissolve
    Zoey.tc "\"Everything's going to be okay.\" Great job, [Zoey.c]. Keep putting everyone's lives at risk and pretending a few reassuring words will fix everything."
    Zoey.tc "If we can't get out of here, [Mariana.c]'s going to hate me for the rest of her life. Which, at this rate, probably won't be very long."
    scene h427 with dissolve
    Zoey.tc "Okay, okay. Focus on getting out of here. Maybe I can pry these doors open. I just need to wedge the crowbar into the gap where they meet."
    scene h428 with dissolve
    n "She pulls harder, her face turning red, her arms shaking with the effort. The doors don't move an inch."
    Zoey.c "{i}(straining){/i} Come... ON... you stupid... DOOR!"
    scene h429 with dissolve
    n "[Zoey.c] hurls the crowbar down the corridor. It clangs off the wall with a deafening echo."
    Zoey.c "FUCK!"
    scene h430 with dissolve
    n "[Zoey.c] drops heavily onto the bottom step, resting her elbows on her knees and burying her face in her hands."
    Zoey.tc "Great job, [Zoey.c]. Of all the ways to die, you're going to starve to death next to Buckethead. What a glamorous ending."
    scene h431 with dissolve
    n "Just then, [Mariana.c] approaches, dragging a heavy metal cylinder across the floor. It's an old, rusty propane tank. She taps the tank with her free hand, then raises the revolver slightly, looking between the two."
    Mariana.c "[Zoey.c]. This... and that. Boom?"
    scene h432 with dissolve
    n "[Zoey.c]'s face suddenly lights up, a smile spreading across her lips."
    Zoey.c "BOOM! HELL YES! Get that propane tank over by the doors. I'll grab something from over there. This might actually work!"
    scene h433 with dissolve
    Zoey.tc "Guess I was wrong. [Calysta.c] isn't completely useless after all."
    scene h434 with dissolve
    n "Meanwhile, [Mariana.c] hauls the propane tank up the stairs and sets it right up against the locked double doors."
    Mariana.c "[Zoey.c]! Come here! I got it!"
    Zoey.c "Coming!"
    scene h435 with dissolve
    n "[Zoey.c] props [Calysta.c]'s portrait up against the tank. Perfectly centered. Like a bullseye."
    Zoey.c "There. Our little safety shield. Should buy us at least a millisecond."
    scene h436 with dissolve
    n "[Zoey.c] can't help grinning at the sight of [Calysta.c]'s portrait propped against the propane tank."
    Zoey.tc "Oh, this is going to be satisfying. I really should've thought of this sooner."

    scene h437 with dissolve
    Calysta.c "A portrait as a shield? Truly, a stroke of genius."
    Calysta.c "Desperation really does make people stupid, doesn't it?"

    scene h438 with dissolve
    Harmony.c "{i}(smiling){/i} Good thing you put the painting there, [Zoey.short_name]."
    Harmony.c "At least this bitch is going to be useful once in her life."
    Harmony.c "Now, let's get the hell out of here."
    scene h439 with dissolve
    n "[Mariana.c] reaches out from behind and gently grips [Zoey.c]'s shoulder."
    Mariana.c "Okay, [Zoey.c]. Take a deep breath. Don't rush. Count down from three before you shoot, and..."
    Zoey.c "{i}(squinting at [Calysta.c]'s portrait){/i} Yeah, yeah, I know. Aim for the head. Easy peasy."
    scene h440 with dissolve
    n "[Zoey.c] takes one last breath and pulls back the hammer. {i}Click.{/i}"
    scene h441 with dissolve
    n "[Zoey.c] shuts her eyes, taking a moment to gather herself. [Mariana.c] edges closer behind her, barely able to hide her anxiety."
    Zoey.c "Three..."
    scene h442 with dissolve
    n "[Mariana.c] wraps her arms around [Zoey.c] from behind, holding on tightly."
    Zoey.c "Two..."
    Zoey.c "One."
    scene h443 with dissolve
    n "{b}BANG!{/b}"
    scene h444 with vpunch
    n "{b}KABOOOOOM!{/b}"
    n "The tank explodes. [Mariana.c] instantly yanks [Zoey.c] to the side and throws herself over her, shielding her from the blast."
    n "Fire and smoke consume the room. Debris tears through the air as pieces of wood and stone crash down all around them."
    scene h445 with dissolve
    n "They slowly push themselves off the floor. [Mariana.c] holds a hand over her ringing ear. [Zoey.c] winces, trying to shake off the blast."
    Mariana.c "{i}(coughing){/i} [Zoey.c], are you hurt?"
    Zoey.c "{i}(coughing){/i} Yep, I'm fine. My ears might disagree, though."
    Mariana.c "¡Ay, gracias a Dios! Mine too, mija. I can barely hear a thing!"
    scene h446 with dissolve
    n "As they slowly get back to their feet, pale shafts of sunlight pierce the dusty haze, casting a warm glow across the ruined basement."
    Zoey.c "Finally, some sunlight. I was starting to forget what it looked like."

    scene h447 with dissolve
    n "They climb over the rubble and finally make their way outside. The fresh air and the sight of open sky bring smiles to their faces."
    Zoey.c "No more haunted mansions. Deal, [Mariana.c]?"
    Mariana.c "¡Sí! No more haunted houses. Next time, somewhere a little less scary, por favor."
    scene h448 with dissolve
    n "They make their way away from the mansion, leaving its dark halls and forgotten dead behind."
    Zoey.c "Okay, the motorcycle is our only lead. The basement exit is right behind us, so it must've come from somewhere up ahead."
    Zoey.c "Let's check the perimeter and look for anything unusual. Tire tracks, maybe."
    scene h449 with dissolve
    n "Then, through a gap in the trees, [Zoey.c] catches sight of a building. A guard is standing nearby."
    Zoey.c "Or, you know, a guy in a suit standing outside an abandoned building. That's not suspicious at all."
    Zoey.c "You seeing this, [Mariana.c]?"
    Mariana.c "Sí... Something's not right here."
    Zoey.c "Let's get a little closer and see what we're dealing with."

    scene h450 with dissolve
    n "They crouch low in the tall, yellow grass, keeping their eyes on the man standing guard ahead. [Zoey.c] already has her gun drawn."
    Zoey.c "{i}(whispering){/i} Any idea what this asshole is guarding?"
    Mariana.c "{i}(whispering){/i} No sé, mija. But I doubt he's here to welcome visitors."

    scene h451 with dissolve
    n "The guard scans the area, completely unaware of their presence. Behind him looms an old factory. It looks abandoned, but perhaps that's exactly how it's meant to look."
    Zoey.c "{i}(whispering){/i} No one else around... and no sign of the motorcycle, either."

    scene h452 with dissolve
    n "[Zoey.c] narrows her eyes and lines up the shot."
    Zoey.c "{i}(whispering){/i} A little bullet to the leg, and his guard duty is over."

    scene h453choice with dissolve
    n "[Mariana.c] reaches over and places a firm hand on [Zoey.c]'s shoulder."
    Mariana.c "{i}(whispering){/i} No, no, mija! One little bang and we have the whole building chasing us. ¡Qué desastre!"
    Mariana.c "{i}(whispering){/i} I have a better idea."
    scene h454choice with dissolve
    n "[Mariana.c] pulls her top aside, revealing her breasts. A faint blush spreads across her cheeks."
    Mariana.c "{i}(whispering){/i} I show him these... he looks here. You go behind him and... bonk! Good night, señor!"
    n "[Zoey.c] pauses to consider the plan. Boobs, bonks, and no gunfire. Somehow, it actually sounds like the better option."
    Zoey.tc "I can't say I hate the idea. One thing's for sure: a pair of boobs can disarm a man faster than a gun ever could."
    Zoey.tc "But maybe I should be the one doing the flashing, and let [Mariana.c] handle the bonking."
    menu:
        "Let [Mariana.c] be the bait.":
            scene h455 with dissolve
            n "And just like that, Operation Boobs and Bonk was officially a go."
            Zoey.c "Okay, okay. But if he gets handsy, I'm forgetting the whole stealth thing and making this a very loud operation."
            Mariana.c "{i}(smiling){/i} Deal."
            scene h456m1 with dissolve
            n "[Mariana.c] steps out of the grass and walks straight toward the guard, swaying her hips like she's on a runway."
            Mariana.tc "Okay, [Mariana.c]. Nice and easy. Just walk... no falling, no tripping. ¡Por favor!"
            scene h456m2 with dissolve
            n "The guard suddenly whirls around, his hand going straight for his gun. Before [Mariana.c] can react, he's already aiming it at her."
            Bodyguard.c "Hey! Stop right there! Who the hell are you?!"
            scene h456m3 with dissolve
            n "[Mariana.c] quickly raises both hands, giving the guard her most innocent smile."
            Mariana.c "Hola, señor! We were having a little camping trip, but now... ay, Dios, we are lost!"
            Mariana.c "I've been walking for HOURS! The bugs are eating me alive! And then I see something big and hairy in the bushes. A bear? A dog? Ay, Dios, I don't stay to find out!"
            scene h456m4 with dissolve
            n "Behind the guard, [Zoey.c] creeps forward, silent as a cat. She doesn't notice the long shape slithering through the grass right behind her."
            Zoey.c "Okay, bonking him is tempting... but maybe I should give the guy a chance to answer a few questions first."

            scene h456m5 with dissolve
            Bodyguard.c "{i}(suspicious){/i} Camping? Out here? This is private property, lady."
            Mariana.c "Private? Ay, Dios! Nobody tell me! You need a BIG sign, señor. How am I supposed to know? I am not a mind reader!"
            scene h456m6 with vpunch
            n "A sudden hiss breaks the silence, dangerously close behind [Zoey.c]."
            n "Like any opportunistic predator, the snake goes straight for the largest, softest target available."
            Zoey.c "SNAKE! OH MY GOD! GET IT OFF ME! WHAT THE FUCK?!"
            scene h456m7 with dissolve
            n "A faint rustling behind him catches the guard's attention. His eyes dart toward the sound as he slowly begins to turn."
            scene h456m8 with dissolve
            n "[Mariana.c] notices the guard's attention shifting toward the noise. Without a second thought, she quickly pulls off her jacket."
            Mariana.c "¡Ay, señor! Such a handsome man, and you point a gun at a poor lady? Where are your manners?"
            Mariana.c "Why don't you put that scary gun away and come a little closer? I promise, I don't bite!"
            scene h456m9 with dissolve
            Mariana.c "¿Te gusta, handsome? Don't be shy. Put those hands to good use, hmm?"
            n "It works. The guard forgets all about the noise. He reaches out and grabs her breast."
            Bodyguard.c "{i}(smirking){/i} You're certainly not shy, are you?"
            n "As the guard keeps his attention on her, [Mariana.c] glances over his shoulder, her eyes widening in disbelief."
            scene h456m10 with dissolve
            n "A moment later, the cold muzzle of a revolver presses against the back of the guard's head. Standing right behind him is [Zoey.c], the revolver in one hand... and the snake's head in the other."
            Zoey.c "DON'T EVEN THINK ABOUT TURNING AROUND, ASSHOLE!"
            Zoey.c "Try anything, and my little friend here gets a new playmate!"
            scene h456m11 with dissolve
            n "[Mariana.c] snatches the handcuffs from his belt, pulls his arms behind his back, and snaps the cuffs around his wrists."
            Mariana.c "¡Listo! See? I told you those hands would come in handy. Look at them now, wearing pretty little bracelets!"
            scene h456m12 with dissolve
            n "[Zoey.c] tosses the snake into the grass, grabs the guard by the throat, and shoves the revolver in his face."
            n "The look on [Zoey.c]'s face makes one thing clear: she's in no mood for anyone's bullshit."
            Zoey.c "So, are you gonna tell me where she is, or are we doing this the hard way?"
            Zoey.c "[Rachel.c!u]. That's her name. Ring any bells?"
            scene h456m13 with dissolve
            n "Instead of answering, the guard bursts into laughter, as if [Zoey.c]'s threat were the funniest thing he'd heard all day."
            Bodyguard.c "Never heard of the bitch. What's the matter, little girl? Finger too shaky to pull the trigger?"
            scene h456m14 with hpunch
            n "[Zoey.c] swings the revolver, bringing its grip down hard against the side of his head. He crumples to the ground, unconscious."
            Zoey.c "Wrong answer."
        "Play the bait yourself.":
            scene h456z1 with dissolve
            n "And just like that, Operation Boobs and Bonk was officially a go."
            Zoey.c "Okay, I'll distract Mr. Tough Guy over there. You handle the sneaky part."
            Mariana.c "[Zoey.c]..."
            Zoey.c "Just be careful. I'd rather not have to improvise a second rescue mission."
            scene h456z2 with dissolve
            n "[Zoey.c] rises to her feet and heads straight for the guard."
            Zoey.tc "Okay, [Zoey.c]. The usual routine. Smile, act charming, and try not to get shot."
            scene h456m2 with dissolve
            n "The guard suddenly whirls around, his hand going straight for his gun. Before [Zoey.c] can react, he's already aiming it at her."
            Bodyguard.c "Hey! Stop right there! Who the hell are you?!"

            scene h456z3 with dissolve
            n "Big eyes. Innocent face. Maximum lost-puppy energy."
            Zoey.c "Hi! Oh, thank God, a person! I'm sorry, I didn't mean to sneak up on you!"
            Zoey.c "My boyfriend thought it would be romantic to take me camping. You know, fresh air, stars, quality time..."
            Zoey.c "Well, he got lost looking for firewood, I got attacked by a swarm of mosquitoes, and something stole our food!"

            scene h456z4 with dissolve
            n "While [Zoey.c] keeps the guard distracted, [Mariana.c] quietly sneaks up behind him, slowly closing the distance."
            scene h456z5 with dissolve
            n "With her jacket off, [Zoey.c] makes sure the guard's eyes stay on her."
            Zoey.c "So, I've had a pretty rough day, as you can see. And now that it's getting dark... I'm starting to think I could use a little company tonight."
            Zoey.c "Maybe a strong man with a pair of strong hands could make the rest of my evening a little more interesting..."
            Zoey.c "And I bet nobody would even notice if you took a couple of hours off. Right?"
            scene h456z6 with dissolve
            Zoey.c "Go ahead, feel it. I promise I won't tell your boss."
            n "The guard takes the bait, one hand grabbing [Zoey.c]'s breast while his attention remains completely fixed on her."
            n "Meanwhile, [Mariana.c] quietly slips into position behind him, ready to make her move."
            Zoey.tc "Go on, buddy. Enjoy your little moment. It's all downhill from here."
            scene h456z7 with dissolve
            n "[Mariana.c] presses the muzzle of the revolver firmly against the back of his head."
            Mariana.c "¡QUIETO! TAKE YOUR HAND OFF HER. SLOWLY!"
            scene h456z8 with dissolve
            n "[Zoey.c] snatches the handcuffs from his belt, pulls his arms behind his back, and snaps the cuffs around his wrists."
            Zoey.tc "Let's see if this piece of shit has anything useful to say."
            scene h456m12 with dissolve
            n "[Zoey.c] slips her jacket back on, takes the revolver from [Mariana.c], then grabs the guard by the throat and presses the muzzle against his face."
            Zoey.c "So, are you gonna tell me where she is, or are we doing this the hard way?"
            Zoey.c "[Rachel.c!u]. That's her name. Ring any bells?"
            scene h456m13 with dissolve
            n "Instead of answering, the guard bursts into laughter, as if [Zoey.c]'s threat were the funniest thing he'd heard all day."
            Bodyguard.c "Never heard of the bitch. What's the matter, little girl? Finger too shaky to pull the trigger?"
            scene h456m14 with hpunch
            n "[Zoey.c] swings the revolver, bringing its grip down hard against the side of his head. He crumples to the ground, unconscious."
            Zoey.c "Wrong answer."
    scene h457 with dissolve
    n "They slip past the outer gate and head toward the factory as a thick fog slowly rolls in from the forest behind them. [Zoey.c] keeps her revolver at the ready."
    n "The place looks completely abandoned. Which, considering they're looking for a missing girl, isn't exactly reassuring."
    scene h458 with dissolve
    n "[Zoey.c] leans against the door, holding her breath as she listens. Nothing. Complete silence."
    Mariana.c "(whispering) Easy, mija. I'm right behind you. Take it slow."
    Zoey.tc "She's in there... I know she is. Just hang on, [Rachel.c]. We're coming."
    scene h459 with hpunch
    n "So much for stealth. [Zoey.c] kicks the door open and rushes inside, her revolver raised and ready."
    Zoey.c "HANDS IN THE AIR, MOTHERFUCKERS! NOBODY MOVE!"
    scene h460 with dissolve
    n "Nobody moves. Because nobody's there."
    n "The factory is empty. Dust and rust are all that's left. The silence feels heavier than ever. [Mariana.c] gently places a hand on [Zoey.c]'s shoulder as her lower lip begins to tremble."
    Zoey.c "{i}(quietly){/i} No. No, no, no..."
    scene h461 with dissolve
    n "Then she sees it. A lone chair sits in the middle of the empty room. A knot forms in [Zoey.c]'s stomach."
    n "For a moment, she can't help picturing [Rachel.c] sitting there, alone and helpless."
    scene h462 with dissolve
    n "The revolver slips from [Zoey.c]'s trembling fingers and crashes onto the concrete floor, breaking the silence."
    n "[Zoey.c] crouches in front of the chair, slowly dragging her fingertips across the seat. When she pulls her hand back, a dark, dried smear marks her fingers. Blood."
    Zoey.c "[Rachel.c]..."
    scene h463 with dissolve
    n "Her legs give out, and she crumples to the floor. The horrible possibility she'd been trying so hard to ignore finally hits her with full force."
    n "She buries her face in her hands, her shoulders shaking with silent sobs. For the first time, [Zoey.c] has no words, no jokes, nothing to hide behind."

    scene h464 with dissolve
    n "[Mariana.c] kneels behind [Zoey.c], gently wrapping her arms around her and holding her close."
    Mariana.c "Shhh... Shhh. We don't know anything yet, [Zoey.c]. Blood doesn't mean... it doesn't mean what you're thinking. Please, don't think like that."
    scene h465 with dissolve
    n "[Mariana.c] leans in close, bringing her face near [Zoey.c]'s, her voice gentle but firm."
    Mariana.c "Listen to me, [Zoey.c]. We're going to find her. We don't know what happened here, and we have no reason to believe the worst just yet."
    Mariana.c "Whatever happens, we'll face it together. I promise you, you're not going through this alone."

    scene h466 with dissolve
    n "[Zoey.c] throws her arms around [Mariana.c], clinging to her as if she's the only thing keeping her from falling apart."
    Zoey.c "Thank you..."
    call screen transition_screen(_("TWO HOURS LATER. SOMEWHERE ELSE.")) with dissolve
    scene h467 with dissolve
    n "The morning light creeps into the room, falling across scattered sleeping pills, a bottle of whiskey, and a pistol. The remnants of another long, sleepless night."
    n "Nearby, a small framed oil portrait depicts a woman with a cruel, knowing smile."
    scene h468 with dissolve
    n "Lying on a thin mattress on the bare floor, a woman sleeps in black panties and a loose gray top."
    scene h469 with dissolve
    n "A man approaches the mattress, a cup of coffee in hand. He glances down at her, hesitating for a moment before gently clearing his throat."
    Desmond.c "Ma'am... I apologize for the interruption, but we have a situation."
    scene h470 with dissolve
    n "His voice pulls her from sleep. She slowly opens her eyes, blinking against the morning light as she lifts her head."
    Celeste.c "What do you want?"
    scene h471 with dissolve
    n "She pushes herself upright, rubbing her temples as the heaviness in her head refuses to fade."
    Desmond.c "I'm afraid someone broke into your mansion earlier this morning..."
    Celeste.c "Locals?"
    scene h472 with dissolve
    n "As [Desmond.c] continues his report, she reaches for the small framed portrait, holding it gently in her hands. Her gaze lingers on the woman's smile, and for a fleeting moment, her expression softens."
    Celeste.tc "Dark mother..."
    Desmond.c "No, ma'am. Two women. We ran their faces through our database, but neither came up."
    scene h473 with dissolve
    Desmond.c "From what we can tell, they blew the basement door open on their way out and headed straight for the factory."
    n "With each passing word, the warmth in her eyes fades, replaced by something far colder lurking beneath the surface."
    n "She gently lowers the portrait to the floor, then picks up her pistol and its magazine."
    scene h474 with dissolve
    n "{i}Click.{/i} The magazine locks into place, cutting through [Desmond.c]'s report."
    Desmond.c "When we got word of the breach, I immediately headed there with a team. We found the guard unconscious, and the two women were already inside."
    scene h475 with dissolve
    Desmond.c "They managed to slip out through the back exit. By the time we got outside, they'd already slashed our tires. We had no way to pursue them."
    n "She hadn't even been awake for two minutes, and already she was hearing about two women, an unconscious guard, a blown-out basement door, and a string of excuses from her highly trained men."
    scene h476 with dissolve
    Desmond.c "There's... one more problem, ma'am. It's [Victor.c]."
    n "Her eyes meet her reflection in the mirror. Lately, something about her feels different, as though a part of her has quietly slipped away, leaving behind a vulnerability she barely recognizes."
    Desmond.c "The others have been cooperative, but [Victor.c] has been difficult to reach lately. He hasn't responded to any of our requests to run the two women's faces through his database."
    scene h477 with dissolve
    n "No breakfast, no coffee, not even a chance to wash her face, and already the morning was testing the limits of her patience."
    Desmond.c "There's... another concern, ma'am. Some people within the organization are beginning to question your leadership. They're... saying you've grown weak."
    n "And that was the last straw. The last trace of restraint vanished from her face."
    scene h478 with dissolve
    Celeste.c "So, let me get this straight."
    Celeste.c "Two women break into my mansion, blow the basement door open, then head to my factory, knock out one of my guards, and simply ride off?"
    Celeste.c "And you're telling me not one of you could stop them?"
    
    scene h479 with dissolve
    n "He struggles to swallow as she holds his face, her touch almost tender. Somehow, that only makes it more terrifying."
    Desmond.c  "We... we had the helicopter sweep the city and surrounding roads, ma'am, but... we couldn't find any trace of them."
    scene h480 with dissolve
    n "In one swift movement, her hand shifts to his throat, her fingers tightening into a firm, unforgiving grip."
    Celeste.c "TWO GIRLS."
    Celeste.c "I don't remember asking for your pathetic excuses."
    Celeste.c "Do you remember what happened to Mike?"
    Desmond.c "{i}(choking){/i} Y-yes..."
    Celeste.c "The only difference between you and him is that you're prettier."
    Celeste.c "But that won't save you forever."
    scene h481 with dissolve
    n "Then she kisses him passionately, as though the anger that had just tightened around his throat had found its way to her lips."
    scene h482 with dissolve
    n "Lost in the intensity of the kiss, his grip on the cup falters. It slips through his fingers and shatters on the floor."
    n "When she finally pulls away, she gives his cheek a gentle, almost affectionate pat."
    Celeste.c "You're not going to disappoint me, are you, love?"
    Desmond.c "Of course not, ma'am. We'll find them both."
    scene h483 with dissolve
    Celeste.c "You'd better be, [Desmond.c]. You'd better be."
    Celeste.c "Now, get me another coffee."
    n "As [Desmond.c] steps out to get her a fresh cup of coffee, she gets ready to leave. A long shirt for cover, a dagger for trouble. That's all she needs."
    scene h484 with dissolve
    n "All that power, all that money, and yet her room holds little more than a locked chest and an old wardrobe."
    n "She turns and strides toward the door."
    scene h485 with dissolve
    n "From the outside, the place looks less like a hideout and more like a small military outpost. Armed men patrol the grounds, tents are stocked with weapons, and a helicopter sits nearby."
    n "The compound itself is tucked away among rows of industrial buildings, well hidden from prying eyes."
    scene h486 with dissolve
    n "The men protecting [Celeste.c] aren't ordinary bodyguards. They're handpicked from military and law enforcement ranks, men trained to kill without hesitation. Their loyalty is absolute."
    n "They'd follow her into hell itself without ever questioning the cost."
    Bodyguard.c "Good morning, Boss."
    scene h487 with dissolve
    n "Beyond the entrance lies a makeshift command center. A wall of monitors flickers in the dim light, while a technician sits before them, nervously watching the screens."
    Celeste.c "Show me."
    Operator.c "Y-yes, ma'am. Right away."
    scene h488 with dissolve
    Operator.c "I'm sorry about the image quality, ma'am. The cameras at both locations are outdated."
    scene h489 with dissolve
    Operator.c "I've tried enhancing the clearest frames, but I'm afraid this is the best I can do, ma'am."
    Operator.c "This footage was recorded about three hours ago. One of the intruders has short blue hair, while the other has long brown hair."
    Operator.c "Camera 4, the one covering the basement, was destroyed a long time ago. So we have no recordings of what happened down there."
    scene h490 with dissolve
    Operator.c "The blue-haired woman appears to be the one carrying the weapon throughout the incident. She's also the one who rode off on the motorcycle."
    Operator.c "We conducted an aerial search of the surrounding area, but came up empty. Our best guess is that they headed toward Bangerville, which is entirely controlled by [Victor.c]'s men."
    n "While the operator explains their failure, [Zoey.c] casually turns toward the camera and gives [Celeste.c] a little something to remember her by."
    scene h491 with dissolve
    n "She stares at the screen, her face growing colder by the second. Beneath that icy expression, something far more vicious is beginning to stir."
    Celeste.c "{i}(quietly){/i} Well, hello there."
    scene h492 with dissolve
    n "On the screen, [Zoey.c] takes aim at the camera and pulls the trigger, delivering one final little gift to [Celeste.c]."
    Operator.c "{i}(gulping){/i} And... that's the last frame we have, ma'am. After that, it's nothing but static."
    Celeste.c "Print her picture and send it to everyone we know."
    Operator.c "Understood. I'll have it circulated immediately."
    scene h493 with dissolve
    n "[Celeste.c] storms out of the tent, leaving the last of her patience behind."
    Celeste.c "Get everyone ready. We're moving on Bangerville."
    Bodyguard.c "Right away!"
    Desmond.c "Where are we going?"
    Celeste.c "{i}(pulling out her pistol){/i} To pay [Victor.c] a visit. It's been too long."
    scene h494 with dissolve
    n "With the pistol in hand, [Celeste.c] makes her way toward the helicopter, leaving little doubt about the kind of visit she's planning."
    Desmond.c "But what about the others? Our partners?"
    Celeste.c "What about them?"
    Desmond.c "They'll see this as an act of war."
    Celeste.c "Not my concern."
    Desmond.c "But..."
    Celeste.c "I won't repeat myself. Get the chopper ready."
    Desmond.c "Yes, ma'am."
    scene h495 with dissolve
    n "Within moments, they're both aboard. [Desmond.c] starts the engine and gets ready for takeoff."
    n "The rotor blades whip the dust into a frenzy, while [Celeste.c] carries a far more dangerous storm with her."
    scene h496 with dissolve
    n "The helicopter glides over the city before banking toward the distant hills."
    Desmond.c "Are we going to kill him?"
    Celeste.c "No. Can't say the same for the rest of his men, though."
    Celeste.c "Think of it as a little reminder of our friendship."
    Desmond.c "Are you sure about this? We're going to be heavily outnumbered."
    Celeste.c "Then it's time to tip the scales."
    scene h497 with dissolve
    Celeste.c "There it is. Don't bother landing. Just get me close enough."
    Celeste.c "Once I'm down, head around back and make sure they hear you coming."
    Desmond.c "Roger that."
    scene h498 with dissolve
    n "[Victor.c]'s enormous mansion looms ahead. Armed men rush outside, scrambling to take aim at the approaching helicopter."
    scene h499 with dissolve
    n "The helicopter unleashes a barrage of gunfire, sweeping across the men below."
    n "With the entrance now clear, [Desmond.c] dips the helicopter closer to the ground, positioning it for [Celeste.c]'s jump."
    scene h500 with dissolve
    n "[Celeste.c] jumps from the helicopter and lands in a crouch, her eyes locked on the mansion like a predator closing in on its prey."
    Celeste.tc "I do hope [Victor.c] is home."
    scene h501 with dissolve
    n "Armed men flood out of the mansion, surrounding [Celeste.c] as they approach with their rifles raised."
    Bodyguard.c "Move! MOVE! Don't let that bitch get any closer! Shoot her on sight!"
    scene h502 with dissolve
    n "[Celeste.c] calmly closes the distance between them, as though she's the one they should be afraid of."
    Celeste.tc "And here comes the welcoming party."
    scene h503 with dissolve
    Bodyguard.c "There she is! Take her out!"
    n "And with that, the bullets start flying again, this time straight toward [Celeste.c]."
    scene h504 with dissolve
    n "[Celeste.c] returns the warm welcome in her own way."
    n "For most people, this is considered a gunfight, but for criminals, it's just another way of saying hello."
    scene h505 with dissolve
    n "Two shots. Two bodies hit the ground."
    n "[Victor.c]'s payroll is shrinking by the minute."
    n "[Celeste.c] is practically doing him a favor. Fewer employees, fewer salaries to worry about."
    scene h506 with dissolve
    n "[Celeste.c] hurries toward the mansion as the helicopter circles behind it, its rotors thundering overhead."
    n "There's something universal about men and helicopters: put one overhead, and every head turns."
    n "And for [Celeste.c], it's the perfect chance to slip into the mansion unnoticed."
    scene h507 with dissolve
    n "She reaches the front door, finger on the trigger, and glances around. Not a soul in sight."
    n "Meanwhile, the back of the mansion is alive with gunfire, thanks to [Desmond.c]'s little distraction."
    scene h508 with dissolve
    n "She slips inside unnoticed. A guard stands by the glass doors, completely absorbed in the chaos outside, blissfully unaware of the danger standing right behind him."
    
    scene h509 with dissolve
    n "In one fluid motion, she wraps an arm around his neck and presses the muzzle of her pistol against the back of his head."
    Celeste.c "{i}(whispering){/i} Shhh. Don't make this worse than it already is."
    n "[Celeste.c] has all the charm of an unexpected visit from the taxman: showing up at the worst possible moment and already making demands."
    scene h510 with dissolve
    n "Two more guards storm into the hall, both pistols trained directly on [Celeste.c]."
    Customer.c "Drop it! Drop the gun, lady! NOW!"
    n "Apparently, not everyone is willing to settle their outstanding debts."
    scene h511 with dissolve
    n "For a moment, the room is about as cheerful as a funeral."
    n "It's the sort of awkward meeting where nobody wants to make the first move, mostly because everyone is armed."
    Celeste.c "No."
    scene h512 with dissolve
    Celeste.c "You first."
    n "[Celeste.c] decides to settle the disagreement with a few rather pointed arguments."
    n "And her opening argument is met with a rather loud rebuttal."
    scene h513 with dissolve
    n "Once again, the air fills with bullets, and diplomacy goes out the window."
    n "One guard hits the floor, but his partner keeps shooting as if nothing happened."
    n "It's almost as if someone asked how cheap human life is, and the room simply answered, 'Yes.'"
    scene h514 with dissolve
    n "[Celeste.c] pulls her hostage into the line of fire as bullets tear through the hall, leaving him to take every shot meant for her."
    n "One, two, three... seven. Almost like a kid guessing his way through a math test, [Celeste.c] waits for him to run out of bullets."
    scene h515 with dissolve
    n "As her hostage finally crumples to the floor, [Celeste.c] rises from behind him and fires. The last guard goes down."
    n "Less than two minutes in, and [Victor.c]'s already lost seven employees. God knows how many more are clocking out behind the mansion."
    n "At this rate, maybe [Celeste.c] deserves a seat in his accounting department."
    scene h516 with dissolve
    n "Years of training, expensive equipment, a generous paycheck... all wasted on a morning when one barely dressed woman decides to ruin everyone's day."
    n "As [Celeste.c] moves deeper into the mansion, [Victor.c]'s taste in interior design becomes painfully obvious."
    n "Marble floors, gold accents, paintings worth more than most people's houses. Subtlety clearly wasn't part of the budget."
  
    scene h517 with dissolve
    n "For a mansion that seemed to have an army guarding it, it's surprisingly quiet inside. Something about that silence doesn't sit right with her."
    scene h518 with dissolve
    n "Oversized rooms, ridiculously expensive furniture, crystal chandeliers... Looks like business has been pretty good to [Victor.c] lately."
    n "At least, it was until this morning."
    Celeste.tc "Now, where are you hiding, [Victor.c]?"
    scene h519 with vpunch
    n "The moment her attention shifts, a mountain of muscle crashes into her from behind, wrapping an arm around her throat and wrenching her gun hand out of position."
    n "The crushing grip forces the air from her lungs. Her boots scrape across the marble as she struggles to regain her balance, momentarily overpowered by the huge man."
    scene h520 with dissolve
    n "His grip tightens around her wrist until she can no longer hold on. Her pistol clatters to the floor."
    scene h521 with vpunch
    n "A sudden, brutal shove sends her flying down the corridor before she slams against the cold marble floor."
    n "For a moment, the tide seems to turn against her."
    scene h522 with dissolve
    n "A sharp wave of pain runs through her body, leaving her struggling to get back on her feet."
    scene h523 with dissolve
    n "He throws his weight onto her, pressing her against the floor as his hand tightens around her throat."
    n "[Celeste.c] grabs his wrist, struggling to break his hold, but the man's grip is too strong."
    scene h524 with dissolve
    n "He forces a hand over her nose and mouth, cutting off what little air she can draw."
    n "She bucks beneath him, kicking and clawing at his arm, desperately trying to break free. Dark spots begin to creep across her vision."
    scene h525 with dissolve
    n "Just as the darkness begins to take hold, her eyes snap open, burning with a deep blood-red glow."
    n "The man feels something shift beneath his hands. Whatever he's holding down no longer feels quite human. He starts squeezing harder."
    scene h526 with dissolve
    n "Her fingers find the dagger at her thigh. In one swift motion, she pulls it free."
    scene h527 with vpunch
    n "In one savage motion, [Celeste.c] thrusts the blade into his neck. His breath catches, his grip falters, and a burst of blood stains the pale marble beneath them."
    Celeste.c "GET THE FUCK OFF ME!"
    scene h528 with dissolve
    n "The guard collapses on top of her, his blood spreading across her face, hands, and clothes. Beneath his lifeless weight, her eyes still burn with an eerie red glow."
    n "But she doesn't move. She just lies there, staring at the ceiling, her mind somewhere far away."
    call screen transition_screen(_("A VERY LONG TIME AGO...")) with dissolve
    scene h528a1 with dissolve
    n "Afternoon light spills across the old stone walls, slowly fading with the passing hours."
    n "[Celeste.c] stands by the window, watching the empty road, where hope seems to grow thinner with every passing hour."
    Celeste.tc "Just a little longer... He'll be home soon. He promised."
    scene h528a2 with dissolve
    n "Then, a gentle hand settles on her shoulder, pulling her away from the thoughts that have kept her company all afternoon."
    Matthias.c "Miss me?"
    Celeste.c "You have no idea."
    scene h528a3 with dissolve
    n "She turns, and there he is. Thinner than before, exhaustion written across his face, but alive."
    n "Her hands slowly find their way around his neck. For a moment, she simply looks at him, almost unable to believe he's finally home."
    Celeste.c "Tell me... did you find it?"
    Matthias.c "{i}(softly){/i} It's done, my love. We have it... though too many good men paid for it."
    Matthias.c "It was late at night. Most of my men were asleep when they came pouring out of the forest. By the time the first screams rang through the camp... some had already been killed in their sleep."
    Matthias.c "At first light, we gathered what remained of our forces and drove them back. We killed every last one we could find, but their leader managed to escape into the caves."
    Matthias.c "When we finally cornered him, he looked me straight in the eye and told me we were doing the Devil's work."
    Matthias.c "Said we had no right to be there... that his people had guarded those caves for generations."
    Matthias.c "And... those were his last words."
    scene h528a4 with dissolve
    n "She tightens her arms around his neck as tears stream down her cheeks. For now, nothing else matters but having him back."
    Celeste.c "{i}(through tears){/i} [Matthias.c]..."
    Celeste.c "After this, I want you to stay. No more campaigns, no more goodbyes. I want us to have a life together."
    Celeste.c "We can leave all of this behind. Just the two of us. No more running, no more fighting. I want to wake up beside you every morning."
    Matthias.c "I'm not going anywhere."
    scene h528a5 with dissolve
    n "She steps back slightly, taking a moment to admire the man she's missed for so long. A warm smile spreads across her face."
    Celeste.c "I love you, [Matthias.c]."
    Matthias.c "I love you too."
    scene h528a6 with dissolve
    n "Then she slowly slides her dress down off her shoulders, offering him a quiet invitation to share the moment with her."
    Celeste.c "{i}(softly){/i} Tonight, let's forget the rest of the world."
    Matthias.c "As you wish, my love."
    call screen transition_screen(_("BACK TO THE PRESENT...")) with dissolve
    scene h529 with dissolve
    n "Heavy footsteps approach from down the corridor. [Desmond.c] rushes in and immediately spots [Celeste.c] beneath the lifeless guard."
    Desmond.c "Ma'am? Can you hear me? Are you hurt?"
    Desmond.c "The mansion is secure, ma'am. We've got [Victor.c]. What are your orders?"
    scene h530 with dissolve
    n "She slowly pushes herself upright, one hand pressed against her temple. Her head pounds with every movement."
    Celeste.c "I'm fine. Just... give me a moment."
    n "She knows she's not fine. Something has been wrong for a very long time. And now, that same memory has clawed its way back to the surface."
    scene h531 with dissolve
    n "Blood on her clothes, fire in her eyes. She makes her way toward the lounge, trying to push the man's face from her mind."
    scene h532 with dissolve
    n "At last. [Victor.c], right where she wanted him. After spending so long digging holes for others, he's finally found himself at the bottom of one."
    scene h533 with dissolve
    Celeste.c "Leave us."
    Desmond.c "Of course, ma'am."
    scene h534 with dissolve
    n "One by one, the guards leave. The door closes, and silence settles over the room."
    n "Once, he had been the man she trusted above all others. Now he sat before her, a traitor awaiting his sentence."
    scene h535 with dissolve
    n "With one swift, forceful pull, she rips the tape from his mouth."
    Victor.c "Ah! [Celeste.c]. What a pleasant—"
    scene h536 with dissolve
    Celeste.c "Save it. You know exactly why I'm here."
    n "She slowly places her hand against his chest, feeling the steady rhythm beneath his shirt. An almost affectionate gesture, under very different circumstances."
    scene h537 with dissolve
    n "Expensive drinks, a comfy couch, a cozy fireplace... It's almost the perfect setting for a romantic afternoon, if you ignore the dead bodies scattered around the place."
    n "All that money, all that greed, all that power... [Victor.c] had mistaken it all for invincibility. He'd flown too close to the sun, and now he was about to pay the price."
    Celeste.c "There's something fascinating about rats, [Victor.c]. They're remarkably patient creatures."
    Celeste.c "They can spend years hiding beneath your floorboards, eating whatever you leave behind, never making a sound."
    scene h538 with dissolve
    Celeste.c "And by the time you realize they're there... they've already made a home out of everything you've built."
    Victor.c "Come on, now. It's just a little misunderstanding. Heh..."
    scene h539 with dissolve
    Celeste.c "A LITTLE misunderstanding?"
    Celeste.c "Did you forget who you're working for?"
    Victor.c "{i}(nervously){/i} You, of course."
    Celeste.c "Then you know exactly what I do to traitors."
    Celeste.c "You break the rules, and many pay the price."
    Celeste.c "Now, you're going to tell me who's been talking behind my back... unless you'd rather lose those pretty little eyes."
    Victor.c "Alright, alright! I may have heard a few rumors. Nothing concrete, just whispers here and there. You know how people talk."
    scene h540 with dissolve
    Celeste.c "No, I don't. Tell me."
    Victor.c "It's nothing, really. Just some people who don't know how to keep their mouths shut, y'know?"
    Celeste.c "Funny how this 'nothing' got loud enough to reach my ears. And you couldn't keep it under control?"
    scene h541 with dissolve
    Victor.c "No, no, it's not like that. They're all bark and no bite. Just a bunch of guys looking to make a quick buck, y'know?"
    Victor.c "They're just bitter because you get the bigger cut. That's all."
    
    scene h542 with dissolve
    n "She's behind him again in an instant, her hand clamped over his mouth."
    Celeste.c "So they tell you they want a piece of everything I've built, and you just sit there and LET THEM walk away?"
    Celeste.c "Did you forget what your job is, or are you asking me to find you a replacement?"
    Celeste.c "One more LITTLE misunderstanding, and you'll be leaving here without your head. Are we clear?"
    n "[Victor.c] nods frantically."
    Celeste.c "Good. Now. Tell me who's making noises in my organization."

    scene h543 with dissolve
    n "She releases him without another word, turning away as her fingers slowly work their way down the buttons of her bloodstained shirt."
    Victor.c "It's... Goldsmith."
    Victor.c "He thinks we're losing our grip. Says there's a new player in town..."
    Victor.c "Word is, the guy takes care of his own. Makes sure everyone gets a fair cut."
    Victor.c "Even offered me a seat at his table. Told him I was already sitting at yours."
    scene h544 with dissolve
    Celeste.c "So Goldsmith wants to switch sides? And who's this new face trying to take over my territory?"
    Celeste.c "And how long were you planning to keep this from me?"
   
    scene h545 with dissolve
    Victor.c "We don't know who's pulling the strings, but they've been swallowing up the smaller gangs."
    Victor.c "They offer money first, bullets if that doesn't work. Most take the money."
    Victor.c "They're keeping things quiet, too. No big shootouts, no unnecessary bloodshed. Just one crew after another falling under their thumb."

    scene h546 with dissolve
    Victor.c "You know how Goldsmith is. Wave enough money in front of him and he'll forget whose side he's on."
    Victor.c "I told him he was making a big mistake, but the stubborn bastard wouldn't listen."
   
    scene h547 with dissolve
    Victor.c "Then he started knocking on a few doors, trying to bring some of our people into the fold. And apparently, it's working."
    Celeste.c "So, I assume you've got some sort of plan to deal with this?"
    Victor.c "Yes, yes. I'm getting to that."

    scene h548 with dissolve
    Victor.c "Now, we could always put a bullet in him. Problem is, our partners wouldn't take kindly to that. And he's too high-profile. The cops would be crawling all over us for months."
    Victor.c "Our legitimate businesses would go down with him. We'd lose every clean operation we've got."
    Victor.c "But leave him breathing, and our enemies keep getting stronger. He knows where we operate, where we keep our money, everything. You think he'll keep his mouth shut? I wouldn't bet on it."
    scene h549 with dissolve
    n "She reaches over his shoulder, taking hold of his chin and turning his face toward her. His hat slips free, landing on the table with a soft thud."
    Celeste.c "STOP testing my patience and get to the point."
    Victor.c "Now, we can't kill him, but we can't just let him walk away either. Which brings us to option number three."
    Victor.c "I've got a little bird pretty high up in Goldsmith's nest. And believe me, she's got herself a front-row seat to everything."
    Victor.c "We let Goldsmith keep playing his little game. Gives us time to figure out who's really pulling the strings."
    Victor.c "Once we've got what we need, we give his new friends something to chew on. A few carefully placed pieces of evidence, and suddenly Goldsmith's looking like a rat in their house."
    Victor.c "After that? We sit back and let them do the dirty work."
    Victor.c "And once Goldsmith's out of the picture, we put their leader in the ground."
    Celeste.c "That's quite a lot of faith you're putting in a plan held together by lies."
    Celeste.c "I'd rather put a bullet in his head and be done with it."
    scene h550 with dissolve
    Victor.c "If we do that, the investigation will drag on forever. Sooner or later, it'll come back to fuck us in the ass."
    Victor.c "My way keeps the heat off us. Once the dust settles, our partners will know better than to go shopping for another boss."
    Victor.c "And I'll get my old territory back. Everybody wins."
    Celeste.c "You mean MY territory, right, [Victor.c]?"
    Victor.c "{i}(carefully){/i} Yes. Yes, of course."
    scene h551 with dissolve
    Celeste.c "You really like this hat, don't you, [Victor.c]? I imagine you'd like to keep wearing it while playing your little mafia game."
    Victor.c "{i}(hesitantly){/i} ...Yes?"
    Celeste.c "Good to hear. I have an offer for you."
    Celeste.c "[Desmond.c!u]! Bring me the pictures!"
    scene h552 with dissolve
    Celeste.c "Now, I ran into another little problem this morning. That's actually the real reason I'm here."
    Celeste.c "Think of this as an opportunity to prove you're still worth keeping around. And to give me a reason not to crush your head."
    Victor.c "{i}(nervously){/i} Of course. You name it."
    scene h553 with dissolve
    n "Still wearing his hat, she tightens her grip around [Victor.c]'s throat and raises one of the photographs inches from his face."
    Celeste.c "You've got 48 hours. Get your men together. I want every camera feed in the city checked. I don't care how you do it. Find this girl and bring her to me. Alive."
    Celeste.c "And as for Goldsmith... if he's still breathing when those 48 hours are up, you'd better start digging your own grave. Understood?"
   
    scene h554 with dissolve
    Victor.c "{i}(nervously){/i} Of course. Consider it done. Just one little detail... we should probably work out first."
    Victor.c "{i}(with a nervous chuckle){/i} You see, happy men work harder, and keeping them happy takes a little money."

    scene h555 with dissolve
    Celeste.c "You've made a good point. Sell your mansion and pay them."
    Celeste.c "And if they still need motivation, I have a few ideas for getting them in line."

    scene h556 with dissolve
    n "She tosses the dagger to the floor, then slowly kneels between his legs."
    n "After a brief silence, she lets out a soft sigh, her voice suddenly taking on a warmer tone."
    Celeste.c "I've been giving you quite a hard time today, haven't I?"
    Celeste.c "I think you deserve a little something in return."

    scene h557 with dissolve
    Celeste.c "So, want to take a little trip down memory lane, just this once?"
    Celeste.c "Back when you still had a waistline and a decent face?"
    Victor.c "{i}(after a brief hesitation){/i} Well... with you? Always."
    Celeste.c "After all, we've got a deal to seal. Wouldn't want you leaving here feeling neglected."
    Celeste.c "But once you've found the blue-haired girl and sorted out the Goldsmith situation, things will go back to the way they were. Understand?"
    Victor.c "Yes. Yes."
    menu:
        "Watch her seal the deal.":
            scene h558 with dissolve
            Celeste.c "Remember the motel in the desert?"
            Victor.c "How could I forget?"
            scene h559 with dissolve
            Celeste.c "You were the only person who made me feel something after all those years."
            Celeste.c "I trusted you, [Victor.c]. Something I rarely did with anyone."
            scene h560 with dissolve
            Celeste.c "If you hadn't screwed things up, we'd still be together. All of this could've been yours."
            Celeste.c "But no. You started keeping secrets, making decisions behind my back... You got too comfortable."
            Celeste.c "And you threw it all away for what? Some random girl? Pathetic."
            Celeste.c "We could've grown old together. Well... at least one of us."
            scene h561 with dissolve
            Celeste.c "Don't you think you've kept me waiting long enough for that apology?"
            n "She bends over and reaches back, stretching her ass wide open."
            Celeste.c "I won't forgive you, but let's see how hard you're willing to try."
            scene h562 with dissolve
            n "[Victor.c] takes her ass in both hands and keeps it spread open."
            n "And there it is. [Victor.c] is absolutely speechless, staring at her asshole like an old friend he hasn't seen in years."
            n "His tongue used to spend hours there. Judging by the eager twitch, it seems her ass is just as happy to see him again."
            call zvid181a from _call_zvid181a
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h563 with dissolve
            Celeste.c "What's the matter, [Victor.c]? Cat got your tongue?"
            Celeste.c "You certainly weren't this shy back in the day."
            scene h564 with dissolve
            n "Instead of answering, [Victor.c] buries his face in her ass."
            n "For a moment it feels like a quiet apology, his tongue sliding deeper into her hole."
    
            call zvid181 from _call_zvid181
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h565 with dissolve
            Celeste.c "Mmm... yes."
            Celeste.c "That's more like the [Victor.c] I remember. Keep going."
            scene h566 with dissolve
            n "It doesn't take long for [Victor.c] to get back into familiar territory. He remembers exactly which buttons to push, and how to push them."
            n "Even the hardest hearts have their softer corners. And beneath all that steel, [Celeste.c] was no exception."
            call zvid182 from _call_zvid182
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h567 with dissolve
            n "As [Victor.c] keeps moving his finger inside her, [Celeste.c]'s hard edges slowly melt away."
            Celeste.c "Don't you dare stop!"
            scene h568 with dissolve
            n "For [Victor.c], it's like handling a nuclear reactor that's about to blow. One wrong move could set the whole thing off. Only this time, he's not trying to prevent a disaster. He's trying to cause one."
            Celeste.c "{i}(gasping){/i} Ahh... there... that's it. Keep both fingers right there."
            n "Every big red button has been pushed. She's trembling, the pressure is building, and the whole thing is seconds away from blowing."
            call zvid183 from _call_zvid183
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h569 with dissolve
            n "And finally, [Celeste.c] explodes, a sharp cry tearing from her as she comes hard."
            Celeste.c "OH, FUCK YES!"
            n "Some things never change. And [Victor.c] still knows how to bring back old memories."
            call zvid184 from _call_zvid184
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h570 with dissolve
            n "She lies back on the floor, biting her lip, one hand resting on her breast as she savors the moment."
            n "Somewhere between the familiar touch and the old memories, she almost forgets how badly things ended between them."
            scene h571 with dissolve
            n "While [Victor.c] starts taking off his clothes, [Celeste.c] watches him, patiently waiting for him to join her."
            scene h572 with dissolve
            Celeste.c "Why don't you let me see how you really feel about me?"
            Celeste.c "All these years, I was the one calling the shots, and you were nothing more than my bodyguard."
            Celeste.c "Well, here's your chance to get even. Fuck me like you mean it."
            scene h573 with dissolve
            Victor.c "{i}(with a big grin){/i} Now you're speaking my language."
            n "[Celeste.c]'s words hit [Victor.c] like the sound of a gate swinging open in front of a bull that had been pawing the dirt for years. He was finally free to charge."
            scene h574 with dissolve
            n "Want to teach an evil boss a lesson? You have to put your dick where it hurts."
            n "And that's exactly what [Victor.c] has in mind. He doesn't plan on stopping until he's stretched her ass to its absolute limit."
            call zvid185 from _call_zvid185
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h575 with dissolve
            n "He takes his time, slowly sliding his cock inside her."
            Celeste.c "Look at you. Older, fatter, living in a palace, and yet you're still taking orders from me. Funny how nothing's really changed, isn't it?"
            call zvid186 from _call_zvid186
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h576 with dissolve
            n "[Celeste.c]'s little motivational speech seems to be working wonders on [Victor.c]. But she isn't done yet."
            n "Like a snake sinking its fangs into helpless prey, she keeps striking his weakest spots, letting each carefully chosen insult inject a little more venom."
            Celeste.c "You see, [Victor.c]? Even when I give you permission to take control, you still need me to tell you what to do."
            Celeste.c "Are you going to man up and fuck me properly, or would you rather I leave? You're getting boring already."
            scene h577 with dissolve
            n "Hearing those words, [Victor.c] pushes his cock all the way in, then starts thrusting harder than before."
            call zvid187 from _call_zvid187
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h578 with dissolve
            Celeste.c "{i}(moaning){/i} Fuck... finally."
            Celeste.c "That's more like it."
            Victor.c "Still think I'm taking orders?"
            n "She's been pushing all his buttons, trying to get under his skin. Now that she's finally gotten the reaction she wanted, her sharp tongue is too busy moaning to keep talking."
            call zvid188 from _call_zvid188
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h579 with dissolve
            n "Whatever patience he had left disappears. [Victor.c] picks up the pace, thrusting harder and deeper as the sound of their bodies fills the room."
            Victor.c "Ahh... Take it bitch."
            call zvid189 from _call_zvid189
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h580 with dissolve
            n "Things are finally getting serious. He grips her ankle with one hand and her foot with the other, keeping his cock buried deep in her ass."
            n "[Celeste.c] quietly stares into his eyes. For a brief moment, she almost feels like she's looking at the man she fell in love with all those years ago."
            n "It's almost starting to look romantic, if these two weren't such ruthless criminals."
            call zvid190 from _call_zvid190
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h581 with dissolve
            n "[Victor.c]'s pace starts picking up again as [Celeste.c]'s feet brush against his face."
            n "After so long, she'd almost forgotten what it felt like to let someone else take control for a change."
            call zvid191 from _call_zvid191
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h582 with dissolve
            n "The moment turns wild as [Victor.c] spreads her legs wide, gripping them tightly as he gives in to raw, animalistic desire, thrusting deeper and harder without restraint."
            Victor.c "You like that, don't you? Huh?!"
            Celeste.c "Nope. Still think you're a loser."
            call zvid192 from _call_zvid192
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h583 with dissolve
            n "[Celeste.c] rolls onto her side, one hand wrapped around [Victor.c]'s cock as he slowly slides two fingers into her ass."
            Celeste.c "You want to impress me? Then give me something worth remembering."
            Celeste.c "Maybe then I'll take you seriously again. Who knows?"
            # call zvid193 from _call_zvid193
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h584 with dissolve
            n "[Victor.c] tightens his grip around her throat, slowly easing himself back inside her."
            Celeste.c "What's wrong, [Victor.c]? Getting a little worked up?"
            call zvid194 from _call_zvid194
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h585 with dissolve
            n "And then, [Victor.c] suddenly picks up the intensity, thrusting harder than before."
            Celeste.c "{i}(gasping){/i} AAAHHH...!"
            #call zvid195 from _call_zvid195
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h586 with dissolve
            Victor.c "Still think I'm a loser, sweetheart?"
            Celeste.c "Ohhh... fuck yes, you are!"
            n "Just like old times, [Celeste.c] gets exactly what she wants, while [Victor.c] finds himself falling for her all over again."
            call zvid196 from _call_zvid196
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h587 with dissolve
            n "With every thrust, [Celeste.c] can feel [Victor.c] getting closer to the edge."
            n "She knows the signs by heart. After all these years, [Victor.c] hasn't changed much."
            #call zvid197 from _call_zvid197
            #$ config.menu_include_disabled = False
            #$ side_choice = False
            scene h588 with dissolve
            Celeste.c "Don't hold back now. I want everything you've got."
            n "For [Celeste.c], it's never enough. She wants everything he has: every last dollar in his pocket and every last drop of cum in his balls. No exceptions."
            
            call zvid198 from _call_zvid198
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h589 with dissolve
            Victor.c "{i}(voice breaking){/i} Fuck... take it... take all of it..."
            Celeste.c "{i}(breathless){/i} Yes... empty your balls in me..."
            call zvid199 from _call_zvid199
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h590 with dissolve
            n "With one final push, [Victor.c]'s cock twitched violently inside her. His balls drew up tight, and he unloaded, blasting thick, heavy spurts of cum straight into her guts."
            n "He stayed buried as deep as he could, grinding against her as he kept pumping her full."
            Victor.c "{i}(deep groan){/i} AAAAAHHHH... FUCK... AHHHH...!"
           
            scene h591 with dissolve
            n "Aftershocks keep running through [Victor.c], forcing more thick spurts of cum deep inside her."
            n "Soon, it starts spilling out around his cock, running down her ass in heavy trails as he remains buried to the hilt."

            scene h592 with dissolve
            n "[Victor.c] finally pulls out, leaving her stretched asshole gaping, with thick cum still pooled inside."
            Celeste.c "Not bad, [Victor.c]. Maybe you're still useful after all these years."
            scene h593 with dissolve
            Celeste.c "But there's just one little problem... Remember when I said things would go back to the way they were? Well, I lied."
            call zvid199a from _call_zvid199a
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h594 with dissolve
            Celeste.c "After your little power play, ignoring my calls and making decisions behind my back, things have changed."
            Celeste.c "From now on, I get half of everything you make. Every deal, every dollar. No exceptions."
            Celeste.c "You'll also keep my men in the loop. Full cooperation, complete transparency. I don't want any more surprises."
            
            scene h595 with dissolve
            Celeste.c "As long as you do as I say, I'll let you keep playing your little mafia game."
            Celeste.c "You'll keep your hat, your little empire, and your fancy title. Just remember who lets you keep them."
            Celeste.c "But step out of line again, and I promise my next visit won't be nearly as enjoyable for you."
            call zvid199b from _call_zvid199b
            $ config.menu_include_disabled = False
            $ side_choice = False
            scene h596 with dissolve
            Celeste.c "{i}(smiling){/i} I hope you don't mind."
            Celeste.c "I think your hat could use a little extra decoration."
            scene h597 with dissolve
            Celeste.c "Just adding a little personal touch."
            Celeste.c "Wouldn't want you to miss me when I'm gone."
            scene h598 with dissolve
            Celeste.c "There. A little souvenir from our time together."
            Celeste.c "Now, you've got 48 hours, [Victor.c]. Don't give me a reason to come back."

        "Skip":
            pass

    call screen transition_screen(_("EARLIER. BACK AT THE FACTORY.")) with dissolve
    scene h599 with dissolve
    n "[Zoey.c] lies motionless on the cold floor, staring blankly at the broken ceiling. She keeps telling herself [Rachel.c] is okay, that there's still a chance."
    n "But every time she remembers the blood on that chair, it gets a little harder to believe."
    
    scene h600 with dissolve
    n "A bloodstained knife lies nearby, adding another disturbing piece to the mystery surrounding this place. She can't help wondering if it had something to do with [Rachel.c]."
    n "With all these horrible thoughts running through her mind, she knows she can't just let this go. She has to do something."
    n "But her legs refuse to move, as if leaving this place would mean leaving [Rachel.c] behind."
    scene h600a1 with dissolve
    n "At her most vulnerable, [Calysta.c] appears once again, wearing that familiar, knowing smile."
    Calysta.c "Oh, darling. Why the long face? Look on the bright side."
    Calysta.c "[Rachel.c]'s gone. Nobody's holding your leash anymore. You're free."
    Calysta.c "You can fuck anyone you want. Men, women, cowboys... take your pick. The world's your buffet."
    scene h600a2 with dissolve
    n "[Harmony.c] lunges, grabs [Calysta.c] by the throat, and slams her back against the wall."
    Harmony.c "Leave. Her. ALONE."
    Harmony.c "One more word, and I swear I'll find a way to make a ghost bleed."
    Calysta.c "{i}(smiling){/i} Oh, [Harmony.c]. Such a brave little guardian. I'm almost touched."

    scene h601 with dissolve
    n "[Zoey.c] curls up on her side, drawing her arms close around her head and pressing one hand over her ear, desperately trying to block out the voices around her."
    n "Right now, all she wants is to be left alone."
    scene h602 with dissolve
    n "As she lies there, something beneath the chair catches her attention."
    scene h603 with dissolve
    n "A rotten apple... with something peeking out from underneath it."
    Zoey.tc "Hold on... what's that under the apple?"
    scene h604 with dissolve
    n "Outside, [Mariana.c] sits alone on an old crate beside the door, giving [Zoey.c] the space she needs. She stares up at the gloomy gray sky, her shoulders slumped and her eyes heavy with worry."
    n "She wishes there were something she could do to make things better, but for now, all she can do is wait."
    Mariana.tc "Pobrecita... Such a heavy pain for one little heart. I wish I could take some of that pain away from her."

    scene h605 with dissolve
    n "Then the sound of approaching engines breaks the silence. A truck pulls up near the outer gate, and three men climb out: one in a blue shirt and two armed guards."
    n "They head straight for the guard [Zoey.c] knocked unconscious, who's slowly coming around, still handcuffed."
    Desmond.c "WAKE UP! Start talking. Where are they?"
    Bodyguard.c "I-I don't know, boss! They caught me off guard. One distracted me while the other sneaked up behind me!"
    Desmond.c "Save the excuses for the boss. Where the fuck did those women go?"
    Bodyguard.c "They wanted the girl, boss! Kept asking where she was!"
    scene h606 with dissolve
    n "From a distance, [Mariana.c] spots the bad guys by the gate, each one carrying a big, scary-looking weapon. Her heart begins to pound."
    Mariana.tc "Ay, no. No, no, no..."
    scene h607 with dissolve
    Desmond.c "You two, flank the building and meet me around back. I'll take the front entrance."
    Desmond.c "If you spot them, don't shoot. The boss wants them alive. Understood?"
    Bodyguard2.c "Yes, sir."
    Bodyguard.c "You got it, boss."
    scene h608 with dissolve
    n "Meanwhile, [Zoey.c] is still trying to make sense of what the hell she's just found."
    n "A scrap of cloth, a single word... and no explanation."
    Zoey.tc "Okay, okay... this might actually be good news. At least she's still alive."

    scene h609 with dissolve
    n "{b}TYLER{/b}"
    Zoey.tc "But... [Tyler.c]?"
    Zoey.tc "What the hell? Am I supposed to track that asshole down now?"

    scene h610 with dissolve
    n "As [Zoey.c] gets to her feet, a faint red flicker catches her eye in the corner. A security camera. Someone is watching."
    Zoey.c "Cameras. Of course. Now that message on the basement wall makes a lot more sense."

    scene h611 with dissolve
    n "The corridor suddenly feels endless as [Mariana.c] hurries toward [Zoey.c], trying to reach her before it's too late."
    scene h612 with hpunch
    n "{b}BANG!{/b}"
    n "The security camera explodes in a shower of sparks just as [Mariana.c] rushes into the room."
    Mariana.c "[Zoey.c]! [Zoey.c!u]! We have to go! NOW! Bad guys! Three of them! With guns! BIG guns!"
    scene h613 with dissolve
    Zoey.c "Let 'em come."
    Mariana.c "NO! Not 'let them come'! RUN!"
    scene h614 with dissolve
    n "Seeing that [Zoey.c] is apparently planning to take on three armed men all by herself, [Mariana.c] grabs the lone cowgirl by the arm and drags her into a run."
    Mariana.c "GO, [Zoey.c!u]! Bullets aren't gonna wait for us!"
    Zoey.c "I'm going, I'm going! Jeez!"
    scene h615 with dissolve
    n "They finally make it out of the abandoned factory before the men can catch up. Hidden in the tall grass nearby, they watch the men from a distance."
    Mariana.c "{i}(panting){/i} Okay... okay. The bike is on the other side. We need a plan, [Zoey.c]. A real plan, por favor."
    Zoey.c "{i}(gripping the gun){/i} We shoot them."
    Mariana.c "Ay, Dios mío! That is not a plan! That's a shooting!"
    scene h616 with dissolve
    Zoey.c "Three bullets, three guys, all standing in plain sight. We may never get another shot at this!"
    Mariana.c "You miss one shot, mija, and suddenly we're the ones getting shot!"
    scene h617 with dissolve
    Zoey.c "I'll take my chances. They hurt [Rachel.c]. Now it's their turn to find out what that feels like."
    n "[Zoey.c] raises the gun, her jaw clenched and her gaze burning with anger. This is personal now."
    
    scene h618 with dissolve
    Mariana.c "[Zoey.c], por favor! No shooting! I know you're angry, mija. I am angry too, but we cannot go running into bullets like this!"
    Mariana.c "And what if you get yourself killed? What if we both end up dead? Then who's gonna save [Rachel.c], sí? You can't help her if you're dead!"
    Mariana.c "Just follow me, okay?"
    scene h619 with dissolve
    n "As much as [Zoey.c] hates to admit it, she knows [Mariana.c] is right. If they want to find [Rachel.c], they need to get the hell out of here alive. There's no point in fighting a battle they can't win."
    n "They creep along the back of the truck, keeping low and moving in painfully slow, measured steps, careful not to give themselves away."

    scene h620 with dissolve
    n "As they crawl toward the front of the truck, a faint noise cuts through the silence."
    n "[Mariana.c] freezes in place, holding her breath as she tries to make out where it's coming from."
    scene h621 with dissolve
    Zoey.c "{i}(whispering){/i} Okay, [Mariana.c], I have an idea. Flat tires, then we run to the bike and get the hell out of here."
    Mariana.c "{i}(whispering){/i} Okay... sí. I like this plan. Much better than the shooting thing."
    scene h622 with dissolve
    n "[Zoey.c] stabs the knife into the tire. Air hisses out loudly."
    n "Very loudly."
    Zoey.c "There we go. Hope you assholes enjoy the walk!"
    scene h623 with dissolve
    n "Over by the factory, [Desmond.c] hears a noise behind him and starts to turn around."
    scene h624 with dissolve
    n "Both girls take off at full speed, splashing through the muddy ground as they race toward the bike."
    n "Their feet sink with every hurried step, but they're almost there. Just a little farther, and they're free."
    Zoey.c "COME ON! JUST A LITTLE FURTHER!"
    scene h625 with dissolve
    n "[Desmond.c] catches sight of the two women sprinting toward the bike. A split second later, the air erupts with gunfire."
    Mariana.c "¡AY, DIOS MÍO! ¡NO, NO, NO! Why they gotta shoot?! RUN!"
    scene h626 with dissolve
    n "[Zoey.c] jumps onto the bike and turns the key, hitting the starter. The engine sputters, coughs, but refuses to come to life."
    Mariana.c "¡Dios mío! This is bad! VERY, VERY bad! Mija, make this thing GO!"
    Zoey.c "I'M TRYING! Come on, you stupid piece of shit!"
    n "[Zoey.c] pulls in the clutch and hits the starter again. The engine sputters once, then finally roars to life."
    Zoey.c "OKAY, OKAY! IT'S WORKING NOW!"
    n "The engine finally catches with a loud roar. [Zoey.c] wastes no time, twisting the throttle and sending the bike surging forward, spraying mud behind them."
    n "[Mariana.c] wraps both arms tightly around [Zoey.c]'s waist, clinging to her for dear life as they pick up speed. She isn't taking any chances with this ride."
    scene h627 with dissolve
    n "The bike tears off down the road. [Desmond.c] gives chase, but all he gets is a face full of dust."
    n "And just like that, [Zoey.c] and [Mariana.c]: 1. Bad guys: 0."
    scene h628 with dissolve
    Mariana.c "Ay, gracias a Dios! I think we lost them, mija! We actually made it!"
    Zoey.c "BYE, ASSHOLES!"
    
    call screen transition_screen(_("SUNSET. AN OLD BARN IN THE MIDDLE OF NOWHERE.")) with dissolve
    scene h629 with dissolve
    n "A gentle breeze rustles through the surrounding fields, accompanied by the distant chirping of crickets."
    n "[Celeste.c] walks toward the old barn, its dark silhouette looming against the evening sky."
    scene h630 with dissolve
    n "A match flares to life between her fingers, casting a faint, unsteady light over the two crates of fruit."
    scene h631 with dissolve
    n "[Celeste.c] picks up one of the crates and steps inside, carrying the lit gas lamp in her other hand. Its flickering glow throws shifting shadows across the barn's interior."
    n "A quiet little place to store hay and animal feed. Though its real advantage is how far it sits from the rest of the world."
    n "Someone could scream their lungs out, and the only answer would be the faint hum of insects in the grass."
    scene h632 with dissolve
    n "[Celeste.c] lowers the crate beside the girl and sets the lamp down. Its flickering light falls across the girl's face, bringing her features out of the shadows."
    n "[Rachel.c]."
    scene h633 with dissolve
    n "[Celeste.c] nudges [Rachel.c] firmly with her foot. [Rachel.c] shifts, then rolls onto her back, slowly blinking herself awake."
    Celeste.c "Had a nice rest? I hope so."

    scene h634 with dissolve
    n "With a dagger in hand, [Celeste.c] quietly makes her way behind [Rachel.c]."
    scene h635 with dissolve
    n "She slips the blade beneath the ropes and cuts them loose."
    Celeste.c "It's nice to see you cleaned up, [Rachel.c]. Not that I care about your personal hygiene. I simply prefer my barn clean."
    Celeste.c "Because everything you touch turns into a mess."
    Celeste.c "First you stab me. Then you try to escape. And where exactly did you think you were going?"
    scene h636 with dissolve
    n "[Celeste.c] grabs [Rachel.c] by the chin and roughly turns her head, forcing her to look around the barn."
    Celeste.c "LOOK AROUND YOU, [Rachel.c!u]. Look very carefully. Because this is all you'll be seeing for the rest of your life."
    scene h637 with dissolve
    n "She presses the tip of the dagger against [Rachel.c]'s cheek. [Rachel.c] doesn't say a word."
    Celeste.c "Did you really think you could fool me?"
    Celeste.c "I know all your little tricks, every excuse, every pathetic little lie you use to hide the truth."
    Celeste.c "In a way, you make me proud. I suppose I raised you a little too well."
    scene h638 with dissolve
    n "[Celeste.c] steps around to face [Rachel.c], watching her closely, curious to see how she'll take the news."
    Celeste.c "You're not gonna believe who came to see me today."
    n "She slips a hand into her jacket pocket and pulls out a Polaroid."
    Celeste.c "Recognize this face? The girl who's supposed to be dead, looking quite alive and well. Funny how that works, isn't it?"
    Celeste.c "One of my men told me she was practically tearing the place apart. Gun in hand, questioning everyone she came across, desperately trying to find you."
    Celeste.c "Quite the brave little thing, isn't she? Risking her own neck for someone like you. How utterly touching... and what a waste."
    Celeste.c "But don't worry that pretty little head of yours. My men are already on her trail. It won't be long before they bring her here."
    Celeste.c "And you'll get to see her again. Touch her, hold her... exciting, isn't it?"
    Celeste.c "Maybe even share one last kiss before you break her heart all over again."
    Celeste.c "That's your favorite little trick, isn't it, [Rachel.c]?"

    scene h639 with vpunch
    n "Every word is another finger digging into an open wound. [Celeste.c] knows exactly where to hurt her, and she's finally pushed [Rachel.c] past her breaking point."
    n "[Rachel.c] suddenly surges forward, knocking [Celeste.c] off her feet and slamming her to the ground."
    n "Before [Celeste.c] can react, [Rachel.c] is already on top of her, holding her down with one of her arms pinned beneath her."
    scene h640 with dissolve
    Rachel.c "YOU'RE NOT GOING TO TOUCH HER! YOU HEAR ME, YOU PSYCHO?!"
    Rachel.c "I SWEAR TO GOD, [Celeste.c!u]! YOU GO NEAR HER, AND I'LL FUCKING KILL YOU!"
    scene h641 with dissolve
    Celeste.c "[Calysta.c]'s inside her, isn't she? That was your master plan? Put a goddess inside someone you love and pray it doesn't all go to hell?"
    Celeste.c "How long do you think she'll last before it starts driving her mad? Weeks? Months?"
    Celeste.c "You destroyed her, [Rachel.c]. Her future, her freedom, everything she could've been. And you call that love?"
    Celeste.c "If you think I'm wrong, then what are you waiting for? End me. You know exactly what happens next."
    scene h642 with dissolve
    n "[Rachel.c] slowly lowers the dagger and lets it fall to the floor. [Celeste.c] doesn't even flinch. If anything, her smile grows wider."
    Celeste.c "We're not so different, [Rachel.c]. We've both made terrible choices for what we believed were the right reasons."
    Celeste.c "No matter what you do, she's going to die. And do you really think you'll get your happily ever after with her? After EVERYTHING you've done?"
    Celeste.c "She doesn't know, does she? She has no idea who you really are."
    scene h643 with dissolve
    Celeste.c "There's no winning this game, [Rachel.c]. Neither of us is innocent. So don't pretend otherwise."
    Celeste.c "I can see how much you're suffering. Do you think I enjoy putting you through this?"
    scene h644 with dissolve
    Celeste.c "Your mother played the hero, too. Just like you. Just like our little blue-haired girl here."
    Celeste.c "And how did that work out for her?"
    scene h645 with dissolve
    Celeste.c "You think she'll just throw herself into your arms once she learns the truth about you?"
    Celeste.c "No. She'll grab my gun and put a bullet in your head."
    n "[Celeste.c] has planted a seed of doubt, and [Rachel.c] can't seem to shake it. She can hate [Celeste.c] all she wants, but that doesn't change the one question haunting her."
    n "What will [Zoey.c] do when she learns everything?"

    scene h646 with dissolve
    Celeste.c "You look at me like I'm a monster. Like I'm something you find utterly disgusting."
    Celeste.c "Do you think she'll look at you any differently than you look at me?"
    
    scene h647 with dissolve
    Celeste.c "Like it or not, I'm the only family you have left. No one knows you better than I do, and no one else will ever accept you for who you really are."

    scene h648 with dissolve
    Celeste.c "So choose wisely. Are you going to keep playing the hero, trying to save the world, or are you going to come back and be my daughter again?"
    Celeste.c "I never had a choice in my life, [Rachel.c]. But you do."

    scene h649 with dissolve
    n "Despite everything, part of [Rachel.c] still wants to believe there's a mother beneath all that cruelty. Someone who, deep down, genuinely cares about her, even if it's in a very twisted way."
    n "For better or worse, [Celeste.c] had been part of her life for as long as she could remember."
    n "But then again, she knows just how good [Celeste.c] is when it comes to manipulation."
  
    scene h650 with dissolve
    n "Despite the hatred she feels for [Celeste.c], [Rachel.c] leans in and presses a kiss to her cheek."
    Celeste.c "See? That wasn't so hard, was it?"
    scene h651 with dissolve
    Celeste.c "Here. Keep it."
    Celeste.c "And don't worry. I'll be very gentle when I find her."
    scene h652 with dissolve
    n "With the lantern in hand, [Celeste.c] makes her way toward the barn door. Just before reaching it, she pauses and glances back at [Rachel.c]."
    Celeste.c "Now, be a good girl. No more trying to run away. And keep my barn clean. I'll be back soon."
    scene h653 with dissolve
    n "[Celeste.c] steps outside and turns to the bodyguard waiting by the door."
    Celeste.c "If she tries to escape, kill her without hesitation."
    Desmond.c "We've got the whole place covered, ma'am. She won't get out."
    scene h654 with dissolve
    n "The moment [Celeste.c] shuts the door and locks it behind her, [Rachel.c] grabs the Polaroid and lantern before making her way up the stairs."
    n "[Celeste.c]'s words keep running through her mind. She has a lot to process."
    scene h655 with dissolve
    n "She had spent so long convincing herself that everything she'd done was right, that every decision she'd made was justified."
    n "She was the hero. She was saving lives, saving the world. But what about [Zoey.c]? Was she just collateral damage?"
    scene h656 with dissolve
    n "[Rachel.c] falls quiet for a moment, her attention slowly shifting toward the window."
    n "The barn itself doesn't offer much to look at, just hay and a few scattered crates."
    n "But the view through the window is absolutely breathtaking, especially with the sun setting in the distance."
    scene h657 with dissolve
    n "With the last rays of sunlight spilling through the window, [Rachel.c] decides to spend the evening with the only person she cares about, even if it's only through a picture."
    Rachel.c "{i}(whispering){/i} You idiot. You beautiful, stubborn idiot."
    Rachel.c "Please, [Harmony.c]... keep her safe."
    call screen transition_screen(_("LATER THAT NIGHT. CELESTE'S APARTMENT.")) with dissolve
    scene h658a1 with dissolve
    n "Later that night, still unable to sleep, [Celeste.c] steps outside for some fresh air. A little while later, she makes her way back to her apartment."
    n "Even after returning, she can't stop thinking about that innocent girl. The voice, the appearance... everything about her was so painfully familiar, like a glimpse of someone from a completely different time."
    scene h658a2 with dissolve
    n "That girl was supposed to be long gone, buried somewhere in the past. She shouldn't exist anymore, shouldn't have found her way back. And yet, there she was."
    n "Maybe it was time to face the music. Maybe it was time to let that girl tell her whole story, no matter how difficult it might be to hear."
    scene h658a3 with dissolve
    n "Before facing whatever comes next, she reaches for the bottle. She's not quite ready to hear it all just yet."
    scene h658a4 with dissolve
    n "She pours herself a drink, taking her time. For a moment, she almost considers putting the bottle away and forgetting the whole thing. Maybe some doors are better left closed."
    n "Ever since she killed that blue-haired girl, something inside her had begun to fracture. And lately, those cracks had become harder and harder to ignore."
    scene h658a5 with dissolve
    n "The drink does little to quiet her thoughts, but perhaps it gives her just enough courage to finally face the truth."
    scene h658a6 with dissolve
    Celeste.c "Alright... no more running from it."
    Celeste.c "Let's see what you've been keeping from me."
    scene h658a7 with dissolve
    n "It all comes back in an instant. A forgotten promise, a distant memory, and the words she'd carried with her for all these years: 'Wait until the time is right.'"
    n "But the time wasn't right. And neither was she."
    scene h658a8 with dissolve
    n "She picks up the old pocket watch. For a moment, the stern look on her face begins to crumble, giving way to something softer, almost painfully vulnerable."
    scene h658a9 with dissolve
    n "Time hasn't been kind to the old watch. Its once-polished metal is now dull and spotted with rust, the result of years spent locked away and forgotten."
    n "Time hasn't been kind to [Celeste.c] either. The years have left their mark on her in ways far deeper than any rust ever could."
    scene h658a10 with dissolve
    n "She flips open the watch. Beneath the dusty glass, its hands remain frozen, pointing to some forgotten hour in the middle of the night."
    scene h658a11 with dissolve
    n "Suddenly, it all comes back. The stopped hands. The innocent girl... the man lying in that bed."
    Celeste.tc "Oh, [Matthias.c]..."
    scene h658a12 with dissolve
    n "Her legs give way, and she crumples to the floor, clutching the old watch as tears begin to fill her eyes."
    Celeste.tc "{i}(sobbing){/i} I'm so sorry..."
    scene h658a13 with dissolve
    n "Her mind drifts back to a night many years ago, to that innocent girl standing in the dark room, covered in blood from head to toe, a knife in one hand and the old pocket watch clenched tightly in the other."

    scene h658a14 with dissolve
    n "Over the centuries, she'd rewritten that night in her mind, burying the truth beneath one lie after another until even she could no longer tell them apart."
    n "But the watch brought it all crashing back: every moment, every detail, every terrible truth she'd tried so desperately to forget."
    call screen transition_screen(_("LATE NIGHT. ZOEY'S BEDROOM.")) with dissolve
    scene h658 with dissolve
    n "After two long, sleepless days, [Zoey.c] is finally back home, trying to get some rest. But the things she found at the factory have left her with more questions than answers."
    scene h659 with dissolve
    Zoey.tc "You know, [Rachel.c], a little explanation would've been nice. Just saying."
    Zoey.tc "But then I remember... it was your blood."
    Zoey.tc "{i}(softly){/i} Please don't get yourself hurt again."
    scene h660 with dissolve
    Harmony.c "Hey, [Zoey.c]. How are you holding up?"
    Zoey.c "Honestly? I'm just really tired of all this."
    Zoey.c "I was gonna say I wanted my old, boring life back. Guess [Rachel.c] heard me loud and clear."
    Zoey.c "Now I've got that piece of shit [Tyler.c] back in my life, and I have to deal with him tomorrow. Just fucking great."
    scene h661 with dissolve
    Harmony.c "Hey, one thing at a time, alright? We'll figure it all out together."
    Harmony.c "At least we know she's alive now, [Zoey.c]. We'll find her. I promise."
    scene h662 with dissolve
    Harmony.c "And I've got a plan to deal with [Calysta.c], too. We just need to get my sister back first."
    Harmony.c "For now, just try to get some rest tonight, okay? You've been through enough already."
    Zoey.c "{i}(weakly){/i} ...Thanks, [Harmony.c]."
    scene h663 with dissolve 
    Calysta.c "Well, girls... ready to make tonight a little more interesting?"
    Calysta.c "Let's just say I found a few delightful little surprises tucked away in your mother's nightstand."
    Calysta.c "Judging by these little discoveries, I suspect your mother knows how to have a much better time than you two."
    Harmony.c "Are you kidding me? [Zoey.c]'s barely holding it together, and THIS is what you think she needs?"
    Calysta.c "At least I'm trying to take her mind off things. You're just sitting there telling her everything will be alright."
    scene h664 with dissolve
    Zoey.c "{i}(muffled){/i} I wanna sleep. Can you both just shut up, please?"
    Harmony.c "You heard her. Now put that thing away and let her get some sleep for once."
    scene h665 with dissolve
    n "[Harmony.c] gently pulls the blanket up to [Zoey.c]'s shoulders, tucking her in."
    Harmony.c "There you go. Goodnight, [Zoey.c]."
    scene h666 with dissolve
    n "After weeks of sleepless nights, [Zoey.c] finally gets the peaceful night's rest she's been longing for."
    n "For a few precious hours, there are no nightmares, no worries, and no unanswered questions."

    return

label zvid53:
    show zvid53
    play sound "videos/v25/zoey/animation sounds/zvid53.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid53 with slow_dissolve
            jump zvid53a
        "END":
            hide zvid53 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid53a:
    show zvid53a
    play sound "videos/v25/zoey/animation sounds/zvid53a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid53a with slow_dissolve
            jump zvid53
        "FAST" if False:
            pass
        "END":
            hide zvid53a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid54:
    show zvid54
    play sound "videos/v25/zoey/animation sounds/zvid54.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid54 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid55:
    show zvid55
    play sound "videos/v25/zoey/animation sounds/zvid55.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid55 with slow_dissolve
            jump zvid55a
        "FAST" if False:
            pass
        "END":
            hide zvid55 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid55a:
    show zvid55a
    play sound "videos/v25/zoey/animation sounds/zvid55a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid55a with slow_dissolve
            jump zvid55
        "END":
            hide zvid55a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid56:
    #show zvid56
    #play sound "videos/v25/zoey/animation sounds/zvid56.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid56 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid57:
    show zvid57
    play sound "videos/v25/zoey/animation sounds/zvid57.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid57 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid58:
    show zvid58
    play sound "videos/v25/zoey/animation sounds/zvid58.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid58 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid59:
    show zvid59
    play sound "videos/v25/zoey/animation sounds/zvid59.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid59 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid60:
    show zvid60
    play sound "videos/v25/zoey/animation sounds/zvid60.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid60 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid61:
    show zvid61
    play sound "videos/v25/zoey/animation sounds/zvid61.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid61 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid62:
    show zvid62
    play sound "videos/v25/zoey/animation sounds/zvid62.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid62 with slow_dissolve
            jump zvid62a
        "FAST" if False:
            pass
        "END":
            hide zvid62 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid62a:
    show zvid62a
    play sound "videos/v25/zoey/animation sounds/zvid62a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid62a with slow_dissolve
            jump zvid62
        "END":
            hide zvid62a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid63:
    show zvid63
    play sound "videos/v25/zoey/animation sounds/zvid63.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid63 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid64:
    show zvid64
    play sound "videos/v25/zoey/animation sounds/zvid64.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid64 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid66:
    show zvid66
    play sound "videos/v25/zoey/animation sounds/zvid66.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid66 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid66a:
    show zvid66a
    play sound "videos/v25/zoey/animation sounds/zvid66a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid66a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid67:
    show zvid67
    play sound "videos/v25/zoey/animation sounds/zvid67.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid67 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid68:
    show zvid68
    play sound "videos/v25/zoey/animation sounds/zvid68.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid68 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid69:
    show zvid69
    play sound "videos/v25/zoey/animation sounds/zvid69.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid69 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid70:
    show zvid70
    play sound "videos/v25/zoey/animation sounds/zvid70.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid70 with slow_dissolve
            jump zvid70a
        "END":
            hide zvid70 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid70a:
    show zvid70a
    play sound "videos/v25/zoey/animation sounds/zvid70a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid70a with slow_dissolve
            jump zvid70
        "FAST" if False:
            pass
        "END":
            hide zvid70a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid70b:
    show zvid70b
    play sound "videos/v25/zoey/animation sounds/zvid70b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid70b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid71:
    show zvid71
    play sound "videos/v25/zoey/animation sounds/zvid71.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid71 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid72:
    show zvid72
    play sound "videos/v25/zoey/animation sounds/zvid72.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid72 with slow_dissolve
            jump zvid72a
        "END":
            hide zvid72 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid72a:
    show zvid72a
    play sound "videos/v25/zoey/animation sounds/zvid72a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid72a with slow_dissolve
            jump zvid72
        "FAST" if False:
            pass
        "END":
            hide zvid72a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid73:
    show zvid73
    play sound "videos/v25/zoey/animation sounds/zvid73.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid73 with slow_dissolve
            jump zvid73a
        "END":
            hide zvid73 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid73a:
    show zvid73a
    play sound "videos/v25/zoey/animation sounds/zvid73a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid73a with slow_dissolve
            jump zvid73
        "FAST" if False:
            pass
        "END":
            hide zvid73a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid74:
    show zvid74
    play sound "videos/v25/zoey/animation sounds/zvid74.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid74 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid75:
    show zvid75
    play sound "videos/v25/zoey/animation sounds/zvid75.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid75 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid76:
    show zvid76
    play sound "videos/v25/zoey/animation sounds/zvid76.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid76 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid77:
    show zvid77
    play sound "videos/v25/zoey/animation sounds/zvid77.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid77 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid78:
    show zvid78
    play sound "videos/v25/zoey/animation sounds/zvid78.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid78 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid78a:
    show zvid78a
    play sound "videos/v25/zoey/animation sounds/zvid78a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid78a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid79:
    show zvid79
    play sound "videos/v25/zoey/animation sounds/zvid79.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid79 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid80:
    show zvid80
    play sound "videos/v25/zoey/animation sounds/zvid80.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid80 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid81:
    show zvid81
    play sound "videos/v25/zoey/animation sounds/zvid81.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid81 with slow_dissolve
            jump zvid81a
        "END":
            hide zvid81 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid81a:
    show zvid81a
    play sound "videos/v25/zoey/animation sounds/zvid81a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid81a with slow_dissolve
            jump zvid81
        "FAST" if False:
            pass
        "END":
            hide zvid81a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid82:
    show zvid82
    play sound "videos/v25/zoey/animation sounds/zvid82.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid82 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid83:
    show zvid83
    play sound "videos/v25/zoey/animation sounds/zvid83.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid83 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid84:
    show zvid84
    play sound "videos/v25/zoey/animation sounds/zvid84.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid84 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid85:
    show zvid85
    play sound "videos/v25/zoey/animation sounds/zvid85.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid85 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid86:
    show zvid86
    play sound "videos/v25/zoey/animation sounds/zvid86.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid86 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid87:
    show zvid87
    play sound "videos/v25/zoey/animation sounds/zvid87.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid87 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid88:
    show zvid88
    play sound "videos/v25/zoey/animation sounds/zvid88.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid88 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid89:
    show zvid89
    play sound "videos/v25/zoey/animation sounds/zvid89.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid89 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid90:
    #show zvid90
    #play sound "videos/v25/zoey/animation sounds/zvid90.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid90 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid91:
    show zvid91
    play sound "videos/v25/zoey/animation sounds/zvid91.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid91 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid92:
    show zvid92
    play sound "videos/v25/zoey/animation sounds/zvid92.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid92 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid93:
    show zvid93
    play sound "videos/v25/zoey/animation sounds/zvid93.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid93 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid95:
    show zvid95
    play sound "videos/v25/zoey/animation sounds/zvid95.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid95 with slow_dissolve
            jump zvid95a
        "END":
            hide zvid95 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid95a:
    show zvid95a
    play sound "videos/v25/zoey/animation sounds/zvid95a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid95a with slow_dissolve
            jump zvid95
        "FAST" if False:
            pass
        "END":
            hide zvid95a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid96:
    #show zvid96
    #play sound "videos/v25/zoey/animation sounds/zvid96.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid96 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid98:
    show zvid98
    play sound "videos/v25/zoey/animation sounds/zvid98.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid98 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid99:
    show zvid99
    play sound "videos/v25/zoey/animation sounds/zvid99.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid99 with slow_dissolve
            jump zvid99a
        "END":
            hide zvid99 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid99a:
    show zvid99a
    play sound "videos/v25/zoey/animation sounds/zvid99a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid99a with slow_dissolve
            jump zvid99
        "FAST" if False:
            pass
        "END":
            hide zvid99a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid100:
    show zvid100
    play sound "videos/v25/zoey/animation sounds/zvid100.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid100 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid101:
    show zvid101
    play sound "videos/v25/zoey/animation sounds/zvid101.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid101 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid103:
    #show zvid103
    #play sound "videos/v25/zoey/animation sounds/zvid103.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid103 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid104:
    show zvid104
    play sound "videos/v25/zoey/animation sounds/zvid104.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid104 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid105:
    show zvid105
    play sound "videos/v25/zoey/animation sounds/zvid105.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid105 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid106:
    show zvid106
    play sound "videos/v25/zoey/animation sounds/zvid106.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid106 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid107:
    show zvid107
    play sound "videos/v25/zoey/animation sounds/zvid107.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid107 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid108:
    show zvid108
    play sound "videos/v25/zoey/animation sounds/zvid108.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid108 with slow_dissolve
            jump zvid108a
        "END":
            hide zvid108 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid108a:
    show zvid108a
    play sound "videos/v25/zoey/animation sounds/zvid108a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid108a with slow_dissolve
            jump zvid108
        "FAST" if False:
            pass
        "END":
            hide zvid108a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid109:
    show zvid109
    play sound "videos/v25/zoey/animation sounds/zvid109.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid109 with slow_dissolve
            jump zvid109a
        "END":
            hide zvid109 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid109a:
    show zvid109a
    play sound "videos/v25/zoey/animation sounds/zvid109a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid109a with slow_dissolve
            jump zvid109
        "FAST" if False:
            pass
        "END":
            hide zvid109a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid110:
    show zvid110
    play sound "videos/v25/zoey/animation sounds/zvid110.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid110 with slow_dissolve
            jump zvid110a
        "END":
            hide zvid110 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid110a:
    show zvid110a
    play sound "videos/v25/zoey/animation sounds/zvid110a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid110a with slow_dissolve
            jump zvid110
        "FAST" if False:
            pass
        "END":
            hide zvid110a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid111:
    show zvid111
    play sound "videos/v25/zoey/animation sounds/zvid111.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid111 with slow_dissolve
            jump zvid111b
        "FAST":
            hide zvid111 with slow_dissolve
            jump zvid111a
        "END":
            hide zvid111 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid111b:
    show zvid111b
    play sound "videos/v25/zoey/animation sounds/zvid111b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid111b with slow_dissolve
            jump zvid111
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid111b with slow_dissolve
            jump zvid111a
        "END":
            hide zvid111b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid111a:
    show zvid111a
    play sound "videos/v25/zoey/animation sounds/zvid111a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid111a with slow_dissolve
            jump zvid111
        "MEDIUM":
            hide zvid111a with slow_dissolve
            jump zvid111b
        "FAST" if False:
            pass
        "END":
            hide zvid111a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid112:
    show zvid112
    play sound "videos/v25/zoey/animation sounds/zvid112.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid112 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid113:
    show zvid113
    play sound "videos/v25/zoey/animation sounds/zvid113.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid113 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid114:
    show zvid114
    play sound "videos/v25/zoey/animation sounds/zvid114.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid114 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid115:
    show zvid115
    play sound "videos/v25/zoey/animation sounds/zvid115.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid115 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid116:
    show zvid116
    play sound "videos/v25/zoey/animation sounds/zvid116.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid116 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid117:
    show zvid117
    play sound "videos/v25/zoey/animation sounds/zvid117.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid117 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid118:
    show zvid118
    play sound "videos/v25/zoey/animation sounds/zvid118.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid118 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid119:
    show zvid119
    play sound "videos/v25/zoey/animation sounds/zvid119.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid119 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid121:
    #show zvid121
    #play sound "videos/v25/zoey/animation sounds/zvid121.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid121 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid122:
    show zvid122
    play sound "videos/v25/zoey/animation sounds/zvid122.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid122 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid123:
    show zvid123
    play sound "videos/v25/zoey/animation sounds/zvid123.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid123 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid125:
    show zvid125
    play sound "videos/v25/zoey/animation sounds/zvid125.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid125 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid126:
    show zvid126
    play sound "videos/v25/zoey/animation sounds/zvid126.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid126 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid127:
    show zvid127
    play sound "videos/v25/zoey/animation sounds/zvid127.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid127 with slow_dissolve
            jump zvid127a
        "END":
            hide zvid127 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid127a:
    show zvid127a
    play sound "videos/v25/zoey/animation sounds/zvid127a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid127a with slow_dissolve
            jump zvid127
        "FAST" if False:
            pass
        "END":
            hide zvid127a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid128:
    show zvid128
    play sound "videos/v25/zoey/animation sounds/zvid128.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid128 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid129:
    show zvid129
    play sound "videos/v25/zoey/animation sounds/zvid129.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid129 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid130:
    #show zvid130
    #play sound "videos/v25/zoey/animation sounds/zvid130.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid130 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid131:
    show zvid131
    play sound "videos/v25/zoey/animation sounds/zvid131.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid131 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid132:
    show zvid132
    play sound "videos/v25/zoey/animation sounds/zvid132.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid132 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid133:
    show zvid133
    play sound "videos/v25/zoey/animation sounds/zvid133.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid133 with slow_dissolve
            jump zvid133a
        "END":
            hide zvid133 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid133a:
    show zvid133a
    play sound "videos/v25/zoey/animation sounds/zvid133a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid133a with slow_dissolve
            jump zvid133
        "FAST" if False:
            pass
        "END":
            hide zvid133a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid134:
    show zvid134
    play sound "videos/v25/zoey/animation sounds/zvid134.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid134 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid135:
    #show zvid135
    #play sound "videos/v25/zoey/animation sounds/zvid135.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid135 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid136:
    show zvid136
    play sound "videos/v25/zoey/animation sounds/zvid136.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid136 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid137:
    #show zvid137
    #play sound "videos/v25/zoey/animation sounds/zvid137.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid137 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid138:
    show zvid138
    play sound "videos/v25/zoey/animation sounds/zvid138.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid138 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid139:
    #show zvid139
    #play sound "videos/v25/zoey/animation sounds/zvid139.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid139 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid140:
    show zvid140
    play sound "videos/v25/zoey/animation sounds/zvid140.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid140 with slow_dissolve
            jump zvid140a
        "END":
            hide zvid140 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid140a:
    show zvid140a
    play sound "videos/v25/zoey/animation sounds/zvid140a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid140a with slow_dissolve
            jump zvid140
        "FAST" if False:
            pass
        "END":
            hide zvid140a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid141:
    #show zvid141
    #play sound "videos/v25/zoey/animation sounds/zvid141.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid141 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid142:
    show zvid142
    play sound "videos/v25/zoey/animation sounds/zvid142.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid142 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid142a:
    show zvid142a
    play sound "videos/v25/zoey/animation sounds/zvid142a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid142a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid144:
    #show zvid144
    #play sound "videos/v25/zoey/animation sounds/zvid144.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid144 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid145:
    show zvid145
    play sound "videos/v25/zoey/animation sounds/zvid145.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid145 with slow_dissolve
            jump zvid145a
        "END":
            hide zvid145 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid145a:
    show zvid145a
    play sound "videos/v25/zoey/animation sounds/zvid145a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid145a with slow_dissolve
            jump zvid145
        "FAST" if False:
            pass
        "END":
            hide zvid145a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid146:
    show zvid146
    play sound "videos/v25/zoey/animation sounds/zvid146.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid146 with slow_dissolve
            jump zvid146a
        "END":
            hide zvid146 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid146a:
    show zvid146a
    play sound "videos/v25/zoey/animation sounds/zvid146a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid146a with slow_dissolve
            jump zvid146
        "FAST" if False:
            pass
        "END":
            hide zvid146a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid146b:
    show zvid146b
    play sound "videos/v25/zoey/animation sounds/zvid146b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid146b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid147:
    show zvid147
    play sound "videos/v25/zoey/animation sounds/zvid147.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid147 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid147a:
    show zvid147a
    play sound "videos/v25/zoey/animation sounds/zvid147a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid147a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid147b:
    show zvid147b
    play sound "videos/v25/zoey/animation sounds/zvid147b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid147b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid148:
    show zvid148
    play sound "videos/v25/zoey/animation sounds/zvid148.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid148 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid149:
    show zvid149
    play sound "videos/v25/zoey/animation sounds/zvid149.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid149 with slow_dissolve
            jump zvid149a
        "END":
            hide zvid149 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid149a:
    show zvid149a
    play sound "videos/v25/zoey/animation sounds/zvid149a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid149a with slow_dissolve
            jump zvid149
        "FAST" if False:
            pass
        "END":
            hide zvid149a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid149b:
    show zvid149b
    play sound "videos/v25/zoey/animation sounds/zvid149b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid149b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid150:
    show zvid150
    play sound "videos/v25/zoey/animation sounds/zvid150.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid150 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid151:
    show zvid151
    play sound "videos/v25/zoey/animation sounds/zvid151.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid151 with slow_dissolve
            jump zvid151a
        "END":
            hide zvid151 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid151a:
    show zvid151a
    play sound "videos/v25/zoey/animation sounds/zvid151a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid151a with slow_dissolve
            jump zvid151
        "FAST" if False:
            pass
        "END":
            hide zvid151a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid152:
    #show zvid152
    #play sound "videos/v25/zoey/animation sounds/zvid152.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid152 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid153:
    show zvid153
    play sound "videos/v25/zoey/animation sounds/zvid153.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid153 with slow_dissolve
            jump zvid153a
        "END":
            hide zvid153 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid153a:
    show zvid153a
    play sound "videos/v25/zoey/animation sounds/zvid153a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid153a with slow_dissolve
            jump zvid153
        "FAST" if False:
            pass
        "END":
            hide zvid153a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid154:
    show zvid154
    play sound "videos/v25/zoey/animation sounds/zvid154.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid154 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid155:
    show zvid155
    play sound "videos/v25/zoey/animation sounds/zvid155.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid155 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid156:
    show zvid156
    play sound "videos/v25/zoey/animation sounds/zvid156.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid156 with slow_dissolve
            jump zvid156a
        "END":
            hide zvid156 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid156a:
    show zvid156a
    play sound "videos/v25/zoey/animation sounds/zvid156a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid156a with slow_dissolve
            jump zvid156
        "FAST" if False:
            pass
        "END":
            hide zvid156a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid157:
    #show zvid157
    #play sound "videos/v25/zoey/animation sounds/zvid157.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid157 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid158:
    show zvid158
    play sound "videos/v25/zoey/animation sounds/zvid158.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid158 with slow_dissolve
            jump zvid158a
        "FAST":
            hide zvid158 with slow_dissolve
            jump zvid158b
        "END":
            hide zvid158 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid158a:
    show zvid158a
    play sound "videos/v25/zoey/animation sounds/zvid158a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid158a with slow_dissolve
            jump zvid158
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid158a with slow_dissolve
            jump zvid158b
        "END":
            hide zvid158a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid158b:
    show zvid158b
    play sound "videos/v25/zoey/animation sounds/zvid158b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid158b with slow_dissolve
            jump zvid158
        "MEDIUM":
            hide zvid158b with slow_dissolve
            jump zvid158a
        "FAST" if False:
            pass
        "END":
            hide zvid158b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid159:
    show zvid159
    play sound "videos/v25/zoey/animation sounds/zvid159.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid159 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid160:
    show zvid160
    play sound "videos/v25/zoey/animation sounds/zvid160.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid160 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid161:
    show zvid161
    play sound "videos/v25/zoey/animation sounds/zvid161.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid161 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid162:
    #show zvid162
    #play sound "videos/v25/zoey/animation sounds/zvid162.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid162 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid163:
    show zvid163
    play sound "videos/v25/zoey/animation sounds/zvid163.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid163 with slow_dissolve
            jump zvid163a
        "FAST":
            hide zvid163 with slow_dissolve
            jump zvid163b
        "END":
            hide zvid163 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid163a:
    show zvid163a
    play sound "videos/v25/zoey/animation sounds/zvid163a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid163a with slow_dissolve
            jump zvid163
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid163a with slow_dissolve
            jump zvid163b
        "END":
            hide zvid163a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid163b:
    show zvid163b
    play sound "videos/v25/zoey/animation sounds/zvid163b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid163b with slow_dissolve
            jump zvid163
        "MEDIUM":
            hide zvid163b with slow_dissolve
            jump zvid163a
        "FAST" if False:
            pass
        "END":
            hide zvid163b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid164:
    #show zvid164
    #play sound "videos/v25/zoey/animation sounds/zvid164.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid164 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

#label zvid165:
    #show zvid165
    #play sound "videos/v25/zoey/animation sounds/zvid165.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"SLOW" if False:
            #pass
        #"FAST":
            #hide zvid165 with slow_dissolve
            #jump zvid165c
        #"END":
            #hide zvid165 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid165a:
    show zvid165a
    play sound "videos/v25/zoey/animation sounds/zvid165a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid165a with slow_dissolve
            jump zvid165b
        "END":
            hide zvid165a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid165b:
    show zvid165b
    play sound "videos/v25/zoey/animation sounds/zvid165b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid165b with slow_dissolve
            jump zvid165a
        "FAST" if False:
            pass
        "END":
            hide zvid165b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid165c:
    #show zvid165c
    #play sound "videos/v25/zoey/animation sounds/zvid165c.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"SLOW":
            #hide zvid165c with slow_dissolve
            #jump zvid165
        #"FAST" if False:
            #pass
        #"END":
            #hide zvid165c with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

#label zvid166:
    #show zvid166
    #play sound "videos/v25/zoey/animation sounds/zvid166.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid166 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid167:
    show zvid167
    play sound "videos/v25/zoey/animation sounds/zvid167.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid167 with slow_dissolve
            jump zvid167a
        "END":
            hide zvid167 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid167a:
    show zvid167a
    play sound "videos/v25/zoey/animation sounds/zvid167a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid167a with slow_dissolve
            jump zvid167
        "FAST" if False:
            pass
        "END":
            hide zvid167a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid167b:
    show zvid167b
    play sound "videos/v25/zoey/animation sounds/zvid167b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid167b with slow_dissolve
            jump zvid167c
        "END":
            hide zvid167b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid167c:
    show zvid167c
    play sound "videos/v25/zoey/animation sounds/zvid167c.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid167c with slow_dissolve
            jump zvid167b
        "FAST" if False:
            pass
        "END":
            hide zvid167c with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid167d:
    show zvid167d
    play sound "videos/v25/zoey/animation sounds/zvid167d.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid167d with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid168:
    show zvid168
    play sound "videos/v25/zoey/animation sounds/zvid168.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid168 with slow_dissolve
            jump zvid168a
        "FAST":
            hide zvid168 with slow_dissolve
            jump zvid168b
        "END":
            hide zvid168 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid168a:
    show zvid168a
    play sound "videos/v25/zoey/animation sounds/zvid168a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid168a with slow_dissolve
            jump zvid168
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid168a with slow_dissolve
            jump zvid168b
        "END":
            hide zvid168a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid168b:
    show zvid168b
    play sound "videos/v25/zoey/animation sounds/zvid168b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid168b with slow_dissolve
            jump zvid168
        "MEDIUM":
            hide zvid168b with slow_dissolve
            jump zvid168a
        "FAST" if False:
            pass
        "END":
            hide zvid168b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid169:
    show zvid169
    play sound "videos/v25/zoey/animation sounds/zvid169.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid169 with slow_dissolve
            jump zvid169a
        "END":
            hide zvid169 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid169a:
    show zvid169a
    play sound "videos/v25/zoey/animation sounds/zvid169a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid169a with slow_dissolve
            jump zvid169
        "FAST" if False:
            pass
        "END":
            hide zvid169a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid170:
    show zvid170
    play sound "videos/v25/zoey/animation sounds/zvid170.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid170 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid171:
    show zvid171
    play sound "videos/v25/zoey/animation sounds/zvid171.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid171 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid172:
    show zvid172
    play sound "videos/v25/zoey/animation sounds/zvid172.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid172 with slow_dissolve
            jump zvid172a
        "END":
            hide zvid172 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid172a:
    show zvid172a
    play sound "videos/v25/zoey/animation sounds/zvid172a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid172a with slow_dissolve
            jump zvid172
        "MEDIUM" if False:
            pass
        "END":
            hide zvid172a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid173:
    show zvid173
    play sound "videos/v25/zoey/animation sounds/zvid173.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid173 with slow_dissolve
            jump zvid173a
        "END":
            hide zvid173 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid173a:
    show zvid173a
    play sound "videos/v25/zoey/animation sounds/zvid173a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid173a with slow_dissolve
            jump zvid173
        "MEDIUM" if False:
            pass
        "END":
            hide zvid173a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid174:
    show zvid174
    play sound "videos/v25/zoey/animation sounds/zvid174.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid174 with slow_dissolve
            jump zvid174a
        "FAST":
            hide zvid174 with slow_dissolve
            jump zvid174b
        "END":
            hide zvid174 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid174a:
    show zvid174a
    play sound "videos/v25/zoey/animation sounds/zvid174a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid174a with slow_dissolve
            jump zvid174
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid174a with slow_dissolve
            jump zvid174b
        "END":
            hide zvid174a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid174b:
    show zvid174b
    play sound "videos/v25/zoey/animation sounds/zvid174b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid174b with slow_dissolve
            jump zvid174
        "MEDIUM":
            hide zvid174b with slow_dissolve
            jump zvid174a
        "FAST" if False:
            pass
        "END":
            hide zvid174b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid175:
    show zvid175
    play sound "videos/v25/zoey/animation sounds/zvid175.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid175 with slow_dissolve
            jump zvid175a
        "END":
            hide zvid175 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid175a:
    show zvid175a
    play sound "videos/v25/zoey/animation sounds/zvid175a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid175a with slow_dissolve
            jump zvid175
        "MEDIUM" if False:
            pass
        "END":
            hide zvid175a with slow_dissolve
            stop sound fadeout 2.0
            return
    return


label zvid176:
    show zvid176
    play sound "videos/v25/zoey/animation sounds/zvid176.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid176 with slow_dissolve
            jump zvid176a
        "END":
            hide zvid176 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid176a:
    show zvid176a
    play sound "videos/v25/zoey/animation sounds/zvid176a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid176a with slow_dissolve
            jump zvid176
        "MEDIUM" if False:
            pass
        "END":
            hide zvid176a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid177:
    #show zvid177
    #play sound "videos/v25/zoey/animation sounds/zvid177.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid177 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid178:
    show zvid178
    play sound "videos/v25/zoey/animation sounds/zvid178.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid178 with slow_dissolve
            jump zvid178a
        "END":
            hide zvid178 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid178a:
    show zvid178a
    play sound "videos/v25/zoey/animation sounds/zvid178a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid178a with slow_dissolve
            jump zvid178
        "MEDIUM" if False:
            pass
        "END":
            hide zvid178a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid179:
    show zvid179
    play sound "videos/v25/zoey/animation sounds/zvid179.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid179 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid179a:
    show zvid179a
    play sound "videos/v25/zoey/animation sounds/zvid179a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid179a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid180:
    show zvid180
    play sound "videos/v25/zoey/animation sounds/zvid180.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid180 with slow_dissolve
            jump zvid180a
        "END":
            hide zvid180 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid180a:
    show zvid180a
    play sound "videos/v25/zoey/animation sounds/zvid180a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid180a with slow_dissolve
            jump zvid180
        "FAST" if False:
            pass
        "END":
            hide zvid180a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid181:
    show zvid181
    play sound "videos/v25/zoey/animation sounds/zvid181.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid181 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid181a:
    show zvid181a
    play sound "videos/v25/zoey/animation sounds/zvid181a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid181a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid182:
    show zvid182
    play sound "videos/v25/zoey/animation sounds/zvid182.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid182 with slow_dissolve
            jump zvid182a
        "FAST":
            hide zvid182 with slow_dissolve
            jump zvid182b
        "END":
            hide zvid182 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid182a:
    show zvid182a
    play sound "videos/v25/zoey/animation sounds/zvid182a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid182a with slow_dissolve
            jump zvid182
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid182a with slow_dissolve
            jump zvid182b
        "END":
            hide zvid182a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid182b:
    show zvid182b
    play sound "videos/v25/zoey/animation sounds/zvid182b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid182b with slow_dissolve
            jump zvid182
        "MEDIUM":
            hide zvid182b with slow_dissolve
            jump zvid182a
        "FAST" if False:
            pass
        "END":
            hide zvid182b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid183:
    show zvid183
    play sound "videos/v25/zoey/animation sounds/zvid183.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "FAST":
            hide zvid183 with slow_dissolve
            jump zvid183a
        "END":
            hide zvid183 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid183a:
    show zvid183a
    play sound "videos/v25/zoey/animation sounds/zvid183a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid183a with slow_dissolve
            jump zvid183
        "FAST" if False:
            pass
        "END":
            hide zvid183a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid184:
    show zvid184
    play sound "videos/v25/zoey/animation sounds/zvid184.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid184 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid185:
    show zvid185
    play sound "videos/v25/zoey/animation sounds/zvid185.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid185 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid186:
    show zvid186
    play sound "videos/v25/zoey/animation sounds/zvid186.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid186 with slow_dissolve
            jump zvid186a
        "FAST":
            hide zvid186 with slow_dissolve
            jump zvid186b
        "END":
            hide zvid186 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid186a:
    show zvid186a
    play sound "videos/v25/zoey/animation sounds/zvid186a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid186a with slow_dissolve
            jump zvid186
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid186a with slow_dissolve
            jump zvid186b
        "END":
            hide zvid186a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid186b:
    show zvid186b
    play sound "videos/v25/zoey/animation sounds/zvid186b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid186b with slow_dissolve
            jump zvid186
        "MEDIUM":
            hide zvid186b with slow_dissolve
            jump zvid186a
        "FAST" if False:
            pass
        "END":
            hide zvid186b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid187:
    show zvid187
    play sound "videos/v25/zoey/animation sounds/zvid187.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid187 with slow_dissolve
            jump zvid187a
        "FAST":
            hide zvid187 with slow_dissolve
            jump zvid187b
        "END":
            hide zvid187 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid187a:
    show zvid187a
    play sound "videos/v25/zoey/animation sounds/zvid187a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid187a with slow_dissolve
            jump zvid187
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid187a with slow_dissolve
            jump zvid187b
        "END":
            hide zvid187a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid187b:
    show zvid187b
    play sound "videos/v25/zoey/animation sounds/zvid187b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid187b with slow_dissolve
            jump zvid187
        "MEDIUM":
            hide zvid187b with slow_dissolve
            jump zvid187a
        "FAST" if False:
            pass
        "END":
            hide zvid187b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid188:
    show zvid188
    play sound "videos/v25/zoey/animation sounds/zvid188.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid188 with slow_dissolve
            jump zvid188a
        "FAST":
            hide zvid188 with slow_dissolve
            jump zvid188b
        "END":
            hide zvid188 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid188a:
    show zvid188a
    play sound "videos/v25/zoey/animation sounds/zvid188a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid188a with slow_dissolve
            jump zvid188
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid188a with slow_dissolve
            jump zvid188b
        "END":
            hide zvid188a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid188b:
    show zvid188b
    play sound "videos/v25/zoey/animation sounds/zvid188b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid188b with slow_dissolve
            jump zvid188
        "MEDIUM":
            hide zvid188b with slow_dissolve
            jump zvid188a
        "FAST" if False:
            pass
        "END":
            hide zvid188b with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid189:
    show zvid189
    play sound "videos/v25/zoey/animation sounds/zvid189.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid189 with slow_dissolve
            jump zvid189a
        "END":
            hide zvid189 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid189a:
    show zvid189a
    play sound "videos/v25/zoey/animation sounds/zvid189a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "MEDIUM":
            hide zvid189a with slow_dissolve
            jump zvid189
        "FAST" if False:
            pass
        "END":
            hide zvid189a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid190:
    show zvid190
    play sound "videos/v25/zoey/animation sounds/zvid190.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid190 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid191:
    show zvid191
    play sound "videos/v25/zoey/animation sounds/zvid191.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid191 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid192:
    show zvid192
    play sound "videos/v25/zoey/animation sounds/zvid192.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid192 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

# label zvid193:
#     show zvid193
#     play sound "videos/v25/zoey/animation sounds/zvid193.ogg" loop #SFX will be added
#     $ side_choice = True
#     $ config.menu_include_disabled = True
#     menu:
#         "SLOW" if False:
#             pass
#         "MEDIUM":
#             hide zvid193 with slow_dissolve
#             jump zvid193a
#         "END":
#             hide zvid193 with slow_dissolve
#             stop sound fadeout 2.0
#             return
#     return

label zvid194:
    show zvid194
    play sound "videos/v25/zoey/animation sounds/zvid194.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid194 with slow_dissolve
            jump zvid194a
        "END":
            hide zvid194 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid194a:
    show zvid194a
    play sound "videos/v25/zoey/animation sounds/zvid194a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid194a with slow_dissolve
            jump zvid194
        "MEDIUM" if False:
            pass
        "END":
            hide zvid194a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid195:
    #show zvid195
    #play sound "videos/v25/zoey/animation sounds/zvid195.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid195 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid196:
    show zvid196
    play sound "videos/v25/zoey/animation sounds/zvid196.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "MEDIUM" if False:
            pass
        "FAST":
            hide zvid196 with slow_dissolve
            jump zvid196a
        "END":
            hide zvid196 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid196a:
    show zvid196a
    play sound "videos/v25/zoey/animation sounds/zvid196a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "MEDIUM":
            hide zvid196a with slow_dissolve
            jump zvid196
        "FAST" if False:
            pass
        "END":
            hide zvid196a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

#label zvid197:
    #show zvid197
    #play sound "videos/v25/zoey/animation sounds/zvid197.ogg" loop #SFX will be added
    #$ side_choice = True
    #$ config.menu_include_disabled = True
    #menu:
        #"END":
            #hide zvid197 with slow_dissolve
            #stop sound fadeout 2.0
            #return
    #return

label zvid198:
    show zvid198
    play sound "videos/v25/zoey/animation sounds/zvid198.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW" if False:
            pass
        "MEDIUM":
            hide zvid198 with slow_dissolve
            jump zvid198a
        "END":
            hide zvid198 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid198a:
    show zvid198a
    play sound "videos/v25/zoey/animation sounds/zvid198a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "SLOW":
            hide zvid198a with slow_dissolve
            jump zvid198
        "MEDIUM" if False:
            pass
        "END":
            hide zvid198a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid199:
    show zvid199
    play sound "videos/v25/zoey/animation sounds/zvid199.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid199 with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid199a:
    show zvid199a
    play sound "videos/v25/zoey/animation sounds/zvid199a.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid199a with slow_dissolve
            stop sound fadeout 2.0
            return
    return

label zvid199b:
    show zvid199b
    play sound "videos/v25/zoey/animation sounds/zvid199b.ogg" loop #SFX will be added
    $ side_choice = True
    $ config.menu_include_disabled = True
    menu:
        "END":
            hide zvid199b with slow_dissolve
            stop sound fadeout 2.0
            return
    return
