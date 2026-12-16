
#Aero's apartment - morning
#knocking sfx
label chapter_3:
    
    "Aggressive knocking startles Aero out of bed. He stumbles over to the door, wrenching it open."

    #show Neon

    aero.c "Yo, chill with the knocking!"

    "Neon pinches the bridge of her nose and sighs."

    neon "You aren't ready? What have you been doing?"

    aero.c "God forbid a man gets a good night's sleep."

    neon "Selen's speech is in an hour."

    "Aero had hoped that was a bad dream…"

    "Hunger climbs its way to the forefront of his awareness, settling itself right beside the uncomfortable tacky feel of his skin."

    "Gross."

    "There's nothing to eat at the studio right now, so food will have to wait."

    aero.c "Thirty minutes. I need a shower."

    neon "Thirty minutes really means fifty for you." 

    neon "There's gonna be a crowd. If we're late, then we won't be able to see the stage."

    "Aero scoffs."

    aero.c "A stage? Does she think she's opening a theater?"

    aero.c "You know this is fake, right? Building a new orphanage won't magically make kids' lives better."

    neon "Obviously not, but the reason why Selen is here doesn't matter."

    aero.c "She's not going to see you and suddenly change her mind y'know."

    neon "..."

    aero.c "Hah… fine. Stay delusional then."

    "He reaches for the edge of his shirt to drag it over his head in hopes that Neon will take the hint and wait outside."

    #hide Neon
    #door close sfx

    "She does, turning on her heel and stepping out the door quietly."

    "Hot water is expensive… but his last place didn't have a shower at all. So as much as he hates them, a cold shower is better than none."

    #door open

    aero.c "Have you been standing there the whole time?"

    "Neon looks up from her phone."

    neon "Fifty-five minutes."

    aero.c "Hm. Five minutes off. You're losing your edge."

    neon "It's not a problem. We won't be late."

    aero.c "I thought the speech started at eleven. We aren't {i}that{/i} close to the orphanage."

    neon "No, but I lied to you. The speech actually starts at noon."

    "Neon pushes off the wall and starts walking. Aero trails after her with a scowl."

    aero.c "(I was hoping to be late.)"

    neon "This way we have time to stop for lunch."

    "He{i}is{/i} hungry. Skipping two meals will do that to a person."

    aero.c "Vending machine burritos?"

    neon "We'll pass some on the way."

    "Not the best meal to start his day with, but nostalgia is a powerful force."

    "..."

    "Stomach now full, Aero and Neon continue their march."

    "He stays a step behind Neon, scanning the streets as they walk."

    "The building to his left used to sell fresh churros. Sometimes, if he was lucky, the vendor slipped him leftovers at the end of the day."

    "There's nothing left of it now but rusting metal and a faded old sign."

    "To his right, if he squints, the shadows of his old high school can be made out. The familiar streets bring back memories both fond and painful in equal measure."

    "He remembers running through the narrow streets as he and Clementine escaped from whatever trouble they'd decided to get up to that day."

    "Selen did her best to keep them all in line—Neon, too, once she was old enough—but they enjoyed pushing her limits."

    "Sometimes, when the stars aligned, Selen might even let herself smile. Aero felt like he was on top of the world whenever saw it." 

    aero.c "Why are we going this way?"

    neon "It's the fastest route."

    aero.c "..."

    neon "...Just keep your eyes straight ahead. We're not here to reminisce."

    "Aero chuckles darkly." 

    aero.c "Then what {i}are{/i} we doing?"

    neon "Gathering information."

    aero.c "That's not what you said last night."

    neon "Well, I've changed my mind."

    neon "Selen runs the largest corporation in Temperance. Now she's suddenly opening up a new inner-city orphanage—despite knowing the damage those kinds of facilities can do."

    neon "It doesn't make sense."

    "He makes a surprised hum."

    aero.c "Hm. Good to hear you're not totally blinded by lust."


    "Neon stops in her tracks and whirls on him."

    "Aero simply stares her down, unflinching."

    "They have a silent conversation. A battle of wills. Neon's eyes blaze with anger, but Aero carries his nine-year-old grudge like a freshly sharpened weapon."

    aero.c "What?"

    "Five seconds pass. Neon turns back around, walking ahead with purpose."

    neon "Let's go. We're almost there."

    #scene change
    #bg inner-city street (different angle or something)


    "The front lawn of the new orphanage has been commandeered to host a stage. The only people on it are audio technicians and Iridium Foundation members sticking out like sore thumbs in their white uniforms."

    neon "Her speech is supposed to start in ten minutes. We should move closer to the front."

    aero.c "Uh, no thanks. I'll stay right here in the back."

    neon "Suit yourself."

    "Neon stalks away, making a beeline towards the space immediately in front of the stage."

    "Aero shakes his head."

    aero.c "Idiot."

    "He considers ditching Neon. Technically, he's done what he promised by accompanying her."

    menu:
        "Leave."(c_id="left neon"):
            
            aero.c "(I'm going home.)"
            "Neon is an adult now. She can take care of herself."
            aero.c "She won't even notice I'm—"
            "???" "I have to admit, I'm a bit disappointed." 
            
        "Stay."(c_id="stayed neon"):
            
            "A memory jumps to mind. Neon, fifteen years old, crying so violently that she was choking on her own tears."
            aero.c "..."
            aero.c "Guess we're both idiots."
            "He starts to push through the crowd when he hears a terribly familiar voice."
            "???" "I have to admit, I'm a bit surprised." 

    #BRANCHES CONVERGE HERE

    "He turns around slowly, resigned to his fate."

    aero.c "Why do you never say 'hello'?"

    #show Selen 

    selene "Because it's a waste of time."

    aero.c "...Don't you have a pretentious ego-boosting conference to attend to?"

    aero.c "Look at all these people here to watch you perform charity. I bet you feel real proud of yourself, don't you?"

    selene "Yes, actually."

    selene "Better than you, I imagine."

    selene "What I'm wondering is why you're one of those people."

    "Aero bites the inside of his lip. A metallic taste fills his mouth."

    selene "Is Neon around?"

    aero.c "..."

    selene "That girl is so sentimental… Perhaps I should acknowledge her."

    "Selen's tone drips with genuine contemplation, as if she seriously doesn't understand the damage that would cause."

    #if you chose 'leave'
    if "left neon" in choice_list:
        
        aero.c "Neon isn't a kid anymore."
        selene "Does saying that make you feel better about trying to sneak away?"
    
    else:
        
        #if you chose 'stay'
        aero.c "Neon isn't here."
        "Selen blinks."
        selene "You wouldn't be here if she wasn't."

    #BRANCHES CONVERGE HERE

    #mic screech sfx/mic turning on

    selene "Seems like there's no time to catch up. Will I see you later?"

    aero.c "Fuck no."

    selene "Hm."

    "Woman wearing an ugly suit" "Sir? It's time to begin."

    selene "Coming."

    "She spares a final glance at Aero, and the corner of her lips twitch up into a smirk that sends a shiver up his spine."

    if "left neon" in choice_list:
        aero.c "(Great. Now I definitely can't leave.)"
        "He reluctantly makes his way to the front."
    
    else:
        
        #if you chose 'stay'
        "He forces his way between bodies, pushing back against anyone who tries to block his path to Neon."

    #BRANCHES CONVERGE HERE

    "Neon keeps her attention focused on the stage as Selen's heels snap against the metal flooring."

    neon "Changed your mind?"

    aero.c "Yeah."

    neon "Hm."

    #crowd noise
    #Selen intro CG start

    "Not everyone in today's audience is here in solidarity with the Iridium Foundation. For as many people cheer when Selen takes center stage, just as many jeer."

    "Selen doesn't appear to be shaken by the dissent. She simply talks over it, voice carrying across the lawn."

    #speaking through a mic
    selene "Today marks the official opening of my newest public venture. Legacy orphanage now stands in the same place as the one I grew up in."

    selene "Twelve years ago that orphanage burned down and I, along with the other children I called family, was left with nowhere to return to."

    selene "Some of you are angry. I understand that. What I'm doing here today does nothing to solve the root of the problem… I know that well."

    selene "However, it does give children aero.c place to go. Somewhere warm. Somewhere safe."

    selene "Most orphanages fail due to insufficient funding, lack of staff, and poor management. I will not repeat such mistakes. The Iridium Foundation will be heavily involved in every aspect of name_tba."

    selene "Every child will be provided with opportunities beyond what would normally be available to those in the inner-city. Access to the latest technology, special scholarships, and a network of Iridium Foundation employees equipped to assist children aging out of the system." 

    "Selen's speech continues, but Aero begins to tune it out."

    #end CG 

    "Aero nudges Neon to get her attention and whispers:"

    aero.c "What do you think?"

    "Neon glares."

    neon "It sounds… good. Most of the problems we had were a result of poor management and funding. Just like she said." 

    aero.c "Huh? Where did all your suspicion go?"

    neon "{i}Maybe{/i} she just wants to do a nice thing."

    aero.c "Right. I forgot. You're brainwashed." #Aero scoffs before speaking

    neon "And I forgot you have the attention span of a five-year-old."

    aero.c "You begged me to be here."

    neon "I did not {i}beg{/i}—"

    #Selen speaking through mic again
    selene "Ah—how relevant. It seems two of the children I grew up with have yet to move beyond their circumstances."

    "A spotlight shifts to highlight where Aero and Neon stand."

    selene "As I speak about the benefits of support which name_tba will provide, I am presented with a front row seat to the very kinds of people my foundation wishes to save."

    selene "Children who aren't offered the proper support often fail to progress."

    "The spotlight shuts off, but the eyes of the masses are already on them, and red-hot embarrassment blooms over Aero's cheeks."

    "Selen's voice continues to be amplified across the lawn. As usual, her low affect betrays no sign of emotion—good or bad."

    "Beside him, Neon's lost all hope. The small bit of light that had been in her eyes is gone, and after five seconds of shock, she turns to weave her way out of the crowd."

    "Aero isn't far behind."

    #crowd noises fade
  

    #Alley street - daytime

    aero.c "Neon. Slow down."

    neon "..."

    aero.c "Neon, c'mon. You {i}knew{/i} this would happen."

    "Her footsteps speed up, now intentionally leaving Aero behind."

    aero.c "Guess now's a bad time to say 'I told you so'."

    "???" "She definitely wouldn't hear you now."

    "Aero just about jumps out of his own skin at the voice behind him."

    aero.c "(Them again?)"

    #show Lynx

    lynx "I've heard whispers that she's petty, but seeing it in action? I won't lie, it was pretty entertaining."

    lynx "What did you do to get on the Iridium Foundation's bad side?"

    aero.c "{i}I{/i} didn't do anything. She's just a bitch."

    "Aero mumbles."

    aero.c "Whoever said time heals all wounds, is a fucking liar."

    "Lynx watches him with uncomfortable scrutiny. Their sharp smile never falters."

    lynx "How interesting."

    aero.c "What about it?"

    lynx "Until today, I wasn't aware that she had any personal ties."

    aero.c "She doesn't."

    lynx "That's not what it looked like to me."

    aero.c "What do you want?" #Aero scowl 

    lynx "Are you usually this standoffish? You were much more agreeable the other night."

    aero.c "(I hate them. I hate them. I hate them.)"

    aero.c "Do you usually stick your nose in other people's shit?"

    lynx "Yes."

    lynx "There's no point in trying to hide what I'm up to."

    aero.c "It might make people trust you more."

    lynx "Right… And how's that been working out for you?" 

    aero.c "(...)"

    aero.c "Why am I even talking to you? I'm outta here."

    #hide Lynx

    "Aero turns on his heel, back to his apartment he goes. Behind him, Lynx's voice is annoyingly chipper."

    lynx "Bye!"

    #Aeros apartment - daytime

    "Aero crawls into bed, clothes and all. The pillow Neon tossed aside that morning is pulled back into his arms and squeezed tight."

    "His thoughts run wild, and the sudden quiet makes them harder to ignore."

    "He shifts the pillow over his head. For just one second, he'd like to pretend that it can dampen the noise in his brain."

    "..."

    "One moment he's pressing the pillow so forcefully into his skull, it reignites the throb of his head injury, and in the next he's taken by sleep."

    #Aero's apartment - evening

    "Awareness presses in at the edges of his consciousness, and Aero opens his eyes to find the day all but gone."

    "Without any of the lights on, Aero's head hurts just a little less."

    "He flips to lie on his back."

    "Sleep seems to have made the worst of his anxieties fade away. He takes a deep breath and catalogs his priorities."

    "His stomach growls."

    "Right. Food. Eating."

    "That's what he should do next."

    "Everything else can wait."

    "With some effort, Aero manages to make his way to the fridge. He tugs harshly at the door to counter how the old thing sticks."

    "An empty void greets him."

    aero.c "(Right. I forgot.)"

    "He sighs."

    aero.c "...Guess I'll starve, then."

    "He sits on his bed dejectedly and takes out his phone."

    "Now what?"

#☑️Free Time 

    
    menu:
        "Work"
         
        "Donate Blood.":
            $ aero.statMath("Affluence", 3)  #affluence +
        "Hacker Needed.":
            $ aero.statMath(("Affluence", "Arrogance"), 3)
            pass  #affluence + arrogance +
        "Clothing Repair.":
            $ aero.statMath(("Affluence", "Knowledge"), (3,4))
            #affluence + knowledge + 
        
        
    #go to next scene
    # "Check Messages." 
    #(PHONE MENU)
    
    neon "You were right."
    
    menu:
        
        "Am I seeing this right?":
            $ aero.statMath("Arrogance", 3)
            #arrogance +
        "I wish I wasn't.":
            
            $ aero.statMath("Awareness", 3)

        "Ignore":
            $ aero.statMath("Arrogance", 3)

    #Text from a person named Alex 
    
    "Alex"" up for a repeat of last friday night?"
    
    "No thanks."
    
    "Alex" "No? not even for $100?"
    
    menu:
        
        "Not even then.":
            $ aero.statMath("Patience", 3) 
            #patience +
        "Same place?":
            $ aero.statMath("Affluence", 3)
            pass  #affluence + and add $100 to Aero's bank account
        "Too tired tonight.":
            $ aero.statMath("Patience", 3) 
            #patience +
        "Who are you again?":
            $ aero.statMath("Arrogance", 3)
            #arrogance +
            
        #Alex won't respond to either of these options

    lynx "Aero~ It's Lynx. Don't ask how I got your number"
    
    menu:
        
        "How'd you get my number?":
            $ aero.statMath("Knowledge", 3)
            #knowledge +
            lynx "You're a terrible listener"
            aero.c "That's not an answer."
            lynx "Don't worry about it"
            
        "Are you a stalker?": 
            $ aero.statMath("Awareness", 3)
            #awareness +
            lynx "Would you be into that?"
            aero.c "No."
            lynx "Then no"
            
        "Ignore":
            $ aero.statMath("Arrogance", 3)
            #arrogance +

        #go to next scene

        "Sleep.":
            "It doesn't matter that he just woke up. He needs to turn his brain off." 
            $ aero.moodMath(2)
            #mood +2
       
   
    #go to next scene

    #Aero's apartment - night
    #knock sfx 

    aero.c "...?"

    "Company is the last thing he wants right now."

    #knock sfx

    aero.c "(I'll just ignore it.)"

    #knock sfx

    aero.c "..."

    "..."
    #knock sfx

    "He drags a hand over his face."

    aero.c "Fucking hell, what now?"

    "He wrenches the door open."

    #delivery person silhouette

    aero.c "What?"

    "Delivery person" "Aero Ward?"

    aero.c "Yes?"

    "Delivery Person" "Oh! Thank God you answered. This is for you." 

    "They hold out a bag with bright red letters stamped over it. He recognizes the logo immediately as the one for his favorite Chinese restaurant."

    aero.c "Uh. I didn't—"

    "Delivery Person" "Please just take it. It's already been paid for."

    aero.c "..."

    "Aero hesitates.  Everything comes with a price… and that goes double for 'free' gifts."

    "Delivery Person" "C'mon man. I was given very clear instructions not to leave until you accepted this."

    "Their voice wavers, and they push the bag towards him deliberately."

    aero.c "Who's it from?"

    "Delivery Person" "It was an anonymous order, okay? But it came with a hefty tip so I'm following the instructions to the letter."

    "Delivery Person" "...Look, I watched it get made myself. It's safe."

    "They shake the bag again."

    aero.c "Fine."

    "Aero snatches the plastic handles from the poor delivery person. They sigh in relief."

    "Delivery Person" "Thanks."

    aero.c "Uh, yeah. Whatever."

    "Aero pulls the door shut and locks the deadbolt as soon as it slots back into its frame."

    "He stares at the bag like it's aero.c bomb."

    aero.c "(The hell is she trying to pull?)"

    "Before he can decide if he should eat the food or starve, his phone vibrates in his pocket."

    "The most recent message is from Selen. The first one he's received in nine years."

    #pull up phone

    "Below that are two other texts. One from Neon, and one from Clementine."

    #text from Selen
    selene "I have a proposal. Eat, then call me."
    #text from Neon
    neon "We have a job. CyberCELL ASAP."
    #text from Clem
    clem "Ro? can we talk?"
    
label route_choice:
    
    menu:
        

        "Reply to Neon.":
            pass  # → Neon route

        "Reply to Clementine.":
            pass  # → Clem route

        "Reply to Selen.":
            pass  # → Selen route

        "Ignore them.":
            pass  # → Lynx route. 
