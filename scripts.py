"""
Video script library for the QuickByte tech-tips Shorts channel.

IMPORTANT (do not "optimize" this into a template): YouTube's inauthentic
content policy (2026) explicitly targets videos that "look like they were
made from a template with little to no variation" or "feel interchangeable
when a viewer watches several in a row" - their own test is "if another
channel could recreate your video in an afternoon, you're in the risk zone."

Every entry below is a genuinely different FORMAT (not just different nouns
plugged into one script skeleton), each with real specific reasoning - not
generic praise or a spec sheet read aloud. New entries added later (see the
content-expansion cadence) must keep this same standard: real insight, varied
structure, and NOT every video ending in a product plug (some are pure
informational tips with no affiliate link at all - that mix matters for
looking authentic, not just for viewer trust).

Fields:
- slug: filename-safe id
- format: the structural format (for variety tracking - don't let one format dominate)
- series: running series name ("Charging, decoded", "Before you buy", "Settings
  worth changing", "Security in 30 seconds"). Drawn under the hook; captions add
  "Part N of <series>" (series.py). A next part coming is a reason to follow.
- title: YouTube title / metadata (no longer drawn on screen)
- hook_text: the on-screen hook card in the first frame: <= 6 words, <= 34
  characters, no "!", no hype. Lead with the concrete object, price or spec
  (both breakout videos did). It complements the title, it doesn't repeat it.
  Must fit 2 lines at 84 px (caption_render.hook_layout). Falls back to title.
- hook_emph: optional word/phrase of hook_text drawn in orange (e.g. "$150")
- script: narration text for TTS (~110-170 words, ~45-65s spoken)
- footage_queries: 3-5 varied Pexels video search terms for B-roll, in order
- captions: 0-2 short key-point callouts shown as cards in the top band, timed
  to when the narration reaches them. Use {"text": ..., "at": "spoken word"}
  to pin one to an exact word; plain strings are matched automatically. (Spoken words are captioned separately,
  word-by-word, from the TTS timings - see build_video.py.)

Queue order = list order (run_cycle.py publishes the first unposted entry), so
put the scripts you most want out next earlier in the list. performance.py
records view counts per slug in performance_log.json - check it before
writing new entries and lean toward what's actually working.
- affiliate: optional {product_name, search_term} - omit entirely for pure
  informational videos (keep roughly half the library affiliate-free)
- graphics: animated explainer graphics (versus / checklist / steps / stat /
  specs), each shown when the narration reaches its `at` word - see graphics.py
  for the spec formats. At least 2 per video, together on screen >= 12 s, so
  ~40% of the runtime is original visuals. `specs` cards carry only real,
  checkable numbers (prefer ones the narration states) plus a source line.
  Text must fit the minimum font sizes: run `python3 graphics.py --check`.
- callouts (`captions`): <= 6 words each.
- footage_queries[0] is the opener: the product itself, close up (e.g. "wifi
  router closeup"), never a generic hand-holding-phone shot. Clips are never
  shared between videos (footage_ledger.json, see build_video.py).
- hashtags: 2-3 topic hashtags without '#' (description adds #shorts)
- tags: extra search tags for the upload
- bet: one sentence on what this post should teach us (never shown to viewers;
  post_review.py prints it next to the result)
- question: one natural question for the description that invites comments
  (e.g. "Where is your router right now?") - not engagement bait

Style that's working (Oct 2026): ~95-110 words (~30s). End on a line that
runs straight back into the first sentence, so the Short loops seamlessly
(e.g. "...So before you blame your laptop for a slow transfer," -> "Grab two
USB-C cables from your drawer."). Read the seam as one sentence before saving it.

Tone (owner's direction): informative yet engaging, NOT corny like other tech
channels. Confident, conversational, specific. Every sentence carries a fact
or a step. Engagement comes from a sharp hook, concrete numbers and a quick
rhetorical question or two ("No rating?"), never from hype. Avoid: "insane",
"game-changer", "mind-blowing", "you won't believe", "Seriously!", filler
like "right?", and exclamation marks (zero is normal; one at most).
"""

SCRIPTS = [
    {
            "slug": "offload_unused_apps",
            "series": "Settings worth changing",
            "format": "quick_tip",
            "title": "Free up storage without deleting a single app",
            "script": (
                "Your phone storage is probably full of apps you haven't opened in months, "
                "but deleting them means losing your data and settings. There's a middle option "
                "almost nobody uses. On iPhone, go to Settings, General, iPhone Storage, and turn on "
                "Offload Unused Apps. It removes the app itself but keeps all your documents and data. "
                "The second you tap that app's icon again, it reinstalls automatically with everything "
                "still there. Android has the same idea built into Play Store settings under app archiving. "
                "I did this on a phone that was stuck at ninety-eight percent full and got back over four "
                "gigabytes in about a minute, without losing a single login or save file."
            ),
            "footage_queries": ["hand holding smartphone settings", "phone storage full screen", "scrolling app icons", "phone charging on desk"],
            "captions": ["Settings > iPhone Storage", "Offload Unused Apps", "+4GB back, zero data lost"],
        },
    {
            "slug": "fast_charging_myth",
            "series": "Charging, decoded",
            "format": "myth_vs_reality",
            "title": "Does fast charging actually ruin your battery?",
            "script": (
                "You've probably heard fast charging destroys your battery faster. That's mostly outdated "
                "advice. Modern phones - anything from the last four or five years - have charge controllers "
                "that manage heat and current automatically, so a genuine fast charger from the phone's own "
                "manufacturer isn't the real problem. What actually degrades batteries faster is heat. Charging "
                "in direct sunlight, charging through a thick case, or gaming while plugged in generates way "
                "more damage over time than the charging speed itself. If you want to protect your battery, "
                "the highest-leverage habit isn't avoiding fast chargers - it's taking your case off before you "
                "charge overnight and keeping the phone somewhere cool."
            ),
            "footage_queries": ["phone charging cable closeup", "phone battery icon screen", "phone on nightstand charging", "hot sunlight through window"],
            "captions": ["MYTH: fast charging kills batteries", "REALITY: heat is the real killer", "Case off + cool spot > slow charger"],
        },
    {
            "slug": "power_bank_mah_trap",
            "series": "Charging, decoded",
            "format": "before_you_buy",
            "title": "The number on power banks that's basically a lie",
            "script": (
                "Before you buy a power bank based on its milliamp hour rating, know that number is measured "
                "at a voltage your phone never actually uses. Power banks list capacity at three point seven "
                "volts, but your phone charges at five volts or higher, and converting between them loses energy "
                "as heat. A ten thousand milliamp hour power bank realistically gives you six to seven thousand "
                "usable milliamp hours - barely two full phone charges, not three like the box implies. The number "
                "that actually matters is the output wattage, not the capacity. A smaller battery with proper "
                "power delivery output will charge your phone faster and more efficiently than a huge one with "
                "a weak, outdated port."
            ),
            "footage_queries": ["portable power bank charging phone", "power bank specs label closeup", "person packing bag with charger", "usb c cable plugged in"],
            "captions": ["10,000mAh label", "~65% actually usable", "Watch the wattage, not the mAh"],
            "affiliate": {"product_name": "USB-C power bank with PD fast charging", "search_term": "portable charger power bank"},
        },
    {
            "slug": "browser_tab_memory",
            "series": "Settings worth changing",
            "format": "did_you_know",
            "title": "Your browser is quietly eating your RAM even when tabs are hidden",
            "script": (
                "If your laptop slows down with a lot of browser tabs open, most browsers now have a built-in "
                "fix you've probably never touched. It's called tab hibernation or memory saver, depending on "
                "your browser, and it automatically freezes tabs you haven't looked at in a while, releasing "
                "the memory they were using, without actually closing them. The tab reloads instantly the moment "
                "you click back to it. In Chrome it's under Settings, Performance, Memory Saver. In Edge it's "
                "Settings, System and Performance. Turning this on can free up several gigabytes of RAM on a "
                "typical browsing session with twenty or more tabs open, and most people don't even notice it "
                "happening."
            ),
            "footage_queries": ["laptop browser many tabs open", "typing on laptop keyboard", "computer settings menu screen", "laptop fan closeup"],
            "captions": ["Settings > Performance", "Memory Saver: ON", "Tabs freeze, not close"],
        },
    {
            "slug": "charging_to_100_mistake",
            "series": "Charging, decoded",
            "format": "common_mistake",
            "title": "Charging to 100% every single night is quietly wearing out your battery",
            "script": (
                "Keeping your phone plugged in and sitting at a full one hundred percent charge overnight is "
                "one of the most common habits that shortens battery lifespan. Lithium batteries are chemically "
                "happiest sitting between about twenty and eighty percent - full charge puts the battery under "
                "more voltage stress for hours at a time. Most modern phones actually have a setting for this now. "
                "On iPhone it's Settings, Battery, Battery Health, Optimized Battery Charging. On newer Samsung "
                "phones it's under Battery Protection. Turning it on lets the phone learn your wake-up routine and "
                "delay that last stretch of charging until right before you need it, instead of sitting at full "
                "charge for six or seven hours straight."
            ),
            "footage_queries": ["phone charging overnight bedroom", "battery percentage screen closeup", "phone on charger dark room", "person waking up checking phone"],
            "captions": ["Optimized Battery Charging", "Settings > Battery > Battery Health", "Full charge overnight = extra wear"],
        },
    {
            "slug": "back_tap_gesture",
            "series": "Settings worth changing",
            "format": "hidden_feature",
            "title": "The gesture built into your phone that almost nobody turns on",
            "script": (
                "There's a feature buried in accessibility settings that turns the back of your phone into an "
                "extra button. It's called Back Tap on iPhone, and there's an Android equivalent on most phones "
                "called tap gestures. You set an action for a double tap and a separate action for a triple tap "
                "on the back of the phone - things like taking a screenshot, opening the camera, or toggling "
                "flashlight. It's genuinely useful for taking a discreet screenshot without fumbling for two "
                "buttons at once. Find it on iPhone under Settings, Accessibility, Touch, Back Tap. It takes "
                "ten seconds to set up and most people who try it end up using it constantly."
            ),
            "footage_queries": ["hand holding phone back view", "tapping phone screen closeup", "phone accessibility settings menu", "person taking screenshot phone"],
            "captions": ["Settings > Accessibility > Touch", "Back Tap", "Double-tap = screenshot"],
        },
    {
            "slug": "mechanical_keyboard_budget",
            "series": "Before you buy",
            "format": "under_budget",
            "title": "You don't need a $150 keyboard to stop hating how you type",
            "hook_text": "$150 keyboard? Not needed",
            "hook_emph": "$150",
            # Script upgraded Oct 16, 2026 for the Instagram re-post (title unchanged
            # so performance.py still matches the original YouTube upload).
            "script": (
                "You don't need a hundred-fifty-dollar keyboard to stop hating how you type. If you're on a flat "
                "laptop keyboard or a mushy membrane board, a budget mechanical keyboard is one of the best upgrades "
                "for your desk. Each key has its own switch, so you get a clean, consistent press instead of "
                "bottoming out on rubber. Pick brown switches for a quiet tactile bump, or red for a smooth press. "
                "Entry-level boards get you most of the feel of the enthusiast ones for a fraction of the price. "
                "The difference shows up at the end of a long day, and"
            ),
            "footage_queries": ["mechanical keyboard typing closeup", "laptop keyboard typing", "rgb mechanical keyboard", "desk setup keyboard mouse"],
            "captions": [],
            "graphics": [
                {"type": "versus", "at": "membrane", "left": ["Membrane", "mushy, bottoms out"],
                 "right": ["Per-key switch", "clean, even press"], "winner": "right"},
                {"type": "checklist", "at": "brown", "title": "Pick your switch",
                 "items": ["Brown: quiet tactile bump", "Red: smooth and linear"], "reveal_at": ["brown", "red"]},
            ],
            "hashtags": ["mechanicalkeyboard", "desksetup", "techtips"],
            "tags": ["budget mechanical keyboard", "best cheap keyboard", "mechanical keyboard switches"],
            "question": "What keyboard are you typing on right now?",
            "affiliate": {"product_name": "budget mechanical keyboard", "search_term": "mechanical keyboard"},
        },
    {
            "slug": "usb_c_lightning_why",
            "series": "Charging, decoded",
            "format": "comparison",
            "title": "Why the USB-C switch actually matters, not just for cables",
            "hook_text": "USB-C isn't about the cable",
            "hook_emph": "USB-C",
            # Script upgraded Oct 16, 2026 for the Instagram re-post (title unchanged).
            "script": (
                "Switching from Lightning to USB-C isn't really about which cable you carry. It's about what the port "
                "can do. Lightning ran at roughly the same speed for over a decade. USB-C is an open standard, so the "
                "same port can handle fast charging, external displays, or data transfers many times faster, "
                "depending on the device and the cable. That flexibility has a catch. Two USB-C cables can look "
                "identical and still behave completely differently, so the cable in the box matters more than it used "
                "to. Keep the fast one for your laptop and phone, because"
            ),
            "footage_queries": ["bunch of wires cables", "laptop charging", "portable ssd usb c", "usb port laptop", "phone charging"],
            "captions": [{"text": "Same plug, different cables", "at": "identical"}],
            "graphics": [
                {"type": "versus", "at": "ran", "left": ["Lightning", "one fixed speed"],
                 "right": ["USB-C", "charging, video, data"], "winner": "right"},
            ],
            "hashtags": ["usbc", "iphone", "techtips"],
            "tags": ["usb c vs lightning", "usb c cable", "iphone usb c"],
            "question": "Are you fully switched to USB-C yet?",
        },
    {
            "slug": "old_phone_security_camera",
            "series": "Before you buy",
            "format": "life_hack",
            "title": "That old phone in your drawer can replace a $60 security camera",
            "script": (
                "If you have an old phone sitting unused in a drawer, it can work as a genuinely functional home "
                "security camera instead of buying a dedicated one. Free apps like Alfred or your phone's own "
                "camera with a basic motion-detection app turn it into a live feed you can check from your current "
                "phone, with push notifications when it detects movement. Mount it on a cheap tripod or even just "
                "prop it against something facing a doorway, keep it plugged into power full time, and connect it "
                "to your wifi. The video quality on a phone from a few years ago is usually better than what "
                "budget dedicated security cameras actually offer, and it costs nothing since you already own the "
                "hardware."
            ),
            "footage_queries": ["old smartphone on shelf", "phone mounted on tripod", "home security camera app screen", "phone facing doorway"],
            "captions": ["Old phone + free app", "= live security feed", "Better camera than most $60 options"],
        },
    {
            "slug": "counterfeit_charger_red_flags",
            "series": "Charging, decoded",
            "format": "red_flag",
            "title": "Three signs a cheap charger is actually dangerous, not just low quality",
            "script": (
                "Not all cheap chargers are just slow - some are genuinely unsafe, and there are specific signs "
                "worth checking before you plug one in overnight. First, weight: a real fast charger has real "
                "components inside, so if it feels suspiciously light and hollow, that's a red flag. Second, "
                "check for a certification mark like UL or CE printed on it - counterfeit chargers routinely fake "
                "these, but the complete absence of any mark at all is worse. Third, if it gets noticeably hot "
                "just sitting there charging a phone at normal speed, that's a sign of poor internal regulation, "
                "which is how house fires from chargers actually happen. None of these guarantee safety on their "
                "own, but a charger that fails more than one of them isn't worth the risk for the couple dollars "
                "you'd save."
            ),
            "footage_queries": ["phone charger plugged into wall", "charging cable and adapter closeup", "wall outlet with plug", "phone charging warning concept"],
            "captions": ["Suspiciously light = red flag", "No certification mark = red flag", "Hot to the touch = red flag"],
        },
    {
            "slug": "usb_c_cable_speed_test",
            "series": "Charging, decoded",
            "format": "comparison",
            "title": "Why two identical USB-C cables can charge at totally different speeds",
            "script": (
                "Grab two USB-C cables from your drawer. They look identical, but one might charge a laptop at a "
                "hundred watts while the other tops out at sixty, and one might move files dozens of times faster. "
                "Here's how to tell them apart. First, check the plug or the box for a wattage, like sixty or two "
                "hundred forty watts. Anything above sixty needs a tiny chip called an e-marker, which is why cheap "
                "cables usually stop there. Second, look for a speed rating, like twenty or forty gigabits per "
                "second. No rating? Assume it's stuck at old USB two speeds. So before you blame your laptop for a "
                "slow transfer,"
            ),
            "footage_queries": ["bunch of wires cables", "laptop charging", "portable ssd usb c", "usb port laptop", "phone charging"],
            "captions": [],
            "graphics": [
                {"type": "versus", "at": "charge", "left": ["Cable A", "100W + fast data"],
                 "right": ["Cable B", "60W + USB 2 speed"]},
                {"type": "checklist", "at": "wattage", "title": "Read the label",
                 "items": ["Over 60W: e-marker", "Speed: 20 or 40 Gbps", "No rating = basic cable"],
                 "reveal_at": ["wattage", "speed", "no"]},
            ],
            "hashtags": ["usbc", "techtips", "charging"],
            "tags": ["usb c cable", "usb c cable speed", "e-marker", "usb c charging"],
            "question": "Do you know which of your cables is the fast one?",
            "affiliate": {"product_name": "240W USB-C cable with e-marker (USB4 40Gbps)", "search_term": "usb4 240w usb c cable"},
        },
    {
            "slug": "flagship_vs_midrange_phone",
            "series": "Before you buy",
            "format": "under_budget",
            "title": "You don't need a $1,000 phone. Here's what the expensive one actually adds",
            "hook_text": "What $1,000 phones add",
            "hook_emph": "$1,000",
            "script": (
                "You don't need a thousand-dollar phone. Here's what the expensive one actually gets you. A good "
                "mid-range phone runs the same apps, messaging and streaming just as smoothly for everyday use. What "
                "a flagship really adds comes down to three things: better photos in low light and at zoom, a faster "
                "chip that mostly matters for heavy gaming, and sometimes more years of software updates. That last "
                "one matters most. A cheaper phone with six or seven years of updates can easily outlast a pricier "
                "one. So check the update promise first, the camera second, and the chip last, because"
            ),
            "footage_queries": ["smartphone closeup", "phone camera night photo", "taking photo with smartphone",
                                "mobile gaming on phone", "smartphone screen scrolling", "phone software update screen",
                                "comparing two smartphones"],
            "captions": [],
            "graphics": [
                {"type": "versus", "at": "mid-range", "left": ["Mid-range", "same apps, just as smooth"],
                 "right": ["Flagship", "camera, chip, updates"], "dur": 4.6},
                {"type": "checklist", "at": "three", "title": "What $1,000 buys",
                 "items": ["Low-light + zoom photos", "Faster chip (gaming)", "More years of updates"],
                 "reveal_at": ["photos", "chip", "updates"]},
                {"type": "steps", "at": "check", "title": "Check in this order",
                 "items": ["Years of updates", "Camera", "Chip"], "reveal_at": ["update", "camera", "chip"]},
            ],
            "hashtags": ["smartphone", "techtips", "budgettech"],
            "tags": ["flagship vs midrange", "best budget phone", "phone buying guide"],
            "question": "Would you go mid-range for your next phone?",
        },
    {
            "slug": "esim_vs_physical_sim",
            "series": "Settings worth changing",
            "format": "comparison",
            "title": "eSIM vs a physical SIM card: what actually changes for you",
            "hook_text": "eSIM vs SIM: what changes",
            "hook_emph": "eSIM",
            "script": (
                "Your next phone might not even have a SIM tray. With an eSIM, your number "
                "lives on a chip built into the phone, not a card you can pop out. The upside: a thief can't just "
                "pull your SIM to grab your text codes, and you can add a cheap travel data plan from an app before "
                "you even land. The catch is switching phones. Instead of moving a card, you transfer the eSIM during "
                "setup or through your carrier. So before you wipe or trade in an old phone, move the eSIM first, "
                "because"
            ),
            "footage_queries": ["sim card", "smartphone settings", "traveler at airport using phone",
                                "airplane window travel", "setting up new smartphone", "hand holding two smartphones",
                                "smartphone closeup"],
            "captions": [{"text": "Cheap travel data from an app", "at": "cheap"}],
            "graphics": [
                {"type": "versus", "at": "upside", "left": ["SIM card", "easy to pull out"],
                 "right": ["eSIM", "can't be pulled out"], "winner": "right", "dur": 4.3},
                {"type": "steps", "at": "catch", "title": "Switching phones",
                 "items": ["Transfer during setup", "Or through your carrier", "Move it before you wipe"],
                 "reveal_at": ["transfer", "carrier", "wipe"]},
            ],
            "hashtags": ["esim", "iphone", "techtips"],
            "tags": ["esim vs sim", "what is esim", "esim travel"],
            "question": "Have you switched to eSIM yet?",
        },
    {
            "slug": "tech_gifts_under_30",
            "series": "Before you buy",
            "format": "under_budget",
            "title": "Three tech gifts under $30 people actually use",
            "hook_text": "3 tech gifts under $30",
            "hook_emph": "$30",
            "script": "Three tech gifts under thirty dollars that won't end up in a drawer. First, a small thirty-watt USB-C charger. Most phones ship without one now, and it charges far faster than an old cube. Second, a long braided USB-C cable, because the one in the box never reaches the bed or the couch. Third, a tracker for their keys: an AirTag for iPhone users, or a Tile if they're on Android. Each one solves a problem they hit every day, which is the whole trick. So if you're stuck on a gift for someone who has everything, start with these",
            "footage_queries": [
                "usb c charger closeup",
                "braided usb cable",
                "phone charging on bed",
                "keys on table",
                "wrapped gifts table"
            ],
            "captions": [],
            "graphics": [
                {
                    "type": "checklist",
                    "at": "charger",
                    "title": "Under $30",
                    "items": [
                        "30W USB-C charger",
                        "Long braided cable",
                        "Key tracker"
                    ],
                    "reveal_at": [
                        "charger",
                        "cable",
                        "tracker"
                    ],
                    "hold": 1.2
                },
                {
                    "type": "specs",
                    "at": "solves",
                    "title": "Typical prices",
                    "rows": [
                        [
                            "30W charger",
                            "~$20"
                        ],
                        [
                            "Braided cable",
                            "~$12"
                        ],
                        [
                            "AirTag / Tile",
                            "~$25-29"
                        ]
                    ],
                    "source": "source: typical US retail, Oct 2026"
                }
            ],
            "hashtags": [
                "giftideas",
                "techgifts",
                "techtips"
            ],
            "tags": [
                "tech gifts under 30",
                "cheap tech gifts",
                "tech stocking stuffers"
            ],
            "question": "What's the most useful cheap gift you've ever gotten?",
            "affiliate": {
                "product_name": "30W USB-C PD GaN charger",
                "search_term": "30W USB-C charger"
            }
        },
    {
            "slug": "charger_brick_matters",
            "series": "Charging, decoded",
            "format": "before_you_buy",
            "title": "Your phone charges slowly because of the brick, not the cable",
            "hook_text": "Slow charging? It's the 5W brick",
            "hook_emph": "5W",
            "script": (
                "If your phone charges slowly, the brick is usually the problem, not the cable. Those old cube "
                "chargers often put out just five watts, while most modern phones can take twenty, twenty-five, or "
                "more. When you buy a new one, look for P D, short for Power Delivery, and a wattage printed right on "
                "the brick. Chargers sold as GaN pack that power into a much smaller body, and many have several "
                "ports. Just know they split their power when you plug in more than one device. For a single phone, "
                "twenty to thirty watts with P D is the sweet spot. Try one, and you'll see that"
            ),
            "footage_queries": ["charger brick", "phone charging cable", "phone charger plugged into wall",
                                "usb cable plug", "smartphone charging", "power outlet",
                                "charging station smartwatch"],
            "captions": [{"text": "Several ports share the power", "at": "split"},
                         {"text": "One phone: 20-30W with PD", "at": "single"}],
            "graphics": [
                {"type": "stat", "at": "five", "from": 5, "to": 30, "unit": "W", "label": "Old cube brick vs modern PD",
                 "dur": 4.0},
                {"type": "checklist", "at": "look", "title": "Check the brick",
                 "items": ["PD (Power Delivery)", "Wattage printed on it", "GaN: smaller, multi-port"],
                 "reveal_at": ["p", "wattage", "gan"], "hold": 2.4},
            ],
            "hashtags": ["charging", "techtips", "iphone"],
            "tags": ["fast charger", "usb c pd charger", "gan charger", "slow charging fix"],
            "question": "What wattage is the charger on your nightstand?",
            "affiliate": {"product_name": "30W USB-C PD GaN charger", "search_term": "30w usb c gan charger"},
        },
    {
            "slug": "airtag_vs_tile_gift",
            "series": "Before you buy",
            "format": "comparison",
            "title": "AirTag or Tile? Check their phone before you buy one",
            "hook_text": "AirTag or Tile? Ask first",
            "hook_emph": "AirTag",
            "script": "An AirTag is useless as a gift for someone with an Android phone. It only sets up on an iPhone or iPad, and it finds things through Apple's Find My network, which is huge because nearly every iPhone nearby helps locate it. A Tile works with both iPhone and Android, so it's the safe pick when you don't know what phone they carry. Its network is smaller, though, so it's better for keys around the house than a bag lost across town. Android also has Google's Find Hub network, with trackers from brands like Chipolo and Pebblebee. So before you wrap a tracker, find out what phone they use, because",
            "footage_queries": [
                "airtag closeup",
                "keys on table",
                "android phone in hand",
                "backpack airport",
                "wrapping gift box"
            ],
            "captions": [],
            "graphics": [
                {
                    "type": "versus",
                    "at": "only",
                    "left": [
                        "AirTag",
                        "iPhone only"
                    ],
                    "right": [
                        "Tile",
                        "iPhone + Android"
                    ],
                    "reveal_at": [
                        "only",
                        "both"
                    ],
                    "hold": 2.0
                },
                {
                    "type": "checklist",
                    "at": "wrap",
                    "title": "Before you wrap it",
                    "items": [
                        "iPhone: AirTag",
                        "Android or unsure: Tile"
                    ],
                    "reveal_at": [
                        "tracker",
                        "phone"
                    ]
                }
            ],
            "hashtags": [
                "airtag",
                "giftideas",
                "techtips"
            ],
            "tags": [
                "airtag vs tile",
                "best tracker gift",
                "airtag for android"
            ],
            "question": "iPhone or Android in your house?",
            "affiliate": {
                "product_name": "Tile Mate bluetooth tracker",
                "search_term": "Tile Mate tracker"
            }
        },
    {
            "slug": "travel_esim_vs_roaming",
            "series": "Settings worth changing",
            "format": "comparison",
            "hook_pattern": "price_vs",
            "title": "Travel eSIM vs your carrier's day pass: what to use abroad",
            "hook_text": "$12/day vs a travel eSIM",
            "hook_emph": "$12",
            "script": (
                "A carrier day pass for data abroad often costs ten to twelve dollars a day, so a week-long trip adds "
                "up fast. A travel eSIM is usually the cheaper route. Apps like Airalo or Holafly sell data for a "
                "country, priced by the gigabyte or by the trip, and you install it before you leave. Check two things "
                "first: your phone has to be unlocked, and it has to support eSIM, which most recent phones do. When "
                "you land, switch data to the travel eSIM and turn off roaming on your main line, or a day pass can "
                "start by accident. Then compare the total for your trip, because"
            ),
            "footage_queries": ["traveler using phone at airport", "airport terminal travelers", "tourist using phone map city",
                                "phone settings screen", "airplane landing", "smartphone closeup"],
            "captions": [{"text": "Roaming off on your main line", "at": "land"}],
            "graphics": [
                {"type": "versus", "at": "cheaper", "left": ["Day pass", "~$10-12 a day"],
                 "right": ["Travel eSIM", "by the GB or trip"], "winner": "right", "dur": 4.4},
                {"type": "checklist", "at": "things", "title": "Check first",
                 "items": ["Phone is unlocked", "Phone supports eSIM"], "reveal_at": ["unlocked", "support"]},
            ],
            "hashtags": ["esim", "travel", "techtips"],
            "tags": ["travel esim", "international data plan", "esim vs roaming", "airalo"],
            "question": "Where are you traveling next?",
        },
    {
            "slug": "kindle_vs_tablet_gift",
            "series": "Before you buy",
            "format": "comparison",
            "title": "Kindle or a tablet: what to get the reader on your list",
            "hook_text": "Kindle vs tablet for a reader",
            "hook_emph": "Kindle",
            "script": "A Kindle beats a tablet that costs twice as much. Its E Ink screen reflects light like paper instead of shining it at your eyes, so it's comfortable for hours and stays sharp in direct sun. One charge lasts weeks, not a day, and there are no notifications pulling them out of the book. A tablet only wins if they also want video, color comics or games. One thing to check: Kindles are built around Amazon's book store, but in the US, Libby can send free library books straight to a Kindle. So for anyone who reads more than they scroll,",
            "footage_queries": [
                "kindle e reader closeup",
                "reading ebook on couch",
                "tablet video streaming",
                "library bookshelf",
                "person reading in sunlight"
            ],
            "captions": [
                {
                    "text": "No glare, even in sun",
                    "at": "sun"
                }
            ],
            "graphics": [
                {
                    "type": "versus",
                    "at": "reflects",
                    "left": [
                        "Kindle",
                        "weeks per charge"
                    ],
                    "right": [
                        "Tablet",
                        "charge it daily"
                    ],
                    "winner": "left",
                    "reveal_at": [
                        "weeks",
                        "day"
                    ],
                    "hold": 2.0
                },
                {
                    "type": "checklist",
                    "at": "check",
                    "title": "Before you buy",
                    "items": [
                        "They mostly read",
                        "Library? Check Libby"
                    ],
                    "reveal_at": [
                        "kindles",
                        "libby"
                    ]
                }
            ],
            "hashtags": [
                "kindle",
                "booktok",
                "giftideas"
            ],
            "tags": [
                "kindle vs ipad",
                "gift for readers",
                "is a kindle worth it"
            ],
            "question": "Paper books or e-reader?",
            "affiliate": {
                "product_name": "Kindle e-reader",
                "search_term": "Kindle Paperwhite"
            }
        },
    {
            "slug": "qi2_vs_magsafe",
            "series": "Charging, decoded",
            "format": "comparison",
            "title": "Qi2 vs MagSafe: do you need a new wireless charger?",
            "hook_text": "Qi2 is MagSafe for everyone",
            "hook_emph": "Qi2",
            "script": (
                "Qi2 is basically MagSafe made universal, and it's showing up on more and more chargers. Apple "
                "helped create it, so it uses the same kind of magnetic ring to snap your phone into the right spot. "
                "That alignment is the whole point. Old flat wireless pads waste energy as heat when your phone sits "
                "slightly off-center, which is why they charge slowly and run warm. A Qi2 charger works with recent "
                "iPhones and newer Android phones like the Pixel 10, and other phones can use it with a magnetic "
                "case. So if you're replacing an old wireless pad anyway, look for the Qi2 logo, because"
            ),
            "footage_queries": ["wireless charging phone", "wireless charging pad phone", "magnetic phone charger",
                                "smartphone on desk", "phone charging on desk", "charging station smartwatch",
                                "smartphone closeup"],
            "captions": [{"text": "Same magnetic ring as MagSafe", "at": "magnetic"},
                         {"text": "Look for the Qi2 logo", "at": "look"}],
            "graphics": [
                {"type": "versus", "at": "alignment", "left": ["Flat pad", "off-center, runs warm"],
                 "right": ["Qi2", "magnets snap it into place"], "winner": "right", "dur": 6.5},
                {"type": "checklist", "at": "works", "title": "Qi2 works with",
                 "items": ["Recent iPhones", "Pixel 10 + newer Android", "Others: a magnetic case"],
                 "reveal_at": ["iphones", "pixel", "case"]},
            ],
            "hashtags": ["qi2", "magsafe", "techtips"],
            "tags": ["qi2 charger", "magsafe vs qi2", "wireless charging"],
            "question": "MagSafe, Qi2, or still plugging in?",
            "affiliate": {"product_name": "Qi2 magnetic wireless charger", "search_term": "qi2 magnetic charger"},
        },
    {
            "slug": "projector_lumens_spec",
            "series": "Before you buy",
            "format": "before_you_buy",
            "hook_pattern": "one_spec",
            "two_part": {"id": "projector", "part": 1},
            "title": "Cheap projector? The one spec that matters is ANSI lumens",
            "hook_text": "The 1 projector spec to check",
            "hook_emph": "1",
            "script": (
                "The one spec that matters on a cheap projector is brightness, and the number on the box often isn't "
                "the real one. Many budget projectors advertise eight or ten thousand lumens, a light-source figure "
                "that isn't what reaches the wall. Look for ANSI lumens instead, which come from a standardized test. "
                "Around two hundred ANSI lumens is fine for a small picture in a dark bedroom, while a living room "
                "with some light needs closer to five hundred or more. If a listing hides the ANSI number, assume "
                "it's low. So when a mini projector looks like a bargain, skip the giant figure and look for the word "
                "ANSI, because"
            ),
            "footage_queries": ["movie night projector screen", "home projector on table", "watching movie on projector screen",
                                "dark bedroom", "living room tv", "family movie night living room"],
            "captions": [{"text": "No ANSI number? Assume it's low", "at": "hides"}],
            "graphics": [
                {"type": "versus", "at": "advertise", "left": ["Box claim", "10,000 lumens"],
                 "right": ["ANSI lumens", "standardized test"], "winner": "right",
                 "reveal_at": ["advertise", "ansi"], "hold": 2.0},
                {"type": "checklist", "at": "around", "title": "ANSI lumens you need",
                 "items": ["Dark bedroom: ~200", "Some light: 500+"], "reveal_at": ["dark", "living"]},
            ],
            "hashtags": ["projector", "giftideas", "techtips"],
            "tags": ["best cheap projector", "ansi lumens", "mini projector gift"],
            "question": "Bedroom, living room or backyard: where would yours go?",
        },
    {
            "slug": "projector_80_vs_300",
            "series": "Before you buy",
            "format": "comparison",
            "hook_pattern": "price_vs",
            "two_part": {"id": "projector", "part": 2},
            "title": "$80 vs $300 projector: what the extra money actually buys",
            "hook_text": "$80 vs $300 projector",
            "hook_emph": "$80",
            "script": (
                "A projector around eighty bucks that says four K usually isn't four K at all. It accepts a four K "
                "signal, but the chip inside is often only HD or full HD, so look for the word native. One closer to "
                "three hundred bucks buys three more things: brightness you can measure in ANSI lumens, "
                "streaming apps built in instead of a separate stick, and quieter fans, often with autofocus. The cheap one is fine "
                "for the occasional kids' movie. If movie night is every week, spend more, because"
            ),
            "footage_queries": ["home theater projector", "kids watching movie projector", "movie night projector screen",
                                "streaming stick tv", "kids watching movie", "living room movie night"],
            "captions": [{"text": "Look for the word native", "at": "native"}],
            "graphics": [
                {"type": "versus", "at": "accepts", "left": ["Says 4K", "accepts the signal"],
                 "right": ["Native", "what you actually see"], "winner": "right", "dur": 4.2},
                {"type": "checklist", "at": "buys", "title": "What $300 adds",
                 "items": ["Real ANSI lumens", "Built-in streaming apps", "Quieter, autofocus"],
                 "reveal_at": ["brightness", "streaming", "quieter"]},
            ],
            "hashtags": ["projector", "movienight", "techtips"],
            "tags": ["cheap projector vs expensive", "best projector under 300", "native 1080p projector"],
            "question": "Would you spend $80 or $300 on a projector?",
        },
    {
            "slug": "budget_anc_earbuds",
            "series": "Before you buy",
            "format": "under_budget",
            "title": "You don't need $250 earbuds for good noise cancelling",
            "hook_text": "$250 earbuds? It's the seal",
            "hook_emph": "$250",
            "script": (
                "You don't need two-hundred-fifty-dollar earbuds for good noise cancelling. Here's what actually "
                "blocks the noise. The noise cancelling chip handles low, steady sounds like engine hum or an air "
                "conditioner, but it barely touches voices or a door slamming. What blocks those is the seal: how "
                "well the ear tip plugs your ear. That's why an under-a-hundred-dollar pair with the right fit can get "
                "surprisingly close to a flagship. The expensive pairs mostly add better call quality and app "
                "features. So before you upgrade, try every tip size in the box and run the fit test if your app has "
                "one, because"
            ),
            "footage_queries": ["wireless earbuds", "wireless earbuds case closeup", "air conditioner",
                                "door closing", "airplane cabin passengers", "person putting in earbuds",
                                "person wearing earbuds commuting"],
            "captions": [{"text": "Right fit: close to a flagship", "at": "fit"},
                         {"text": "Pricier pairs add calls + app features", "at": "expensive"}],
            "graphics": [
                {"type": "versus", "at": "chip", "left": ["ANC chip", "blocks engine hum, AC"],
                 "right": ["Ear tip seal", "blocks voices, slams"], "reveal_at": ["chip", "seal"], "hold": 2.2},
                {"type": "checklist", "at": "upgrade", "title": "Before you upgrade",
                 "items": ["Try every tip size", "Run the fit test"], "reveal_at": ["tip", "fit"]},
            ],
            "hashtags": ["earbuds", "airpods", "techtips"],
            "tags": ["best budget earbuds", "noise cancelling earbuds", "airpods pro alternative"],
            "question": "What earbuds are you using right now?",
            "affiliate": {"product_name": "noise cancelling wireless earbuds", "search_term": "noise cancelling earbuds"},
        },
    {
            "slug": "photo_printer_gift_of_week",
            "series": "Gift of the week",
            "format": "gift_pick",
            "hook_pattern": "look_identical",
            "title": "Mini photo printer gift: Zink or dye? Check the paper first",
            "hook_text": "Same printer? Different prints",
            "hook_emph": "prints",
            "script": (
                "Two mini photo printers can look almost the same and make completely different prints. Zink printers, "
                "like the Kodak Step, use paper with the color built in, so there's no ink at all. You get two by "
                "three inch sticky-back prints in under a minute, which kids and teens love for journals, lockers and "
                "phone cases. Printers that use dye cartridges make bigger prints that look more like real photos, "
                "with a protective coat on top. So for the scrapbooker or the teenager, a Zink printer is the fun "
                "gift. For someone who frames photos, go with dye. Ask which they'd use, because"
            ),
            "footage_queries": ["printing photos", "polaroid photos on table", "teenager decorating journal",
                                "photo album", "framed photos on wall", "wrapping gift box"],
            "captions": [{"text": "Prints in under a minute", "at": "minute"}],
            "graphics": [
                {"type": "versus", "at": "zink", "left": ["Zink", "sticky-back, no ink"],
                 "right": ["Dye cartridge", "photo look, coated"], "reveal_at": ["zink", "dye"], "hold": 2.0},
                {"type": "checklist", "at": "scrapbooker", "title": "Who it's for",
                 "items": ["Journals, lockers: Zink", "Framed photos: dye"], "reveal_at": ["scrapbooker", "frames"]},
            ],
            "hashtags": ["giftideas", "photoprinter", "techgifts"],
            "tags": ["mini photo printer", "kodak step printer", "gifts for teens", "photo printer gift"],
            "question": "Who on your list would actually use a photo printer?",
            "affiliate": {"product_name": "Kodak Step instant photo printer (Zink)", "search_term": "kodak step photo printer"},
        },
    {
            "slug": "instant_read_thermometer",
            "series": "Kitchen tech, decoded",
            "format": "under_budget",
            "hook_pattern": "price_vs",
            "title": "Instant-read thermometer: the $20 one does most of the job",
            "hook_text": "$20 vs $100 thermometer",
            "hook_emph": "$20",
            "script": (
                "A twenty-dollar instant-read thermometer does most of what a hundred-dollar one does. At the top end "
                "you're paying for speed and precision: premium models read in about a second and are accurate to "
                "within about half a degree. Budget ones, like the ThermoPro TP19H, take a few seconds at most, which "
                "is plenty for chicken, steak or a holiday turkey. Check three things: a probe long enough to reach "
                "the center of a roast, a backlit screen for grilling after dark, and a waterproof rating so it "
                "survives the sink. Then cook to temperature, not time, since"
            ),
            "footage_queries": ["grilling steak", "cooking steak pan", "roast chicken oven",
                                "grilling at night", "washing dishes sink", "thanksgiving turkey"],
            "captions": [{"text": "Cook to temperature, not time", "at": "temperature"}],
            "graphics": [
                {"type": "versus", "at": "paying", "left": ["$100 model", "1-second reads"],
                 "right": ["~$20 model", "a few seconds"], "dur": 4.2},
                {"type": "checklist", "at": "three", "title": "Check these",
                 "items": ["Probe reaches the center", "Backlit screen", "Waterproof"],
                 "reveal_at": ["probe", "backlit", "waterproof"]},
            ],
            "hashtags": ["kitchengadgets", "cooking", "techtips"],
            "tags": ["instant read thermometer", "best meat thermometer", "thermopro tp19h", "gifts for dad"],
            "question": "Do you cook by time or by temperature?",
            "affiliate": {"product_name": "instant-read meat thermometer", "search_term": "instant read meat thermometer"},
        },
    {
            "slug": "wifi7_vs_wifi6_router",
            "series": "Before you buy",
            "format": "comparison",
            "title": "Wi-Fi 7 vs Wi-Fi 6: do you actually need the new router?",
            "hook_text": "Wi-Fi 7 router? Check your plan",
            "hook_emph": "Wi-Fi 7",
            "script": (
                "A new Wi-Fi 7 router probably won't make your internet any faster. Your wifi can only be "
                "as fast as the plan coming into your house. If you're paying for three hundred megabits, a decent "
                "Wi-Fi 6 router already delivers that, so Wi-Fi 7's multi-gig speeds just go unused. It also only "
                "helps devices that support it, which is still mostly the newest phones and laptops. Where it does "
                "help is a home packed with devices, or a multi-gig fiber plan. So before you upgrade, run a speed "
                "test right next to your router, because unless you're on multi-gig fiber,"
            ),
            "footage_queries": ["router closeup", "internet speed test on phone", "family using devices at home",
                                "laptop on couch at home", "smartphone and laptop on desk", "fiber optic cable closeup",
                                "wifi network laptop"],
            "captions": [{"text": "Speed test next to the router", "at": "test"}],
            "graphics": [
                # 9.6 / 46 Gbps: peak PHY rates in the IEEE 802.11ax (Wi-Fi 6) and
                # 802.11be (Wi-Fi 7) standards; 300 Mbps is the plan in the narration.
                {"type": "specs", "at": "three", "title": "Your plan vs the router",
                 "rows": [["Your plan", "300 Mbps"], ["Wi-Fi 6 peak", "9.6 Gbps"], ["Wi-Fi 7 peak", "46 Gbps"]],
                 "highlight": 0, "reveal_at": ["three", "6", "multi"],
                 "source": "Peak rates: IEEE 802.11ax / 802.11be"},
                {"type": "checklist", "at": "helps", "title": "Wi-Fi 7 only helps",
                 "items": ["Devices that support it", "Device-packed homes", "Multi-gig fiber plans"],
                 "reveal_at": ["support", "packed", "fiber"]},
            ],
            "hashtags": ["wifi", "techtips", "router"],
            "tags": ["wifi 7 vs wifi 6", "do i need wifi 7", "slow wifi fix"],
            "question": "What speed do you actually get next to your router?",
        },
    {
            "slug": "streaming_stick_gift",
            "series": "Before you buy",
            "format": "before_you_buy",
            "title": "Before you gift a streaming stick, check their TV",
            "hook_text": "Streaming stick? Check TV",
            "hook_emph": "TV",
            "script": "A streaming stick can be a pointless gift if their TV is already smart. But it's one of the best upgrades for an older TV, or a smart TV whose built-in apps have gotten slow. Before you buy, check two things. First, the ports: it needs a free HDMI port, and most also need power from the TV's USB port or a wall outlet. Second, resolution: if the TV is 4K, get a 4K stick, otherwise the cheaper HD model looks the same. Roku, Fire TV and Google TV all have the big apps, so pick the one that matches their phone or smart speaker, because",
            "footage_queries": [
                "streaming stick hdmi",
                "tv remote living room",
                "hdmi port back of tv",
                "4k tv living room",
                "family watching tv"
            ],
            "captions": [
                {
                    "text": "Match their phone or speaker",
                    "at": "matches"
                }
            ],
            "graphics": [
                {
                    "type": "checklist",
                    "at": "upgrades",
                    "title": "Worth it for",
                    "items": [
                        "TVs with no smart apps",
                        "Smart TVs gone slow"
                    ],
                    "reveal_at": [
                        "older",
                        "slow"
                    ]
                },
                {
                    "type": "checklist",
                    "at": "check",
                    "title": "Check the TV",
                    "items": [
                        "Free HDMI port",
                        "4K TV? Get a 4K stick"
                    ],
                    "reveal_at": [
                        "ports",
                        "resolution"
                    ]
                }
            ],
            "hashtags": [
                "streaming",
                "giftideas",
                "techtips"
            ],
            "tags": [
                "best streaming stick gift",
                "roku vs fire tv stick",
                "do i need a streaming stick"
            ],
            "question": "Is your TV's built-in app menu slow too?",
            "affiliate": {
                "product_name": "4K streaming stick",
                "search_term": "4K streaming stick"
            }
        },
    {
            "slug": "ssd_old_laptop_upgrade",
            "series": "Before you buy",
            "format": "under_budget",
            "title": "Don't replace your slow old laptop until you check this one part",
            "hook_text": "Slow laptop? Swap in an SSD",
            "hook_emph": "SSD",
            "script": (
                "Don't replace your slow old laptop until you check this one part. If it's five or more years old and "
                "takes forever to boot, the culprit is often a spinning hard drive, not the processor. Swapping in a "
                "solid-state drive costs far less than a new laptop and cuts boot times from minutes to seconds. But check "
                "two things first. Does your laptop have a replaceable drive? Most older Windows laptops do, but "
                "newer MacBooks don't. And which type does it take: a two-and-a-half-inch SATA drive, or a small M "
                "dot two stick? Search your model number plus SSD upgrade, and"
            ),
            "footage_queries": ["hard drive closeup", "old laptop on desk", "frustrated person waiting at laptop",
                                "computer repair technician", "laptop motherboard", "opening laptop back panel",
                                "person typing on laptop happy"],
            "captions": [{"text": "Spinning hard drive = slow boot", "at": "spinning"}],
            "graphics": [
                {"type": "versus", "at": "swapping", "left": ["Hard drive", "boots in minutes"],
                 "right": ["SSD", "boots in seconds"], "winner": "right", "dur": 5.6},
                {"type": "checklist", "at": "check", "title": "Before you buy",
                 "items": ["Replaceable drive?", "SATA 2.5\" or M.2?", "Search: model + SSD"],
                 "reveal_at": ["replaceable", "sata", "search"]},
            ],
            "hashtags": ["laptop", "pcupgrade", "techtips"],
            "tags": ["ssd upgrade", "slow laptop fix", "hdd to ssd"],
            "question": "How old is the laptop you're using right now?",
            "affiliate": {"product_name": "2.5 inch SATA SSD 500GB", "search_term": "2.5 inch sata ssd 500gb"},
        },
    {
            "slug": "smart_speaker_gift",
            "series": "Before you buy",
            "format": "comparison",
            "title": "Echo or Nest? Pick the smart speaker that fits their home",
            "hook_text": "Echo or Nest gift?",
            "hook_emph": "Echo",
            "script": "The best smart speaker gift is whichever one matches the stuff they already own. An Echo runs Alexa and fits homes that use Amazon, like Prime Music, a Ring doorbell or a Fire TV. A Nest speaker runs Google's assistant and fits homes with Android phones, Google TV or Nest cameras. If they have an iPhone and Apple Music, a HomePod mini is the one that really works with it, though it costs more. Most smart plugs and bulbs work with Alexa and Google, so either one can run their lights. So before you pick by price, look at their phone and their TV, because",
            "footage_queries": [
                "smart speaker closeup",
                "amazon echo speaker",
                "google nest speaker",
                "smart home living room",
                "video doorbell"
            ],
            "captions": [
                {
                    "text": "iPhone home? HomePod mini",
                    "at": "homepod"
                }
            ],
            "graphics": [
                {
                    "type": "versus",
                    "at": "echo",
                    "left": [
                        "Echo",
                        "Amazon homes"
                    ],
                    "right": [
                        "Nest",
                        "Google homes"
                    ],
                    "reveal_at": [
                        "echo",
                        "nest"
                    ],
                    "hold": 2.0
                },
                {
                    "type": "checklist",
                    "at": "pick",
                    "title": "Look at their",
                    "items": [
                        "Phone",
                        "TV"
                    ],
                    "reveal_at": [
                        "phone",
                        "tv"
                    ]
                }
            ],
            "hashtags": [
                "smarthome",
                "giftideas",
                "alexa"
            ],
            "tags": [
                "echo vs google nest",
                "best smart speaker gift",
                "alexa vs google home"
            ],
            "question": "Alexa, Google, or neither in your house?",
            "affiliate": {
                "product_name": "smart speaker",
                "search_term": "Echo Pop smart speaker"
            }
        },
    {
            "slug": "burr_vs_blade_grinder",
            "series": "Kitchen tech, decoded",
            "format": "comparison",
            "hook_pattern": "price_vs",
            "title": "Blade vs burr coffee grinder: why the $20 one tastes bitter",
            "hook_text": "$20 grinder, bitter coffee",
            "hook_emph": "$20",
            "script": (
                "A twenty-dollar blade grinder can make good beans taste bitter and sour in the same cup. The blade "
                "chops at random, so you get dust next to big chunks. The dust over-extracts and turns bitter, while "
                "the chunks under-extract and taste sour. A burr grinder crushes beans between two plates set a fixed "
                "distance apart, so the pieces come out about the same size. That consistency often matters more than "
                "the coffee maker. Entry-level burr grinders, like the Baratza Encore, have forty settings, from fine "
                "for pour-over to coarse for French press. Before you buy a new coffee maker, upgrade the grinder, "
                "because"
            ),
            "footage_queries": ["coffee grinder", "coffee beans closeup", "ground coffee",
                                "pour over coffee", "french press coffee", "coffee maker kitchen"],
            "captions": [{"text": "Upgrade the grinder first", "at": "upgrade"}],
            "graphics": [
                {"type": "checklist", "at": "dust", "title": "Uneven grind", "style": "avoid",
                 "items": ["Dust: bitter", "Chunks: sour"], "reveal_at": ["dust", "chunks"]},
                {"type": "versus", "at": "crushes", "left": ["Blade", "random chop"],
                 "right": ["Burr", "even size"], "winner": "right", "dur": 4.4},
            ],
            "hashtags": ["coffee", "kitchengadgets", "techtips"],
            "tags": ["burr vs blade grinder", "best coffee grinder", "baratza encore"],
            "question": "Blade, burr or pre-ground in your kitchen?",
            "affiliate": {"product_name": "conical burr coffee grinder", "search_term": "burr coffee grinder"},
        },
    {
            "slug": "keyboard_gift_size",
            "series": "Before you buy",
            "format": "before_you_buy",
            "hook_pattern": "dont_until",
            "title": "Gifting a mechanical keyboard? Check the size before the switches",
            "hook_text": "Don't gift a keyboard yet",
            "hook_emph": "keyboard",
            "script": (
                "Don't gift a mechanical keyboard until you know whether they use a number pad. Full-size boards have "
                "one, which matters for spreadsheets and data entry. Tenkeyless boards drop it, so the mouse sits "
                "closer and the desk feels bigger. Seventy-five percent boards go smaller still but keep the arrows "
                "and the function row, which makes them a safe pick for most gamers and writers. Then think about "
                "noise. If they share a room or take calls, choose red or brown switches over clicky blue ones. "
                "Budget tenkeyless boards like the Redragon K552 cost far less than enthusiast models. So it's simple:"
            ),
            "footage_queries": ["mechanical keyboard typing closeup", "spreadsheet on computer screen",
                                "gaming setup keyboard mouse", "person writing on laptop", "video call at desk",
                                "wrapped gift box"],
            "captions": [],
            "graphics": [
                {"type": "checklist", "at": "spreadsheets", "title": "Pick the size",
                 "items": ["Full: number pad", "Tenkeyless: no numpad", "75%: keeps the arrows"],
                 "reveal_at": ["spreadsheets", "tenkeyless", "percent"]},
                {"type": "versus", "at": "noise", "left": ["Blue switches", "clicky, loud"],
                 "right": ["Red or brown", "quieter"], "winner": "right", "dur": 4.0},
            ],
            "hashtags": ["mechanicalkeyboard", "giftideas", "desksetup"],
            "tags": ["mechanical keyboard gift", "tenkeyless vs full size", "gifts for gamers"],
            "question": "Number pad or no number pad?",
            "affiliate": {"product_name": "budget mechanical keyboard", "search_term": "mechanical keyboard"},
        },
    {
            "slug": "sms_codes_vs_authenticator",
            "series": "Security in 30 seconds",
            "format": "comparison",
            "title": "Text codes vs an authenticator app: which one actually protects you?",
            "hook_text": "Text codes: the weakest 2FA",
            "hook_emph": "Text codes",
            "script": (
                "Text message codes are better than nothing, but they're the weakest kind of two-factor. "
                "A scammer can talk your carrier into moving your number to their SIM card, and then your codes go "
                "straight to them. An authenticator app creates the codes on your phone itself, so there's nothing to "
                "intercept. Setting one up takes about thirty seconds per account. Install a free authenticator app, "
                "open your account's security settings, choose authenticator app, and scan the QR code. Start with "
                "your email and your bank, because"
            ),
            "footage_queries": ["text message", "text message on phone closeup", "phone text message notification",
                                "hacker typing laptop dark", "scanning qr code phone", "smartphone security",
                                "person banking on phone"],
            "captions": [{"text": "About 30 seconds per account", "at": "setting"}],
            "graphics": [
                {"type": "versus", "at": "scammer", "left": ["Text codes", "can be redirected"],
                 "right": ["App codes", "made on your phone"], "winner": "right",
                 "reveal_at": ["scammer", "authenticator"], "hold": 2.6},
                {"type": "steps", "at": "install", "items": ["Install the app", "Open security settings",
                                                             "Choose authenticator", "Scan the QR code"],
                 "reveal_at": ["install", "security", "choose", "scan"]},
            ],
            "hashtags": ["cybersecurity", "2fa", "techtips"],
            "tags": ["two factor authentication", "sim swap", "authenticator app"],
            "question": "Are you still using text codes anywhere?",
        },
    {
            "slug": "smart_ring_vs_watch_gift",
            "series": "Before you buy",
            "format": "comparison",
            "hook_pattern": "one_spec",
            "title": "Smart ring vs smartwatch gift: check the monthly fee first",
            "hook_text": "Smart ring gift? Check the fee",
            "hook_emph": "fee",
            "script": (
                "Some smart rings keep charging you after you buy them. The Oura Ring needs a membership, about six "
                "dollars a month, for most of its insights. Samsung's Galaxy Ring has no subscription, but it only "
                "works with Android phones. What a ring does well is sleep tracking, since it's comfortable at night "
                "and the battery lasts most of a week. What it can't do is show texts or take calls, because there's "
                "no screen. So for someone who wants notifications, get a watch. For better sleep data, a ring makes "
                "sense. Just remember that"
            ),
            "footage_queries": ["smartwatch on wrist", "sleeping in bed", "person sleeping at night",
                                "checking smartwatch notification", "person running with smartwatch", "phone health app"],
            "captions": [{"text": "No screen: no texts or calls", "at": "screen"}],
            "graphics": [
                {"type": "versus", "at": "membership", "left": ["Oura", "~$6 a month"],
                 "right": ["Galaxy Ring", "no fee, Android only"], "reveal_at": ["membership", "subscription"],
                 "hold": 1.8},
                {"type": "checklist", "at": "sleep", "title": "Ring or watch?",
                 "items": ["Ring: sleep tracking", "Watch: texts and calls"], "reveal_at": ["sleep", "notifications"]},
            ],
            "hashtags": ["smartring", "giftideas", "techtips"],
            "tags": ["smart ring", "oura vs galaxy ring", "smart ring vs smartwatch"],
            "question": "Would you wear a ring to bed for sleep data?",
        },
    {
            "slug": "air_fryer_size_check",
            "series": "Kitchen tech, decoded",
            "format": "before_you_buy",
            "hook_pattern": "one_spec",
            "title": "Before you buy an air fryer, check the quarts, not the presets",
            "hook_text": "Air fryer? Check the quarts",
            "hook_emph": "quarts",
            "script": (
                "The number that matters on an air fryer is the basket size in quarts. A two-quart model handles fries "
                "for one person. Three to four quarts fits two people, and a family of four usually needs five quarts "
                "or more, because food only crisps in a single layer. Pile it up and the middle steams instead. The "
                "presets matter far less, since most of them are just a temperature and a timer you could set "
                "yourself. A five-quart basket, like the Cosori Pro LE, covers most households. So if you're shopping "
                "for one this season, remember that"
            ),
            "footage_queries": ["crispy chicken wings", "family dinner table", "kitchen countertop appliances",
                                "cooking at home kitchen", "french fries on plate", "kitchen timer"],
            "captions": [{"text": "Single layer = crispy", "at": "layer"}],
            "graphics": [
                {"type": "specs", "at": "handles", "title": "Basket size",
                 "rows": [["1 person", "2 qt"], ["2 people", "3-4 qt"], ["Family of 4", "5 qt+"]],
                 "reveal_at": ["person", "people", "family"], "source": "typical sizing guidance"},
                {"type": "versus", "at": "presets", "left": ["Presets", "a temp + a timer"],
                 "right": ["Basket size", "what matters"], "winner": "right", "dur": 4.0},
            ],
            "hashtags": ["airfryer", "kitchengadgets", "techtips"],
            "tags": ["best air fryer", "air fryer size guide", "air fryer for family"],
            "question": "How many people does your air fryer cook for?",
            "affiliate": {"product_name": "5-quart basket air fryer", "search_term": "5 quart air fryer"},
        },
    {
            "slug": "move_router_before_upgrading",
            "series": "Before you buy",
            "format": "before_you_buy",
            "title": "Don't buy a new router until you try moving this one",
            "hook_text": "Router on the floor? Move it",
            "hook_emph": "floor",
            "script": (
                "Don't buy a new router until you try moving the one you have. Where it sits can matter more than "
                "which model it is. A router sends its signal outward in every direction, so one on the floor, inside "
                "a cabinet or behind the TV loses range right away. Put it up high, out in the open and as central as "
                "you can. Keep it away from mirrors and big metal objects, which reflect the signal, and from the "
                "microwave, which interferes with the two point four gigahertz band. Then run a speed test in your "
                "slowest room. If it's still slow, upgrade. But"
            ),
            "footage_queries": ["router", "tv cabinet living room", "hallway shelf home",
                                "person using phone on couch", "mirror in living room", "microwave oven closeup",
                                "internet speed test on phone"],
            "captions": [{"text": "Placement can matter more", "at": "matter"},
                         {"text": "Speed test in your slowest room", "at": "run"}],
            "graphics": [
                {"type": "versus", "at": "floor", "left": ["Floor or cabinet", "loses range right away"],
                 "right": ["Up high", "open and central"], "winner": "right",
                 "reveal_at": ["floor", "high"], "hold": 2.4},
                {"type": "checklist", "at": "keep", "title": "Keep it away from", "style": "avoid",
                 "items": ["Mirrors", "Big metal objects", "Microwaves (2.4 GHz)"],
                 "reveal_at": ["mirrors", "metal", "microwave"], "hold": 3.2},
            ],
            "hashtags": ["wifi", "router", "techtips"],
            "tags": ["slow wifi fix", "router placement", "wifi tips"],
            "question": "Where is your router right now?",
        },
    {
            "slug": "photo_frame_grandparents_gift",
            "series": "Before you buy",
            "format": "life_hack",
            "title": "The tech gift grandparents actually use every day",
            "hook_text": "Grandparents use this daily",
            "hook_emph": "daily",
            "script": "A Wi-Fi photo frame is the tech gift grandparents actually use every day. The family sends photos from their phones through an app, and they just show up on the frame, so there's nothing for grandma or grandpa to learn. Two things to check before you buy. Does it need a monthly subscription for storage or features? Some do, some don't. And set it up yourself before you give it, on their Wi-Fi if you can, so it works the moment they plug it in. Then add the first few photos, because",
            "footage_queries": [
                "digital photo frame",
                "grandmother smiling",
                "family taking photo smartphone",
                "elderly couple living room",
                "wrapped gift"
            ],
            "captions": [
                {
                    "text": "Nothing new to learn",
                    "at": "learn"
                }
            ],
            "graphics": [
                {
                    "type": "steps",
                    "at": "sends",
                    "title": "How it works",
                    "items": [
                        "Family sends photos",
                        "They appear on the frame"
                    ],
                    "reveal_at": [
                        "sends",
                        "show"
                    ]
                },
                {
                    "type": "checklist",
                    "at": "check",
                    "title": "Before you buy",
                    "items": [
                        "Subscription required?",
                        "Set it up first"
                    ],
                    "reveal_at": [
                        "subscription",
                        "yourself"
                    ]
                }
            ],
            "hashtags": [
                "giftideas",
                "grandparents",
                "techtips"
            ],
            "tags": [
                "gift for grandparents",
                "digital photo frame gift",
                "wifi photo frame"
            ],
            "question": "Who on your list would love this?",
            "affiliate": {
                "product_name": "WiFi digital photo frame",
                "search_term": "WiFi digital photo frame"
            }
        },
    {   'slug': 'phone_battery_before_upgrade',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'dont_until',
            'title': "Don't replace your phone until you check its battery health",
            'hook_text': 'Check battery before upgrading',
            'hook_emph': 'battery',
            'script': "Don't replace your phone until you check one number: battery health. On iPhone, it's in "
                      'Settings, Battery, Battery Health. Below eighty percent, Apple considers the battery worn, '
                      'and a worn battery can slow the phone down and leave it dead by mid-afternoon. A replacement '
                      'at Apple usually costs around a hundred dollars, a fraction of a new phone. On newer Pixels, '
                      'look under Settings, Battery. On Samsung, run the battery test in the Samsung Members app. If '
                      'the health is fine and the phone still lags, then upgrading makes sense. So before you head '
                      'to the store,',
            'footage_queries': [   'phone charging',
                                   'person using smartphone',
                                   'smartphone settings screen',
                                   'phone repair',
                                   'person holding iphone',
                                   'phone store'],
            'captions': [{'text': 'Samsung: Members app', 'at': 'samsung'}],
            'graphics': [   {   'type': 'stat',
                                'at': 'eighty',
                                'from': 100,
                                'to': 80,
                                'unit': '%',
                                'label': 'battery health: worn below this'},
                            {   'type': 'versus',
                                'at': 'replacement',
                                'left': ['New battery', 'about $100'],
                                'right': ['New phone', '$800+'],
                                'winner': 'left',
                                'reveal_at': ['replacement', 'fraction'],
                                'hold': 1.6}],
            'hashtags': ['iphone', 'battery', 'techtips'],
            'tags': ['should i upgrade my phone', 'phone battery health', 'iphone battery replacement'],
            'question': "What's your battery health at right now?"},
    {   'slug': 'electric_kettle_skip',
            'series': 'Kitchen tech, decoded',
            'format': 'under_budget',
            'hook_pattern': 'skip_version',
            'title': 'Electric kettle gift: skip the $90 one unless they drink tea',
            'hook_text': 'Skip the $90 kettle',
            'hook_emph': '$90',
            'script': 'Skip the ninety-dollar electric kettle unless they drink tea or make pour-over. In the US, '
                      "most kettles top out around fifteen hundred watts, because that's about what a normal outlet "
                      'can supply, so a twenty-five-dollar kettle boils water about as fast as an expensive one. '
                      'What the extra money buys is temperature control. Green tea tastes best around a hundred '
                      'seventy-five degrees, and pour-over coffee around two hundred, just under boiling. A '
                      'gooseneck spout helps with the slow, even pour. For pasta water and instant oatmeal, the '
                      'basic one is all they need. So ask what they actually make in the morning, and',
            'footage_queries': [   'kettle boiling water',
                                   'pouring hot water into cup',
                                   'green tea cup',
                                   'pour over coffee',
                                   'kitchen counter morning',
                                   'wrapped gift box'],
            'captions': [{'text': 'Pasta water? Basic is fine', 'at': 'pasta'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'watts',
                                'left': ['$25 kettle', 'about 1500W'],
                                'right': ['$90 kettle', 'about 1500W'],
                                'dur': 3.8},
                            {   'type': 'checklist',
                                'at': 'temperature',
                                'title': 'Worth paying for',
                                'items': ['Green tea: ~175°F', 'Pour-over: ~200°F', 'Gooseneck spout'],
                                'reveal_at': ['green', 'coffee', 'gooseneck']}],
            'hashtags': ['kitchengadgets', 'tea', 'giftideas'],
            'tags': ['electric kettle gift', 'best electric kettle', 'gooseneck kettle'],
            'question': 'Tea, pour-over, or just instant noodles?',
            'affiliate': {   'product_name': 'variable temperature electric kettle',
                             'search_term': 'variable temperature gooseneck electric kettle'}},
    {   'slug': 'kitchen_scale_baking',
            'series': 'Kitchen tech, decoded',
            'format': 'under_budget',
            'hook_pattern': 'price_vs',
            'title': '$15 kitchen scale vs measuring cups: why the same cookies come out different',
            'hook_text': '$15 scale vs measuring cups',
            'hook_emph': '$15',
            'script': 'A fifteen-dollar kitchen scale fixes more baking problems than a new mixer. One cup of flour '
                      'should weigh about a hundred twenty grams, but scoop it straight from the bag and you can '
                      "pack in a quarter more. That's why the same recipe comes out dry one week and fine the next. "
                      'A scale removes the guesswork, and the tare button zeroes out the bowl, so everything goes '
                      'into one bowl with fewer dishes. Look for one that reads in one-gram steps and holds at least '
                      "five kilograms. It's also a good stocking stuffer for anyone who bakes, because",
            'footage_queries': [   'kitchen scale weighing flour',
                                   'measuring cup flour',
                                   'baking cookies',
                                   'mixing bowl baking',
                                   'cookies on baking tray',
                                   'christmas stocking'],
            'captions': [{'text': 'Tare = zero out the bowl', 'at': 'tare'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'scoop',
                                'left': ['Spooned cup', 'about 120 g'],
                                'right': ['Scooped cup', 'up to ~150 g'],
                                'dur': 4.2},
                            {   'type': 'checklist',
                                'at': 'look',
                                'title': 'Check the scale',
                                'items': ['1 g steps', '5 kg capacity'],
                                'reveal_at': ['onegram', 'kilograms']}],
            'hashtags': ['baking', 'kitchengadgets', 'giftideas'],
            'tags': ['kitchen scale', 'baking gifts', 'stocking stuffers for bakers'],
            'question': 'Do you measure flour by the cup or by weight?',
            'affiliate': {'product_name': 'digital kitchen scale', 'search_term': 'digital kitchen scale grams'}},
    {   'slug': 'tech_gifts_under_50',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'giftbudget', 'part': 1},
            'title': "Tech gifts under $50: three that don't end up in a drawer",
            'hook_text': '3 tech gifts under $50',
            'hook_emph': '$50',
            'script': 'Tech gifts under fifty dollars that actually get used each come with one check. A ten '
                      'thousand milliamp hour power bank: make sure it says USB-C P D and at least twenty watts, or '
                      'it charges slowly. A four K streaming stick: check that their TV has a free HDMI port, and '
                      "that they don't already love their smart TV's apps. A tenkeyless mechanical keyboard, like "
                      "the Redragon K552: ask whether they ever use a number pad, because this one doesn't have one. "
                      'A novelty gadget gets used once. These get used every day. So skip the gimmick aisle, because',
            'footage_queries': [   'power bank charging phone',
                                   'streaming device tv remote',
                                   'mechanical keyboard typing closeup',
                                   'wrapped christmas gifts',
                                   'person unwrapping gift',
                                   'usb c cable plugged in'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'power',
                                'title': 'Under $50',
                                'items': ['Power bank: USB-C PD', '4K stick: free HDMI', 'Keyboard: no numpad'],
                                'reveal_at': ['power', 'streaming', 'tenkeyless'],
                                'hold': 1.4},
                            {   'type': 'versus',
                                'at': 'novelty',
                                'left': ['Novelty gadget', 'used once'],
                                'right': ['These three', 'used daily'],
                                'winner': 'right',
                                'reveal_at': ['novelty', 'these']}],
            'hashtags': ['giftideas', 'techgifts', 'techtips'],
            'tags': ['tech gifts under 50', 'gift ideas under 50', 'cheap tech gifts'],
            'question': "What's your gift budget per person this year?",
            'affiliate': {   'product_name': 'USB-C power bank with PD fast charging',
                             'search_term': 'portable charger power bank'}},
    {   'slug': 'tech_gifts_under_100',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'giftbudget', 'part': 2},
            'title': 'Tech gifts under $100: three worth the step up',
            'hook_text': '3 tech gifts under $100',
            'hook_emph': '$100',
            'script': 'Tech gifts under a hundred dollars are where you get real upgrades, but each one has a catch '
                      'to check. Noise-cancelling earbuds: look for hybrid A N C and several ear-tip sizes, since '
                      'the seal does most of the work. An instant photo printer like the Kodak Step: Zink paper '
                      'needs no ink, but paper is the ongoing cost, so add a refill pack. A Qi2 magnetic charging '
                      'stand: it fits recent iPhones and the Pixel 10, but most other Android phones need a magnetic '
                      "case. If you don't know their phone, earbuds are the safest bet. So set the budget first, "
                      'because',
            'footage_queries': [   'wireless earbuds case',
                                   'person wearing earbuds commute',
                                   'instant photo printing',
                                   'printed photos on table',
                                   'wireless charger phone',
                                   'wrapped christmas gifts'],
            'captions': [{'text': "Don't know their phone? Earbuds", 'at': 'safest'}],
            'graphics': [   {   'type': 'checklist',
                                'at': 'hybrid',
                                'title': 'Under $100',
                                'items': ['Earbuds: hybrid ANC', 'Printer: buy refills', 'Qi2 stand: check phone'],
                                'reveal_at': ['hybrid', 'zink', 'magnetic'],
                                'hold': 1.4}],
            'hashtags': ['giftideas', 'techgifts', 'techtips'],
            'tags': ['tech gifts under 100', 'best gifts under 100', 'gift ideas 2026'],
            'question': 'Earbuds, printer or charger: which would they use most?',
            'affiliate': {   'product_name': 'noise cancelling wireless earbuds',
                             'search_term': 'noise cancelling earbuds'}},
    {   'slug': 'coffee_maker_brew_temp',
            'series': 'Kitchen tech, decoded',
            'format': 'comparison',
            'hook_pattern': 'price_vs',
            'title': '$25 vs $150 coffee maker: the difference is water temperature',
            'hook_text': '$25 vs $150 coffee maker',
            'hook_emph': '$25',
            'script': 'A twenty-five-dollar coffee maker and a hundred-fifty-dollar one mostly differ in water '
                      'temperature, not features. Coffee extracts best between about a hundred ninety-five and two '
                      'hundred five degrees. Many cheap drip machines never get the water that hot, so the coffee '
                      'tastes flat and sour, even with good beans. The Specialty Coffee Association certifies home '
                      'brewers that hit that range and finish a full pot in the right time, so look for its '
                      'certified mark on the box or the listing. Timers, apps and fancy carafes are extras. So check '
                      'for that mark before you pay for an app, because',
            'footage_queries': [   'coffee maker brewing',
                                   'pouring coffee into mug',
                                   'coffee beans closeup',
                                   'drip coffee pot',
                                   'kitchen counter morning',
                                   'coffee cup steam'],
            'captions': [{'text': 'Look for the SCA certified mark', 'at': 'mark'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'cheap',
                                'left': ['Cheap drip', 'often too cool'],
                                'right': ['SCA certified', '195-205°F'],
                                'winner': 'right',
                                'reveal_at': ['cheap', 'certifies'],
                                'hold': 1.2},
                            {   'type': 'checklist',
                                'at': 'timers',
                                'title': 'Extras, not taste',
                                'style': 'avoid',
                                'items': ['Timers', 'Apps'],
                                'reveal_at': ['timers', 'apps']}],
            'hashtags': ['coffee', 'kitchengadgets', 'techtips'],
            'tags': ['best drip coffee maker', 'sca certified coffee maker', 'cheap vs expensive coffee maker'],
            'question': 'Drip, pod, or French press at your place?'},
    {   'slug': 'projector_gift_of_week',
            'series': 'Gift of the week',
            'format': 'gift_pick',
            'hook_pattern': 'one_spec',
            'title': 'Mini projector gift: check for a real Netflix app before you buy',
            'hook_text': 'Projector gift? Check Netflix',
            'hook_emph': 'Netflix',
            'script': "A mini projector is a great gift for kids' movie nights, a dorm room or the backyard, but "
                      'check one thing first: does it run Netflix natively? Many cheap projectors use a generic '
                      "Android system, and Netflix often won't install, or only plays through screen mirroring. Look "
                      "for Google TV or Fire TV built in, or plan to add a streaming stick and make sure there's an "
                      'HDMI port. Then check the two specs that matter: native full HD, not just four K supported, '
                      'and two to three hundred ANSI lumens for a dark room. Get those right, and',
            'footage_queries': [   'movie night projector screen',
                                   'home projector on table',
                                   'family watching movie at home',
                                   'projector light beam',
                                   'streaming device tv remote',
                                   'dorm room'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'generic',
                                'left': ['Generic', 'Netflix may fail'],
                                'right': ['Google TV', 'or Fire TV built in'],
                                'winner': 'right',
                                'reveal_at': ['generic', 'google'],
                                'hold': 1.6},
                            {   'type': 'checklist',
                                'at': 'specs',
                                'title': 'Then check',
                                'items': ['Native full HD', '200-300 ANSI lumens'],
                                'reveal_at': ['native', 'ansi']}],
            'hashtags': ['projector', 'giftideas', 'movienight'],
            'tags': ['projector gift', 'best mini projector', 'projector with netflix'],
            'question': 'Would you watch movies on a wall instead of a TV?',
            'affiliate': {   'product_name': '1080p mini projector with Google TV',
                             'search_term': '1080p mini projector google tv netflix'}},
    {   'slug': 'monitor_1080_vs_1440',
            'series': 'Before you buy',
            'format': 'comparison',
            'hook_pattern': 'price_vs',
            'title': '$120 vs $250 monitor: why 1080p looks soft at 27 inches',
            'hook_text': '$120 vs $250 monitor',
            'hook_emph': '$120',
            'script': 'A hundred-twenty-dollar full HD monitor looks sharp at twenty-four inches and soft at '
                      "twenty-seven. It's the same number of pixels stretched across a bigger screen: about "
                      'ninety-two pixels per inch at twenty-four inches, but only eighty-two at twenty-seven. Text '
                      'looks fuzzy, and up close you can see the grid. A Quad HD panel at twenty-seven inches packs '
                      "about a hundred nine pixels per inch, which is why it's the sweet spot for work and gaming, "
                      'often for around a hundred dollars more. So get full HD at twenty-four inches, or Quad HD at '
                      'twenty-seven, and match the resolution to the size, because',
            'footage_queries': [   'computer monitor on desk',
                                   'home office desk setup',
                                   'typing on keyboard monitor',
                                   'gaming setup monitor',
                                   'spreadsheet on computer screen',
                                   'person working at desk'],
            'captions': [{'text': '24in full HD, 27in Quad HD', 'at': 'get'}],
            'graphics': [   {   'type': 'specs',
                                'at': 'stretched',
                                'title': 'Pixels per inch',
                                'rows': [['24 in full HD', '92'], ['27 in full HD', '82'], ['27 in Quad HD', '109']],
                                'highlight': 3,
                                'reveal_at': ['ninetytwo', 'eightytwo', 'quad'],
                                'source': 'source: screen size + resolution math'}],
            'hashtags': ['desksetup', 'monitor', 'techtips'],
            'tags': ['1080p vs 1440p', 'best 27 inch monitor', 'budget monitor'],
            'question': 'What size monitor is on your desk?',
            'affiliate': {'product_name': '27 inch 1440p monitor', 'search_term': '27 inch 1440p monitor'}},
    {
            "slug": "delivery_text_scam",
            "series": "Security in 30 seconds",
            "format": "red_flag",
            "hook_pattern": "one_spec",
            "title": "That 'package couldn't be delivered' text is a holiday scam",
            "hook_text": "USPS doesn't text you links",
            "hook_emph": "links",
            "script": (
                "Real delivery companies don't text you a link to pay a redelivery fee. That text is one of the most "
                "common holiday scams. It claims USPS, FedEx or UPS missed your package and asks you to confirm your "
                "address or pay a small fee. The link leads to a copycat site that steals your card number. USPS says "
                "it doesn't text links unless you asked for tracking. To check a real package, open the carrier's app "
                "with the store's tracking number. Then forward the text to seven, seven, two, six, because"
            ),
            "footage_queries": ["package on doorstep", "phone text message notification", "delivery truck",
                                "entering credit card online", "typing on smartphone", "delivery man with box"],
            "captions": [{"text": "Forward scam texts to 7726", "at": "forward"}],
            "graphics": [
                {"type": "checklist", "at": "confirm", "title": "Red flags", "style": "avoid",
                 "items": ["Confirm your address", "Pay a small fee"], "reveal_at": ["confirm", "fee"], "hold": 1.6},
                {"type": "steps", "at": "check", "title": "Check it safely",
                 "items": ["Open the carrier's app", "Use the store's tracking #"], "reveal_at": ["app", "tracking"]},
            ],
            "hashtags": ["scam", "cybersecurity", "techtips"],
            "tags": ["usps text scam", "package delivery scam", "smishing"],
            "question": "Have you gotten one of these texts yet?",
        },
    {
            "slug": "power_bank_plane_rule",
            "series": "Charging, decoded",
            "format": "before_you_buy",
            "hook_pattern": "one_spec",
            "title": "Flying for the holidays? The power bank limit is in watt hours",
            "hook_text": "Power bank? Carry-on only",
            "hook_emph": "Carry-on",
            "script": (
                "A power bank in your checked bag can get pulled at the airport, because spare lithium batteries have "
                "to fly in the cabin. The limit that matters is a hundred watt hours, not milliamp hours. To convert, "
                "multiply the milliamp hours by three point seven and divide by a thousand. A twenty thousand milliamp "
                "hour bank is about seventy-four watt hours, so it's fine. Around twenty-seven thousand, you hit the "
                "limit, and bigger ones need airline approval. Some airlines now ban using power banks during the "
                "flight, so check before you board, and pack it in your carry-on, because"
            ),
            "footage_queries": ["charging phone with power bank", "airport security line", "suitcase packing",
                                "airplane cabin passengers", "airplane overhead bin", "phone charging on airplane"],
            "captions": [{"text": "mAh x 3.7 / 1,000 = Wh", "at": "multiply"}],
            "graphics": [
                {"type": "specs", "at": "about", "title": "Carry-on limit: 100 Wh",
                 "rows": [["20,000 mAh", "~74 Wh"], ["27,000 mAh", "~100 Wh"]],
                 "highlight": 1, "source": "source: FAA lithium battery rules", "dur": 4.6},
                {"type": "checklist", "at": "airlines", "title": "Before you fly",
                 "items": ["Carry-on, never checked", "Check the airline's rules"], "reveal_at": ["airlines", "pack"]},
            ],
            "hashtags": ["travel", "powerbank", "techtips"],
            "tags": ["power bank on plane", "tsa power bank rules", "100wh power bank"],
            "question": "How big is the power bank in your bag?",
        },
    {   'slug': 'hand_vs_stand_mixer_gift',
            'series': 'Kitchen tech, decoded',
            'format': 'comparison',
            'hook_pattern': 'price_vs',
            'title': "$40 hand mixer vs $400 stand mixer: which gift they'll actually use",
            'hook_text': '$40 vs $400 mixer',
            'hook_emph': '$400',
            'script': 'A forty-dollar hand mixer handles most of what people bake. Cookie dough, whipped cream, cake '
                      'batter and mashed potatoes are all quick jobs for a five-speed hand mixer, and it fits in a '
                      'drawer. A stand mixer, often four hundred dollars or more for a KitchenAid Artisan, earns its '
                      "price with heavy bread dough, double batches and long mixing you don't want to hold. It also "
                      'weighs over twenty pounds, so it needs a permanent spot on the counter. So ask one question: '
                      'do they bake bread or big batches most weeks? If not, give the hand mixer, because',
            'footage_queries': [   'mixing batter in bowl',
                                   'cookie dough baking',
                                   'whipped cream',
                                   'cake batter',
                                   'stand mixer kitchen',
                                   'kneading bread dough',
                                   'wrapped christmas gifts'],
            'captions': [{'text': 'Bread every week? Stand mixer', 'at': 'question'}],
            'graphics': [   {   'type': 'checklist',
                                'at': 'cookie',
                                'title': 'A hand mixer handles',
                                'items': ['Cookie dough', 'Whipped cream', 'Cake batter'],
                                'reveal_at': ['cookie', 'whipped', 'cake']},
                            {   'type': 'versus',
                                'at': 'stand',
                                'left': ['Hand mixer', '~$40, fits a drawer'],
                                'right': ['Stand mixer', '~$400, 20+ lb'],
                                'dur': 4.0}],
            'hashtags': ['kitchengadgets', 'giftideas', 'baking'],
            'tags': ['hand mixer vs stand mixer', 'kitchenaid stand mixer gift', 'kitchen gifts', 'gifts for bakers'],
            'question': 'Hand mixer or stand mixer in your kitchen?',
            'affiliate': {'product_name': '5-speed hand mixer', 'search_term': 'kitchenaid 5 speed hand mixer'}},
    {
            "slug": "tv_motion_rate_trap",
            "series": "Before you buy",
            "format": "before_you_buy",
            "hook_pattern": "one_spec",
            "title": "Buying a TV for Black Friday? 'Motion Rate 240' isn't 240Hz",
            "hook_text": "Motion Rate 240 isn't 240Hz",
            "hook_emph": "240",
            "script": (
                "That Motion Rate two hundred forty on a TV box usually isn't the screen's real refresh rate. Brands use names "
                "like Motion Rate, TruMotion or Motionflow for a processed figure that's often double the panel's "
                "native rate. A Motion Rate two hundred forty TV is very often a native one hundred twenty hertz panel, and Motion Rate "
                "one hundred twenty is often native sixty. That's fine for movies and regular TV. Native one hundred twenty matters for sports and for gaming on a "
                "PlayStation five or Xbox Series X. So search the model number plus native refresh rate before you "
                "buy, because"
            ),
            "footage_queries": ["television living room", "tv store display", "watching football on tv",
                                "playing video games console", "tv remote closeup", "electronics store shopping"],
            "captions": [{"text": "Search: model + native refresh rate", "at": "search"}],
            "graphics": [
                {"type": "versus", "at": "processed", "left": ["On the box", "Motion Rate 240"],
                 "right": ["Real panel", "often 120Hz"], "winner": "right", "dur": 4.6},
                {"type": "checklist", "at": "matters", "title": "Native 120Hz helps",
                 "items": ["Sports", "PS5 / Xbox Series X"], "reveal_at": ["sports", "gaming"]},
            ],
            "hashtags": ["tv", "blackfriday", "techtips"],
            "tags": ["black friday tv", "120hz vs 60hz tv", "motion rate 240"],
            "question": "What refresh rate is your TV, really?",
        },
    {   'slug': 'dual_basket_air_fryer',
            'series': 'Kitchen tech, decoded',
            'format': 'before_you_buy',
            'hook_pattern': 'one_spec',
            'title': 'Dual basket air fryer: 8 quarts is really two 4-quart baskets',
            'hook_text': '8 quarts? Check each basket',
            'hook_emph': 'each basket',
            'script': "A dual basket air fryer marked eight quarts is really two four-quart baskets. That's great "
                      'when dinner has two parts. You can run chicken in one and fries in the other, and on models '
                      'like the Ninja DualZone, a sync button makes both finish at the same time. But a big roast or '
                      'a family batch of wings has to fit in one four-quart basket, and food only crisps in a single '
                      'layer. So for two-part meals, get dual baskets. For one big dish, a single basket of six '
                      'quarts or more holds more. Check the size of each basket, because',
            'footage_queries': [   'air fryer cooking',
                                   'chicken wings',
                                   'french fries',
                                   'family dinner table',
                                   'roast chicken',
                                   'kitchen countertop appliances'],
            'captions': [{'text': 'Sync = both finish together', 'at': 'sync'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'dinner',
                                'left': ['The label', '8 quarts'],
                                'right': ['Each basket', '4 quarts'],
                                'winner': 'right'},
                            {   'type': 'checklist',
                                'at': 'meals',
                                'title': 'Which one?',
                                'items': ['Two-part meals: dual', 'One big dish: single 6 qt+'],
                                'reveal_at': ['meals', 'dish']}],
            'hashtags': ['airfryer', 'kitchengadgets', 'techtips'],
            'tags': ['dual basket air fryer', 'ninja dual zone air fryer', 'best air fryer for family'],
            'question': 'What would you cook in two baskets at once?',
            'affiliate': {'product_name': '8-quart dual-basket air fryer', 'search_term': 'ninja dualzone air fryer'}},
    {   'slug': 'black_friday_price_history',
            'series': 'Before you buy',
            'format': 'before_you_buy',
            'hook_pattern': 'dont_until',
            'title': "Black Friday 'was' prices: check the price history first",
            'hook_text': "Don't trust the 'was' price",
            'hook_emph': "'was'",
            'script': "Don't trust a Black Friday was price until you check the price history. Retailers can show a "
                      'high reference price the product rarely sold at, so forty percent off might just be the '
                      'normal price. Free tools fix that in seconds. For Amazon, paste the product link into Camel '
                      "Camel Camel, or install the Keepa extension, and you'll see a chart of past prices. Google "
                      'Shopping shows price history on many products too. A real deal sits at or near the lowest '
                      "point on that chart. If last month's price was the same, it isn't a deal. So before you check "
                      'out,',
            'footage_queries': [   'online shopping laptop',
                                   'black friday shopping',
                                   'price tag closeup',
                                   'shopping cart online',
                                   'person shopping on phone',
                                   'shopping bags store'],
            'captions': [],
            'graphics': [   {   'type': 'steps',
                                'at': 'amazon',
                                'title': 'Check the history',
                                'items': ['CamelCamelCamel', 'Keepa extension', 'Google Shopping'],
                                'reveal_at': ['camel', 'keepa', 'google'],
                                'hold': 1.0},
                            {   'type': 'versus',
                                'at': 'real',
                                'left': ['Real deal', 'near the low'],
                                'right': ['Not a deal', 'same as last month'],
                                'winner': 'left',
                                'reveal_at': ['real', 'month']}],
            'hashtags': ['blackfriday', 'shoppingtips', 'techtips'],
            'tags': ['black friday deals', 'price history checker', 'camelcamelcamel'],
            'question': 'What are you waiting for Black Friday to buy?'},
    {   'slug': 'turkey_probe_thermometer',
            'series': 'Kitchen tech, decoded',
            'format': 'comparison',
            'hook_pattern': 'one_spec',
            'title': 'Meat thermometer for turkey: why a leave-in probe beats instant-read',
            'hook_text': 'Turkey? Use a leave-in probe',
            'hook_emph': 'leave-in',
            'script': 'A meat thermometer for turkey works best when it stays in the bird. An instant-read '
                      'thermometer checks in a few seconds, but every check means opening the oven and letting the '
                      "heat out. A leave-in probe stays in the thickest part the whole time and alerts you when it's "
                      'close. The USDA says turkey is safe at a hundred sixty-five degrees, checked in the breast, '
                      'the innermost thigh and the wing. Then let it rest about twenty minutes before carving. '
                      'Wireless probes are handy, but a wired probe with a display costs less and works the same. So '
                      'this Thanksgiving, remember that',
            'footage_queries': ['roasted chicken in oven', 'oven door opening', 'roast meat on cutting board', 'carving roast meat', 'kitchen oven cooking', 'family dinner table'],
            'captions': [{'text': 'Rest ~20 min before carving', 'at': 'rest'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'seconds',
                                'left': ['Instant', 'oven opens'],
                                'right': ['Leave-in probe', 'stays in'],
                                'winner': 'right',
                                'reveal_at': ['seconds', 'probe']},
                            {   'type': 'specs',
                                'at': 'safe',
                                'title': 'Turkey is done at',
                                'rows': [['Breast', '165°F'], ['Thigh', '165°F'], ['Wing', '165°F']],
                                'reveal_at': ['breast', 'thigh', 'wing'],
                                'source': 'source: USDA FSIS'}],
            'hashtags': ['thanksgiving', 'kitchengadgets', 'cookingtips'],
            'tags': ['meat thermometer for turkey', 'turkey temperature', 'leave in meat thermometer'],
            'question': "Who's cooking the turkey at your place this year?",
            'affiliate': {   'product_name': 'leave-in probe meat thermometer',
                             'search_term': 'leave in probe meat thermometer'}},
    {   'slug': 'travel_65w_charger',
            'series': 'Charging, decoded',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'title': 'One 65W USB-C charger can replace three bricks: check your laptop first',
            'hook_text': 'One 65W charger for all',
            'hook_emph': '65W',
            'script': 'One sixty-five-watt USB-C charger can replace your laptop brick, phone charger and tablet '
                      'charger for holiday travel. Newer GaN chargers are about the size of a phone charger from a '
                      'few years ago. Two checks first. Your laptop has to charge over USB-C. Round barrel plugs '
                      "won't work. And look at the wattage printed on its original charger: most thin laptops need "
                      'forty-five to sixty-five watts. When both ports are in use, the power splits, often '
                      "forty-five for the laptop and twenty for the phone. That's plenty overnight. So before you "
                      'pack a tangle of bricks, remember that',
            'footage_queries': [   'laptop charging',
                                   'packing suitcase travel',
                                   'phone charging',
                                   'usb c port laptop',
                                   'airport travel',
                                   'hotel room desk'],
            'captions': [{'text': 'Both ports: often 45W + 20W', 'at': 'splits'}],
            'graphics': [   {   'type': 'checklist',
                                'at': 'checks',
                                'title': 'Check first',
                                'items': ['Laptop charges by USB-C', 'Its brick: 45-65W'],
                                'reveal_at': ['laptop', 'wattage'],
                                'hold': 1.4}],
            'hashtags': ['travel', 'charger', 'techtips'],
            'tags': ['65w usb c charger', 'travel charger', 'laptop usb c charger'],
            'question': 'How many chargers are in your bag right now?',
            'affiliate': {   'product_name': '65W 2-port USB-C GaN charger',
                             'search_term': '65W USB C GaN charger 2 port'}},
    {   'slug': 'coffee_maker_smart_plug',
            'series': 'Kitchen tech, decoded',
            'format': 'before_you_buy',
            'hook_pattern': 'one_spec',
            'title': 'A $10 smart plug can start your coffee, but only with this kind of switch',
            'hook_text': '$10 smart plug coffee check',
            'hook_emph': '$10',
            'script': 'A ten-dollar smart plug can start your coffee before your alarm goes off, but only if the '
                      'coffee maker has the right kind of switch. Look for a physical switch that stays on when you '
                      'unplug the machine and plug it back in. Many newer machines use a soft-touch button that '
                      "resets to off when power returns, and a smart plug can't press that. Most smart plugs are "
                      'rated fifteen amps, which covers a typical coffee maker, and many only connect to two point '
                      'four gigahertz Wi-Fi. Test it once: unplug, plug back in, and see if it brews. If it does, '
                      'then',
            'footage_queries': [   'coffee maker brewing',
                                   'smart plug',
                                   'alarm clock morning',
                                   'pouring coffee into mug',
                                   'phone app smart home',
                                   'kitchen counter morning'],
            'captions': [{'text': 'Most need 2.4 GHz Wi-Fi', 'at': 'gigahertz'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'physical',
                                'left': ['Toggle switch', 'stays on: works'],
                                'right': ['Push button', 'resets to off'],
                                'winner': 'left',
                                'reveal_at': ['physical', 'soft'],
                                'hold': 1.4},
                            {   'type': 'steps',
                                'at': 'test',
                                'items': ['Unplug, plug back in', 'Does it brew?'],
                                'reveal_at': ['unplug', 'brews']}],
            'hashtags': ['smarthome', 'coffee', 'techtips'],
            'tags': ['smart plug coffee maker', 'smart home ideas', 'automatic coffee maker'],
            'question': 'Would you trust a timer with your morning coffee?'},
    {   'slug': 'black_friday_what_to_buy',
            'series': 'Before you buy',
            'format': 'comparison',
            'hook_pattern': 'price_vs',
            'title': "Black Friday: what's usually worth buying, and what to wait on",
            'hook_text': 'Black Friday: buy or wait?',
            'hook_emph': 'buy',
            'script': 'Black Friday deals are usually real on four kinds of tech: TVs, earbuds, e-readers, and '
                      "Amazon's own devices like Echo speakers and Fire TV sticks. Those often hit their lowest "
                      "prices of the year that week. Chargers, cables and storage drives drop too, and they're easy "
                      'wins. Brand-new flagship phones are the exception. Most of their deals depend on a carrier '
                      'plan, a new line or a trade-in, so read the fine print before you call it a discount. The '
                      'same goes for anything released in the last month or two. So make two lists before the sale '
                      'starts, because',
            'footage_queries': [   'black friday shopping',
                                   'television living room',
                                   'wireless earbuds case',
                                   'reading e-reader',
                                   'smart speaker closeup',
                                   'smartphone store display'],
            'captions': [{'text': 'Phone deals: read the fine print', 'at': 'fine'}],
            'graphics': [   {   'type': 'checklist',
                                'at': 'tvs',
                                'title': 'Usually worth it',
                                'items': ['TVs', 'Earbuds', 'E-readers', 'Amazon devices'],
                                'reveal_at': ['tvs', 'earbuds', 'ereaders', 'amazons'],
                                'hold': 1.2},
                            {   'type': 'checklist',
                                'at': 'flagship',
                                'title': 'Usually wait',
                                'style': 'avoid',
                                'items': ['New flagship phones', 'Just-released gadgets'],
                                'reveal_at': ['flagship', 'released']}],
            'hashtags': ['blackfriday', 'techdeals', 'techtips'],
            'tags': ['black friday tech deals', 'what to buy on black friday', 'black friday 2026'],
            'question': 'TV, earbuds or something else on your list?'},
    {   'slug': 'bluetooth_speaker_gift_of_week',
            'series': 'Gift of the week',
            'format': 'gift_pick',
            'hook_pattern': 'one_spec',
            'title': 'Bluetooth speaker gift: check for IP67 before you buy',
            'hook_text': 'Speaker gift? Check IP67',
            'hook_emph': 'IP67',
            'script': "A Bluetooth speaker gift is only as good as the places it survives. That's what the I P "
                      'rating tells you. I P sixty-seven means dust-tight and able to sit in about a meter of water '
                      'for thirty minutes, so the beach, the shower and a spilled drink are covered. I P X four only '
                      'covers splashes. Small clip-on speakers like the JBL Clip 5 are rated I P sixty-seven and '
                      'hang off a bag, which suits teens, hikers and anyone who showers with music. The one thing to '
                      'check before buying is battery life on the spec sheet. Look for ten hours or more, because',
            'footage_queries': [   'bluetooth speaker',
                                   'friends at the beach',
                                   'shower water running',
                                   'hiking backpack trail',
                                   'teenager listening to music',
                                   'wrapped christmas gifts'],
            'captions': [{'text': 'Who: teens, hikers, shower singers', 'at': 'teens'}],
            'graphics': [   {   'type': 'specs',
                                'at': 'rating',
                                'title': 'Water ratings',
                                'rows': [['IP67', '1 m for 30 min'], ['IPX4', 'splashes only']],
                                'reveal_at': ['meter', 'splashes'],
                                'source': 'source: IEC 60529'},
                            {   'type': 'checklist',
                                'at': 'battery',
                                'title': 'Before you buy',
                                'items': ['IP67 rating', '10+ hours battery'],
                                'reveal_at': ['battery', 'hours']}],
            'hashtags': ['giftideas', 'bluetoothspeaker', 'techgifts'],
            'tags': ['bluetooth speaker gift', 'waterproof bluetooth speaker', 'gifts for teens'],
            'question': 'Where would they use a speaker most?',
            'affiliate': {'product_name': 'IP67 clip-on Bluetooth speaker', 'search_term': 'jbl clip 5'}},
    {   'slug': 'black_friday_laptop_ram',
            'series': 'Before you buy',
            'affiliate': {'product_name': 'laptop RAM upgrade kit 16GB', 'search_term': 'Crucial 16GB laptop RAM'},
            'format': 'before_you_buy',
            'hook_pattern': 'dont_until',
            'title': "Don't buy a $400 Black Friday laptop until you check the RAM",
            'hook_text': '$400 laptop? Check the RAM',
            'hook_emph': 'RAM',
            'script': 'On a cheap Black Friday laptop, the RAM decides whether it still feels fast next year. Eight '
                      'gigabytes runs Windows 11, but with a browser full of tabs and a video call, it slows down '
                      'quickly. Sixteen is the comfortable floor now. Microsoft requires it for Copilot Plus PCs, '
                      'and every new MacBook Air starts there. Check one more thing: many budget laptops solder the '
                      "RAM to the board, so you can't add more later. Storage matters too, so look for an SSD of at "
                      'least two hundred fifty-six gigabytes. A doorbuster with only eight is rarely the deal '
                      'it looks like. So before you check out, remember that',
            'footage_queries': ['laptop keyboard typing closeup', 'laptop screen closeup', 'video call on laptop', 'computer memory ram', 'person using laptop at home', 'online shopping laptop'],
            'captions': [],
            'graphics': [   {   'type': 'specs',
                                'at': 'tabs',
                                'title': 'Laptop RAM',
                                'rows': [['8 GB', 'slows with tabs'], ['16 GB', 'comfortable floor']],
                                'reveal_at': ['tabs', 'sixteen'],
                                'source': 'Copilot+ PC minimum: 16 GB (Microsoft)'},
                            {   'type': 'checklist',
                                'at': 'solder',
                                'title': 'Before checkout',
                                'items': ['16 GB RAM', 'Soldered? No upgrades', '256 GB+ SSD'],
                                'reveal_at': ['solder', 'later', 'storage']}],
            'hashtags': ['blackfriday', 'laptop', 'techtips'],
            'tags': ['black friday laptop', '8gb vs 16gb ram', 'best cheap laptop'],
            'question': 'How much RAM does your laptop have?'},
    {   'slug': 'espresso_machine_grinder',
            'series': 'Kitchen tech, decoded',
            'affiliate': {'product_name': 'espresso burr grinder', 'search_term': 'Baratza Encore ESP espresso grinder'},
            'format': 'before_you_buy',
            'hook_pattern': 'one_spec',
            'title': 'Espresso machine gift? The grinder matters more than the machine',
            'hook_text': 'Espresso gift? Grinder first',
            'hook_emph': 'grinder',
            'script': 'Home espresso depends more on the grinder than the machine. Espresso needs coffee ground very '
                      'fine and very evenly, and most pre-ground bags are too coarse. Budget machines get around '
                      'that with a pressurized basket, which fakes the crema but caps how good the shot can get. To '
                      'use a regular basket, you need a burr grinder made for espresso, and those often start around '
                      "a hundred fifty dollars. So before you gift a machine, check what they'd grind with. If the "
                      'answer is nothing, a pod machine or a moka pot is the easier gift, because',
            'footage_queries': [   'espresso machine',
                                   'espresso shot pouring',
                                   'coffee grinder',
                                   'ground coffee closeup',
                                   'moka pot stove',
                                   'coffee capsule machine'],
            'captions': [{'text': 'Budget espresso grinders: ~$150+', 'at': 'grinder'}],
            'graphics': [   {   'type': 'versus',
                                'at': 'pressurized',
                                'left': ['Easy basket', 'capped shots'],
                                'right': ['Regular basket', 'needs a fine grinder'],
                                'reveal_at': ['pressurized', 'regular']},
                            {   'type': 'checklist',
                                'at': 'nothing',
                                'title': 'No grinder? Give',
                                'items': ['A pod machine', 'A moka pot'],
                                'reveal_at': ['pod', 'moka']}],
            'hashtags': ['coffee', 'espresso', 'giftideas'],
            'tags': ['espresso machine gift', 'best espresso machine for beginners', 'espresso grinder'],
            'question': 'Pods, moka pot or espresso at your place?'},
    {   'slug': 'last_year_earbuds_black_friday',
            'series': 'Before you buy',
            'format': 'comparison',
            'hook_pattern': 'price_vs',
            'title': "Black Friday earbuds: last year's model is often the better buy",
            'hook_text': "Last year's earbuds: the deal",
            'hook_emph': "Last year's",
            'script': "On Black Friday, last year's flagship earbuds are often a better buy than this year's. When a "
                      'new model launches, the old one usually gets the deepest discounts, while the new one sees '
                      'small ones. The noise cancelling is often close. What the newer pair usually adds is a little '
                      'more playtime, a newer chip or a health sensor. So compare the two on three things: noise '
                      'cancelling reviews, battery hours and whether the case charges over USB-C. If the older pair '
                      'matches on all three, the savings are real. Also check that it still gets firmware updates, '
                      'because',
            'footage_queries': [   'wireless earbuds case',
                                   'person wearing earbuds',
                                   'online shopping laptop',
                                   'earbuds charging case',
                                   'commuter wearing earbuds',
                                   'black friday shopping'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'launches',
                                'left': ['New model', 'small discounts'],
                                'right': ["Last year's", 'deepest discounts'],
                                'winner': 'right'},
                            {   'type': 'checklist',
                                'at': 'compare',
                                'title': 'Compare on 3 things',
                                'items': ['ANC reviews', 'Battery hours', 'USB-C case'],
                                'reveal_at': ['reviews', 'battery', 'case']}],
            'hashtags': ['blackfriday', 'earbuds', 'techtips'],
            'tags': ['black friday earbuds', 'best earbuds deal', 'airpods pro black friday'],
            'question': "Would you buy last year's model to save money?"},
    {   'slug': 'robot_vacuum_lidar',
            'series': 'Before you buy',
            'format': 'before_you_buy',
            'hook_pattern': 'one_spec',
            'title': 'Robot vacuum on sale? Check for lidar before you buy',
            'hook_text': 'Robot vacuum? Check for lidar',
            'hook_emph': 'lidar',
            'script': 'The spec that decides how well a robot vacuum cleans is how it navigates. The cheapest models '
                      'bump around at random, so they miss spots and take far longer. Models with lidar, the small '
                      'spinning turret on top, map each room, clean in neat rows and let you block off areas in the '
                      'app. Lidar models now often sell for under two hundred fifty dollars on sale, not far from '
                      'bump-and-go ones. Check two more things: whether it saves maps for more than one floor, and '
                      'whether the dustbin needs emptying after every run. So when the sale prices drop, remember '
                      'that',
            'footage_queries': [   'robot vacuum cleaner',
                                   'robot vacuum living room',
                                   'clean living room floor',
                                   'phone app smart home',
                                   'robot vacuum on carpet',
                                   'robot vacuum cleaning floor'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'random',
                                'left': ['Random bump', 'misses spots'],
                                'right': ['Lidar', 'maps rooms, neat rows'],
                                'winner': 'right',
                                'reveal_at': ['random', 'lidar']},
                            {   'type': 'checklist',
                                'at': 'floor',
                                'title': 'Also check',
                                'items': ['Maps for each floor', 'Bin emptying'],
                                'reveal_at': ['floor', 'dustbin']}],
            'hashtags': ['robotvacuum', 'smarthome', 'blackfriday'],
            'tags': ['robot vacuum black friday', 'lidar robot vacuum', 'best budget robot vacuum'],
            'question': 'Would you trust a robot vacuum with your floors?',
            'affiliate': {'product_name': 'lidar robot vacuum', 'search_term': 'lidar robot vacuum'}},
    {   'slug': 'dad_3in1_charger_gift',
            'series': 'Before you buy',
            'format': 'before_you_buy',
            'hook_pattern': 'look_identical',
            'title': 'Gifts for dad: these 3-in-1 chargers look identical, only one charges his watch',
            'hook_text': '3-in-1? Check his watch',
            'hook_emph': 'his watch',
            'script': 'Two three-in-one charging stands can look identical, and only one will charge his watch. '
                      'An Apple Watch needs its own magnetic puck, so a stand with three flat Qi pads charges '
                      'the phone and earbuds, then leaves the watch dead. Galaxy and Pixel watches often need '
                      'their own chargers too. So check his phone and his watch first. For an iPhone and an '
                      'Apple Watch, look for a Qi2 stand with a built-in Apple Watch charger. For Android, many '
                      "stands are made for one brand's watch, so match the model. Get it right and it's the gift "
                      'he uses every night. Before you buy one, remember that',
            'footage_queries': [   'phone wireless charging',
                                   'apple watch on wrist',
                                   'nightstand phone charging',
                                   'wireless earbuds case',
                                   'man checking phone',
                                   'wrapped christmas gifts'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'puck',
                                'left': ['Watch puck', 'charges it'],
                                'right': ['Three flat Qi pads', 'watch stays dead'],
                                'winner': 'left',
                                'reveal_at': ['puck', 'pads']},
                            {   'type': 'checklist',
                                'at': 'iPhone',
                                'title': 'Match his gear',
                                'items': ['iPhone: Qi2 + watch puck', 'Android: match the watch'],
                                'reveal_at': ['iPhone', 'android']}],
            'hashtags': ['giftsfordad', 'giftideas', 'techgifts'],
            'tags': ['gifts for dad', '3 in 1 charging station', 'apple watch charger stand'],
            'question': 'Which phone and watch does he use?',
            'affiliate': {   'product_name': 'Qi2 3-in-1 charging stand with Apple Watch charger',
                             'search_term': 'qi2 3 in 1 charging station apple watch'}},
    {   'slug': 'bf_tv_model_number',
            'series': 'Before you buy',
            'format': 'before_you_buy',
            'hook_pattern': 'dont_until',
            'title': "Don't buy a Black Friday doorbuster TV until you check the model number",
            'hook_text': 'Doorbuster TV? Check the model',
            'hook_emph': 'model',
            'script': "A Black Friday doorbuster TV can carry a model number you won't find the rest of the "
                      'year. Manufacturers often make special versions for big sales, and some of them cut '
                      'corners: fewer HDMI ports, a sixty hertz panel instead of a hundred twenty, or a dimmer '
                      'backlight. The box looks the same and the price looks great. So copy the exact model '
                      'number, search it with the word review, and compare the spec sheet with the regular '
                      'version. If no reviews exist at all, that tells you something too. Before you grab the '
                      'cheapest TV in the ad, remember that',
            'footage_queries': [   'tv in living room',
                                   'tv store display',
                                   'black friday shopping',
                                   'tv remote closeup',
                                   'reading product label',
                                   'online shopping laptop'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'HDMI',
                                'title': 'Corners cut',
                                'style': 'avoid',
                                'items': ['Fewer HDMI ports', '60Hz, not 120Hz', 'Dimmer backlight'],
                                'reveal_at': ['HDMI', 'sixty', 'dimmer']},
                            {   'type': 'steps',
                                'at': 'copy',
                                'title': 'Check it',
                                'items': ['Copy model number', 'Search + review', 'Compare specs'],
                                'reveal_at': ['copy', 'search', 'compare']}],
            'hashtags': ['blackfriday', 'tv', 'techtips'],
            'tags': ['black friday tv deals', 'doorbuster tv', 'tv model number'],
            'question': 'Have you ever bought a doorbuster TV?'},
    {   'slug': 'gifts_for_him_under_50',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'forhim', 'part': 1},
            'title': "Gifts for him under $50: three he'll use before New Year's",
            'hook_text': 'Gifts for him under $50',
            'hook_emph': '$50',
            'script': 'Gifts for him under fifty dollars land best when they fix a problem he already has. A '
                      'cordless tire inflator: set the pressure, and it shuts off by itself when the tire gets '
                      'there, so he can skip the gas station air machine. A rechargeable headlamp that charges '
                      'over USB-C, for the garage, the grill, or a flat tire at night. And a magnetic phone '
                      'mount for the car, if his phone works with MagSafe or a magnetic case. Each one gets used '
                      "in the first week instead of saved for later. So when you're stuck on what to buy him,",
            'footage_queries': [   'car tire closeup',
                                   'inflating car tire',
                                   'person wearing headlamp',
                                   'man grilling at night',
                                   'phone car mount',
                                   'wrapped christmas gifts'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'inflator',
                                'title': 'Under $50, for him',
                                'items': ['Cordless tire inflator', 'USB-C headlamp', 'Magnetic car mount'],
                                'reveal_at': ['inflator', 'headlamp', 'magnetic'],
                                'hold': 1.6}],
            'hashtags': ['giftsforhim', 'giftideas', 'techgifts'],
            'tags': ['gifts for him under 50', 'gifts for men', 'gifts for boyfriend'],
            'question': "Who's the hardest guy on your list to shop for?",
            'affiliate': {'product_name': 'cordless tire inflator', 'search_term': 'cordless tire inflator'}},
    {   'slug': 'ps5_digital_or_disc',
            'series': 'Before you buy',
            'affiliate': {   'product_name': 'PS5 console with disc drive',
                             'search_term': 'PlayStation 5 console disc edition'},
            'format': 'before_you_buy',
            'hook_pattern': 'dont_until',
            'title': "Don't buy a Black Friday PS5 until you check digital or disc",
            'hook_text': 'PS5 gift? Disc or digital?',
            'hook_emph': 'Disc',
            'script': 'A PS5 on Black Friday comes in two versions that look almost the same. The Digital Edition '
                      'has no disc drive, so every game is a download from the PlayStation Store. That means no used '
                      'games, no borrowing from a friend, and no playing the discs they might already own. The '
                      'standard model has the drive built in. You can add a drive to the Digital Edition later, but '
                      "it's sold separately, so a cheaper digital bundle can end up costing more. If they already "
                      "buy every game digitally, save the money. If there's a shelf of discs, get the drive. So "
                      'before you wrap it, remember that',
            'footage_queries': [   'game controller closeup',
                                   'playing video games on couch',
                                   'video game console',
                                   'friends playing video games',
                                   'gift wrapping christmas present'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'used',
                                'title': 'Digital Edition',
                                'style': 'avoid',
                                'items': ['No used games', 'No borrowed discs', 'No discs they own'],
                                'reveal_at': ['used', 'borrowing', 'discs'],
                                'hold': 1},
                            {   'type': 'versus',
                                'at': 'standard',
                                'left': ['Standard', 'drive built in'],
                                'right': ['Digital + drive', 'sold separately'],
                                'reveal_at': ['standard', 'separately'],
                                'hold': 3}],
            'hashtags': ['blackfriday', 'ps5', 'gaming'],
            'tags': ['ps5 digital vs disc', 'black friday ps5', 'ps5 gift'],
            'question': 'Disc or digital at your place?'},
    {   'slug': 'gifts_for_him_under_100',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'forhim', 'part': 2},
            'title': "Gifts for him under $100: the upgrades he won't buy himself",
            'hook_text': 'Gifts for him under $100',
            'hook_emph': '$100',
            'script': 'Gifts for him under a hundred dollars should be the thing he keeps meaning to buy and '
                      'never does. A portable jump starter: a lithium pack about the size of a paperback that '
                      'can start a dead car without a second car, and it doubles as a phone charger. A wireless '
                      'meat thermometer, if he runs the grill: the probe stays in, and his phone shows the '
                      'temperature, so he stops opening the lid. Or noise-cancelling earbuds for the commute, '
                      'since mid-range pairs now block a lot of engine and office noise. So if he says he '
                      "doesn't need anything,",
            'footage_queries': [   'car engine bay',
                                   'car battery jump start',
                                   'grilling meat outdoors',
                                   'meat thermometer grill',
                                   'man wearing earbuds on train',
                                   'man unwrapping gift'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'jump',
                                'title': 'Under $100, for him',
                                'items': ['Portable jump starter', 'Wireless thermometer', 'ANC earbuds'],
                                'reveal_at': ['jump', 'wireless', 'earbuds'],
                                'hold': 1.6}],
            'hashtags': ['giftsforhim', 'giftideas', 'techgifts'],
            'tags': ['gifts for him under 100', 'gifts for men who have everything', 'gifts for husband'],
            'question': 'Does he keep jumper cables in the car?',
            'affiliate': {   'product_name': 'portable car jump starter',
                             'search_term': 'portable car jump starter'}},
    {   'slug': 'bf_stand_mixer_quarts',
            'series': 'Kitchen tech, decoded',
            'affiliate': {   'product_name': 'KitchenAid Artisan 5-quart stand mixer',
                             'search_term': 'KitchenAid Artisan 5 quart tilt head stand mixer'},
            'format': 'before_you_buy',
            'hook_pattern': 'dont_until',
            'title': "Don't buy a Black Friday stand mixer until you check the quarts and the watts",
            'hook_text': 'Mixer deal? Check quarts',
            'hook_emph': 'quarts',
            'script': "A Black Friday stand mixer deal is often the smaller model. KitchenAid's Classic holds four "
                      'and a half quarts with a two hundred seventy-five watt motor. The Artisan holds five quarts '
                      'with three hundred twenty-five watts. Both are tilt-head and use the same attachment hub, so '
                      'pasta rollers and meat grinders fit either one. The difference shows up with double batches '
                      'and stiff bread dough, where the bigger bowl and motor work less hard. If they bake once a '
                      'month, the Classic is plenty. If they make bread every weekend, the extra half quart matters. '
                      'So before you grab the doorbuster, remember that',
            'footage_queries': [   'stand mixer closeup',
                                   'stand mixer kneading dough',
                                   'baking cookies in kitchen',
                                   'flour in mixing bowl',
                                   'fresh bread loaf'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'Classic',
                                'left': ['Classic', '4.5 qt, 275 W'],
                                'right': ['Artisan', '5 qt, 325 W'],
                                'reveal_at': ['Classic', 'Artisan'],
                                'hold': 2},
                            {   'type': 'checklist',
                                'at': 'double',
                                'title': 'Get the bigger one for',
                                'items': ['Double batches', 'Weekly bread dough'],
                                'reveal_at': ['double', 'bread'],
                                'hold': 3}],
            'hashtags': ['blackfriday', 'kitchen', 'baking'],
            'tags': ['black friday stand mixer', 'kitchenaid classic vs artisan', 'stand mixer gift'],
            'question': 'Who does the baking at your place?'},
    {   'slug': 'fake_deal_sites',
            'series': 'Security in 30 seconds',
            'format': 'red_flag',
            'hook_pattern': 'dont_until',
            'title': "Don't buy from a 70% off holiday ad until you check these 3 things",
            'hook_text': '70% off ad? Check the URL',
            'hook_emph': '70% off',
            'script': 'A seventy percent off ad for a brand-name gadget is one of the most common holiday scams. '
                      'Fake shops copy real store pages and run social media ads, then ship nothing or a cheap '
                      'knockoff. Check three things before you pay. The web address: look for a misspelled brand '
                      "or an odd ending. The site's age: a quick domain lookup shows if it was registered weeks "
                      'ago. And how you pay: use a credit card, not debit, because U.S. law limits your '
                      'liability for unauthorized credit card charges at fifty dollars, and disputes are easier. '
                      'So the next time a deal looks too good, remember that',
            'footage_queries': [   'online shopping on phone',
                                   'scrolling social media phone',
                                   'typing on laptop',
                                   'credit card payment online',
                                   'package delivery doorstep',
                                   'black friday sale sign'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'three',
                                'title': 'Before you pay',
                                'items': ['Web address spelling', 'Domain age', 'Credit card, not debit'],
                                'reveal_at': ['address', 'age', 'credit']}],
            'hashtags': ['scamalert', 'blackfriday', 'cybersecurity'],
            'tags': ['black friday scams', 'fake online stores', 'is this website legit'],
            'question': 'Have you ever seen a deal ad that looked too good?'},
    {   'slug': 'countdown_kindle_ads',
            'series': "12 tech gifts that aren't junk",
            'post_from': '2026-12-01',
            'format': 'gift_pick',
            'hook_pattern': 'one_spec',
            'title': "Kindle Paperwhite gift: check the 'with ads' option at checkout",
            'hook_text': 'Kindle gift? Check the ads',
            'hook_emph': 'ads',
            'script': 'A Kindle Paperwhite is a gift that gets used every night, and the checkout page hides one '
                      'choice worth about twenty dollars. The cheaper version shows ads on the lock screen. They '
                      "don't interrupt reading, but some people find them annoying on a gift. Paying extra "
                      'removes them, and you can also remove them later from the Amazon account page for the '
                      'same fee. Beyond that, the Paperwhite is waterproof, has a warm light for reading in bed, '
                      'and its battery lasts weeks. It suits anyone who reads on their phone and hates the '
                      'glare. So when you add one to your cart, remember that',
            'footage_queries': [   'woman reading e-reader',
                                   'reading in bed at night',
                                   'e-book reader closeup',
                                   'reading by the pool',
                                   'online shopping laptop',
                                   'wrapped christmas gifts'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'cheaper',
                                'left': ['With ads', 'lock-screen offers'],
                                'right': ['Without ads', 'about $20 more'],
                                'reveal_at': ['cheaper', 'extra']},
                            {   'type': 'checklist',
                                'at': 'waterproof',
                                'title': 'Why it gets used',
                                'items': ['Waterproof', 'Warm light', 'Battery lasts weeks'],
                                'reveal_at': ['waterproof', 'warm', 'battery']}],
            'hashtags': ['kindle', 'giftideas', 'techgifts'],
            'tags': ['kindle paperwhite gift', 'kindle with ads vs without', 'gifts for readers'],
            'question': 'Ads or no ads on your Kindle?',
            'affiliate': {'product_name': 'Kindle e-reader', 'search_term': 'kindle paperwhite'}},
    {   'slug': 'countdown_wireless_thermometer',
            'series': "12 tech gifts that aren't junk",
            'post_from': '2026-12-01',
            'format': 'gift_pick',
            'hook_pattern': 'look_identical',
            'title': 'Wireless meat thermometer gift: two look identical, one works from inside',
            'hook_text': 'Same probe. Different range',
            'hook_emph': 'range',
            'script': 'Two wireless meat thermometers can look identical, and only one lets them check the grill '
                      'from inside the house. Both work the same way at first: the probe stays in the meat, and '
                      'an app on their phone shows the temperature and alerts them as it nears done, so nobody '
                      'cuts into a steak to check. The difference is range. Basic models use Bluetooth only, '
                      'which often drops out through walls. Models with a Wi-Fi base, or a repeater built into '
                      "the charger, reach much farther. It's a gift for whoever runs the smoker or the turkey. "
                      'So for the cook on your list,',
            'footage_queries': [   'grilling steak',
                                   'meat thermometer',
                                   'smoker bbq',
                                   'phone app closeup',
                                   'roast turkey oven',
                                   'family dinner table'],
            'captions': [],
            'graphics': [   {   'type': 'steps',
                                'at': 'probe',
                                'title': 'How it works',
                                'items': ['Probe stays in', 'App shows temp', 'Alert near done'],
                                'reveal_at': ['probe', 'app', 'alerts']},
                            {   'type': 'versus',
                                'at': 'basic',
                                'left': ['Bluetooth only', 'drops through walls'],
                                'right': ['Wi-Fi base', 'check from inside'],
                                'winner': 'right',
                                'reveal_at': ['basic', 'farther']}],
            'hashtags': ['grilling', 'giftideas', 'kitchentech'],
            'tags': ['wireless meat thermometer', 'gifts for dad who grills', 'bbq gifts'],
            'question': 'Who does the grilling at your place?',
            'affiliate': {   'product_name': 'wireless meat thermometer',
                             'search_term': 'wireless meat thermometer'}},
    {   'slug': 'countdown_portable_ssd',
            'series': "12 tech gifts that aren't junk",
            'post_from': '2026-12-01',
            'format': 'gift_pick',
            'hook_pattern': 'price_vs',
            'title': 'Portable SSD gift: pay once vs paying every year for cloud storage',
            'hook_text': '1TB SSD vs cloud storage',
            'hook_emph': '1TB',
            'script': 'A one-terabyte portable SSD usually costs less than a year of a two-terabyte cloud plan, '
                      'and it clears the storage full warning on a crowded phone or laptop. It plugs in over '
                      'USB-C, so it works with most laptops, tablets, and iPhone 15 or newer, which can copy '
                      'photos and video straight to it. Check two things. Speed: the fast ones list about a '
                      'thousand megabytes per second, but only on a USB three point two Gen two port. And their '
                      "device: older iPhones with Lightning need an adapter and copy much slower. It isn't a "
                      'backup by itself, so keep the cloud too. For the person whose phone is always full,',
            'footage_queries': [   'external hard drive laptop',
                                   'phone storage full screen',
                                   'usb c port laptop',
                                   'transferring files computer',
                                   'video editing laptop',
                                   'phone photo gallery'],
            'captions': [],
            'graphics': [   {   'type': 'specs',
                                'at': 'plugs',
                                'title': 'Storage costs',
                                'rows': [['1 TB SSD', 'pay once'], ['2 TB iCloud+', '~$10/month']],
                                'source': 'Apple iCloud+ US pricing'},
                            {   'type': 'checklist',
                                'at': 'two',
                                'title': 'Check two things',
                                'items': ['Gen 2 port for speed', 'Lightning? Adapter'],
                                'reveal_at': ['speed', 'device']}],
            'hashtags': ['techgifts', 'giftideas', 'storage'],
            'tags': ['portable ssd gift', 'phone storage full', 'tech gifts under 100'],
            'question': 'How full is your phone right now?',
            'affiliate': {'product_name': '1TB portable SSD (USB-C)', 'search_term': '1tb portable ssd usb c'}},
    {   'slug': 'countdown_instant_camera',
            'series': "12 tech gifts that aren't junk",
            'post_from': '2026-12-01',
            'format': 'gift_pick',
            'hook_pattern': 'price_vs',
            'title': 'Instant camera gift: the camera is cheap, the film is about $1 a photo',
            'hook_text': '$80 camera, ~$1 a photo',
            'hook_emph': '$1',
            'script': "A popular instant camera costs well under a hundred dollars, but every photo after that costs roughly seventy cents to a dollar in film. That's not a reason to skip it. It's a reason to gift a few film packs with it, because ten shots run out before the party is over. It suits teens, college students, and anyone who likes real photos on a wall or a fridge. Check the film size too, since mini, square and wide packs only fit their own cameras. With enough film, it's the gift that gets passed around the room, and",
            'footage_queries': [   'instant camera',
                                   'instant photo developing',
                                   'friends taking photos party',
                                   'polaroid photos on wall',
                                   'teenager with camera',
                                   'christmas party friends'],
            'captions': [{'text': 'Gift film packs with it', 'at': 'packs'}],
            'graphics': [   {   'type': 'specs',
                                'at': 'film',
                                'title': 'Instax costs',
                                'rows': [['Camera', 'under $100'], ['Film', '~$0.70-1 a shot']],
                                'source': 'typical US retail, 2026'},
                            {   'type': 'checklist',
                                'at': 'size',
                                'title': 'Match the film',
                                'items': ['Mini', 'Square', 'Wide'],
                                'reveal_at': ['mini', 'square', 'wide']}],
            'hashtags': ['instax', 'giftideas', 'techgifts'],
            'tags': ['instant camera gift', 'instax mini film cost', 'gifts for teens'],
            'question': 'Do you still print any photos?',
            'affiliate': {   'product_name': 'Instax Mini instant camera',
                             'search_term': 'instax mini 12 instant camera'}},
    {   'slug': 'countdown_video_doorbell',
            'series': "12 tech gifts that aren't junk",
            'post_from': '2026-12-01',
            'format': 'gift_pick',
            'hook_pattern': 'dont_until',
            'title': "Don't gift a video doorbell until you check the monthly fee",
            'hook_text': 'Doorbell gift? Check the fee',
            'hook_emph': 'fee',
            'script': 'A video doorbell can come with a monthly bill, and the box rarely says it up front. '
                      'Without a subscription, many popular models show live video and send alerts, but they '
                      "don't save recordings, which is the part people want after a package goes missing. Plans "
                      'often run a few dollars a month. Some brands store clips on a hub or memory card at home '
                      'instead, with no fee. Also check the wiring: a wired doorbell needs existing doorbell '
                      'wires, while a battery model needs recharging, more often at a busy door. For the '
                      'homeowner with lots of deliveries, remember that',
            'footage_queries': [   'doorbell camera',
                                   'package delivery doorstep',
                                   'front door house',
                                   'phone notification closeup',
                                   'delivery driver porch',
                                   'house front porch'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'subscription',
                                'left': ['No plan', 'live view, no clips'],
                                'right': ['Plan or local', 'saved recordings'],
                                'reveal_at': ['subscription', 'some']},
                            {   'type': 'checklist',
                                'at': 'wiring',
                                'title': 'Also check',
                                'items': ['Wired: existing wires', 'Battery: recharging'],
                                'reveal_at': ['wired', 'battery']}],
            'hashtags': ['smarthome', 'giftideas', 'techgifts'],
            'tags': ['video doorbell no subscription', 'best video doorbell gift', 'smart home gifts'],
            'question': 'Do you have a video doorbell, and do you pay for it?',
            'affiliate': {   'product_name': 'video doorbell with local storage',
                             'search_term': 'video doorbell local storage no subscription'}},
    {   'slug': 'secret_santa_under_25',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'secretsanta', 'part': 1},
            'title': 'Secret Santa gift ideas under $25: three that work for anyone',
            'hook_text': 'Secret Santa under $25',
            'hook_emph': '$25',
            'script': 'Secret Santa gifts under twenty-five dollars work best when they fit any phone and any '
                      'home. A USB-C wall charger with twenty watts or more charges recent iPhones and most '
                      'Android phones fast, and nearly everyone still has a slow old brick. A rechargeable book '
                      'light clips on or wraps around the neck, so it suits anyone who reads in bed. And a smart '
                      'plug puts a lamp on a schedule from their phone. Just check that it works with the voice '
                      "assistant they use, if any. All three get used the same week they're unwrapped. So when "
                      'you barely know who you drew,',
            'footage_queries': [   'christmas gift exchange',
                                   'phone charging',
                                   'reading in bed at night',
                                   'lamp turning on',
                                   'smart home phone app',
                                   'wrapped christmas gifts'],
            'captions': [{'text': 'Check their voice assistant', 'at': 'assistant'}],
            'graphics': [   {   'type': 'checklist',
                                'at': 'charger',
                                'title': 'Under $25, for anyone',
                                'items': ['20W+ USB-C charger', 'Rechargeable book light', 'Smart plug'],
                                'reveal_at': ['charger', 'book', 'smart'],
                                'hold': 1.6}],
            'hashtags': ['secretsanta', 'giftideas', 'techgifts'],
            'tags': ['secret santa gift ideas under 25', 'secret santa gifts', 'tech gifts under 25'],
            'question': 'Do you know who you drew yet?',
            'affiliate': {'product_name': '30W USB-C PD GaN charger', 'search_term': '30w usb c charger'}},
    {   'slug': 'secret_santa_by_type',
            'series': 'Before you buy',
            'format': 'under_budget',
            'hook_pattern': 'one_spec',
            'two_part': {'id': 'secretsanta', 'part': 2},
            'title': 'Secret Santa under $25: match the gift to one thing you know',
            'hook_text': 'Secret Santa: one clue',
            'hook_emph': 'one clue',
            'script': 'If you know one thing about your Secret Santa, a twenty-five-dollar gift can feel picked '
                      'for them. Coffee drinker: a digital kitchen scale, since weighing the beans is the '
                      'cheapest way to a better cup. Commuter: a ten thousand milliamp hour power bank with '
                      'USB-C, so their phone makes it home. Always cold: a rechargeable hand warmer, which runs '
                      'for hours on a charge. Runner: a phone armband sized for their exact phone. Each one fits '
                      'a habit instead of a guess. So listen for one clue at work, because',
            'footage_queries': [   'person wrapping gift',
                                   'pour over coffee',
                                   'commuter on train with phone',
                                   'warming cold hands',
                                   'runner with phone armband',
                                   'office christmas party'],
            'captions': [],
            'graphics': [   {   'type': 'checklist',
                                'at': 'coffee',
                                'title': 'One clue, one gift',
                                'items': [   'Coffee: kitchen scale',
                                             'Commuter: power bank',
                                             'Cold: hand warmer',
                                             'Runner: armband'],
                                'reveal_at': ['coffee', 'commuter', 'cold', 'runner']}],
            'hashtags': ['secretsanta', 'giftideas', 'techgifts'],
            'tags': ['secret santa gift ideas', 'secret santa gifts under 25', 'gifts for coworkers'],
            'question': "What's the one thing you know about your Secret Santa?",
            'affiliate': {   'product_name': 'USB-C power bank with PD fast charging',
                             'search_term': 'portable charger power bank'}},
    {   'slug': 'smart_bird_feeder_gift_of_week',
            'series': 'Gift of the week',
            'format': 'gift_pick',
            'hook_pattern': 'one_spec',
            'title': 'Smart bird feeder gift: check the subscription before you buy',
            'hook_text': 'Smart feeder? Check the fee',
            'hook_emph': 'fee',
            'script': 'A smart bird feeder is one of the few camera gadgets parents and grandparents check every '
                      'day. A camera in the feeder records each visitor, and the app sends the clips to their '
                      "phone, often with the species named. It's for anyone who already watches the yard from "
                      'the kitchen window. The one thing to check is the subscription. Many brands put bird '
                      "identification or cloud video behind a monthly plan, so compare what's free before you "
                      'buy. Also make sure their Wi-Fi reaches the spot where it will hang. So for the parent '
                      'who has everything,',
            'footage_queries': [   'bird feeder',
                                   'bird eating from feeder',
                                   'elderly woman looking out window',
                                   'phone notification closeup',
                                   'coffee by kitchen window',
                                   'birds in backyard'],
            'captions': [],
            'graphics': [   {   'type': 'steps',
                                'at': 'visitor',
                                'title': 'How it works',
                                'items': ['Bird lands', 'Camera records', 'Clip to phone'],
                                'reveal_at': ['visitor', 'app', 'species']},
                            {   'type': 'checklist',
                                'at': 'subscription',
                                'title': 'Before you buy',
                                'items': ['Free vs paid bird ID', 'Wi-Fi reaches the yard'],
                                'reveal_at': ['subscription', 'reaches']}],
            'hashtags': ['giftideas', 'birdwatching', 'techgifts'],
            'tags': ['smart bird feeder', 'gifts for grandparents', 'gifts for parents who have everything'],
            'question': 'Who on your list watches the birds?',
            'affiliate': {   'product_name': 'smart bird feeder with camera',
                             'search_term': 'smart bird feeder with camera'}},
    {   'slug': 'switch2_microsd_express',
            'series': 'Before you buy',
            'affiliate': {   'product_name': 'microSD Express card for Switch 2',
                             'search_term': 'SanDisk microSD Express 256GB Nintendo Switch 2'},
            'format': 'before_you_buy',
            'hook_pattern': 'one_spec',
            'title': "Switch 2 gift? A regular microSD card won't hold its games",
            'hook_text': 'Switch 2? Check the card',
            'hook_emph': 'card',
            'script': "If you're buying a Nintendo Switch 2, the memory card from the original Switch won't hold its "
                      'games. Switch 2 only stores games on microSD Express cards, a newer and much faster type. '
                      'Regular microSD cards, even fast ones, can only be used to copy over screenshots and videos. '
                      'So look for the word Express on the card and on the package. The console has two hundred '
                      'fifty-six gigabytes built in, and a few big games take a real chunk of that, so a card is a '
                      'useful add-on gift. Just make sure it says Express. So before you add one to the cart, '
                      'remember that',
            'footage_queries': ['micro sd card closeup', 'memory card in hand', 'christmas gift unwrapping', 'family on couch at christmas', 'wrapping christmas gift'],
            'captions': [],
            'graphics': [   {   'type': 'versus',
                                'at': 'Regular',
                                'left': ['microSD', 'screenshots only'],
                                'right': ['microSD Express', 'stores games'],
                                'winner': 'right',
                                'reveal_at': ['Regular', 'Express'],
                                'hold': 2},
                            {   'type': 'specs',
                                'at': 'built',
                                'title': 'Switch 2 storage',
                                'rows': [['Built in', '256 GB'], ['Games card', 'SD Express']],
                                'source': 'source: Nintendo Switch 2 specs',
                                'hold': 3}],
            'hashtags': ['nintendoswitch2', 'gaming', 'giftideas'],
            'tags': ['switch 2 microsd express', 'switch 2 sd card', 'switch 2 gift'],
            'question': "Is a Switch 2 on anyone's list at your place?"},
    {   'slug': 'countdown_sunrise_alarm',
                'series': "12 tech gifts that aren't junk",
                'post_from': '2026-12-01',
                'format': 'gift_pick',
                'hook_pattern': 'one_spec',
                'title': 'Sunrise alarm clock gift: check what needs a subscription',
                'hook_text': 'Sunrise alarm? Check the app',
                'hook_emph': 'app',
                'script': 'A sunrise alarm clock wakes someone with light that brightens over twenty or thirty '
                          'minutes, so for people who hate a blaring phone alarm, it gets used every single morning. '
                          'The catch is the app. Some popular models keep extra sounds and wind-down routines behind '
                          'a monthly membership, while others do everything with buttons and no account. So check '
                          'two things on the listing: whether it works without the app, and how bright it gets, '
                          'since some dim budget lamps are easy to sleep through. It fits dark winter mornings and '
                          "early shifts. So for the person who's never on time,",
                'footage_queries': [   'alarm clock bedside',
                                       'sunrise through bedroom window',
                                       'woman waking up morning',
                                       'dark winter morning',
                                       'bedside lamp',
                                       'smartphone alarm'],
                'captions': [],
                'graphics': [   {   'type': 'versus',
                                    'at': 'membership',
                                    'left': ['Some models', 'monthly membership'],
                                    'right': ['Others', 'buttons, no account'],
                                    'reveal_at': ['membership', 'buttons']},
                                {   'type': 'checklist',
                                    'at': 'listing',
                                    'title': 'On the listing',
                                    'items': ['Works without the app', 'How bright it gets'],
                                    'reveal_at': ['without', 'bright']}],
                'hashtags': ['giftideas', 'sleep', 'techgifts'],
                'tags': ['sunrise alarm clock', 'wake up light gift', 'gifts for people who hate mornings'],
                'question': 'Phone alarm or a real alarm clock?',
                'affiliate': {   'product_name': 'sunrise alarm clock',
                                 'search_term': 'sunrise alarm clock wake up light'}},
    {'slug': 'countdown_qi2_power_bank',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'one_spec',
             'title': "Magnetic power bank gift: 'MagSafe compatible' isn't the same as Qi2",
             'hook_text': 'Power bank gift? Check Qi2',
             'hook_emph': 'Qi2',
             'script': 'A magnetic power bank labeled MagSafe compatible often just means magnets, with slow charging '
                       'around seven and a half watts. Look for the Qi2 logo instead. Qi2 is the certified magnetic '
                       'standard, and it charges recent iPhones at fifteen watts or more, about twice as fast. Then pick '
                       'a size: five thousand milliamp hours is slim and adds most of a phone charge, while ten thousand '
                       'is thicker and closer to a charge and a half. Most Android phones need a magnetic case to use '
                       'one. So for the iPhone owner whose battery is red by dinner, check the logo, because',
             'footage_queries': ['wireless phone charger',
                                 'phone charging',
                                 'smartphone battery low',
                                 'person using phone on couch',
                                 'phone in pocket walking',
                                 'airport travel phone'],
             'captions': [{'text': 'Android: add a magnetic case', 'at': 'Android'}],
             'graphics': [{'type': 'versus',
                           'at': 'logo',
                           'left': ['Magnets only', 'about 7.5W'],
                           'right': ['Qi2 logo', '15W or more'],
                           'winner': 'right',
                           'reveal_at': ['logo', 'fifteen']},
                          {'type': 'specs',
                           'at': 'size',
                           'title': 'Pick a size',
                           'rows': [['5,000 mAh', '~1 charge'], ['10,000 mAh', '~1.5']],
                           'reveal_at': ['five', 'ten'],
                           'source': 'typical phone battery 3,500-5,000 mAh'}],
             'hashtags': ['powerbank', 'iphone', 'techgifts'],
             'tags': ['magnetic power bank', 'qi2 power bank', 'best power bank for iphone', 'tech gifts'],
             'question': 'What time of day does your phone usually hit 20%?',
             'affiliate': {'product_name': 'Qi2 magnetic power bank 10,000mAh',
                           'search_term': 'qi2 certified magnetic power bank 10000mah'}},
    {'slug': 'countdown_milk_frother',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'price_vs',
             'title': '$15 vs $80 milk frother gift: only one of them heats the milk',
             'hook_text': '$15 vs $80 milk frother',
             'hook_emph': '$80',
             'script': 'A cheap handheld milk frother, around fifteen bucks, whips milk into foam in seconds, but it '
                       "doesn't heat it, so the milk goes in the microwave first. A heated frother, usually fifty to a "
                       'hundred bucks, warms and froths in one jug in a couple of minutes, and many make cold foam too. '
                       "The wand suits someone who doesn't mind an extra step. The jug suits someone who wants a latte "
                       'with one button. Check that the jug is dishwasher safe, because cleaning milk is the chore. For '
                       'the coffee drinker on your list, remember that',
             'footage_queries': ['latte art coffee',
                                 'pouring milk into coffee',
                                 'milk foam cappuccino',
                                 'coffee at home kitchen',
                                 'microwave kitchen',
                                 'washing dishes sink'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'heated',
                           'left': ['Handheld wand', 'foam only'],
                           'right': ['Heated jug', 'heats + froths'],
                           'reveal_at': ['heated', 'warms']},
                          {'type': 'checklist',
                           'at': 'dishwasher',
                           'title': 'Check before buying',
                           'items': ['Dishwasher safe jug', 'Cold foam setting'],
                           'reveal_at': ['dishwasher', 'cleaning']}],
             'hashtags': ['coffee', 'latte', 'kitchengifts'],
             'tags': ['milk frother', 'best milk frother gift', 'gifts for coffee lovers', 'electric milk frother'],
             'question': 'Latte, cappuccino or straight black coffee?',
             'affiliate': {'product_name': 'heated electric milk frother',
                           'search_term': 'electric milk frother heated jug cold foam'}},
    {'slug': 'countdown_kids_tablet',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'one_spec',
             'title': 'Kids tablet gift: the guarantee matters more than the specs',
             'hook_text': 'Kids tablet: 2-yr promise',
             'hook_emph': '2-yr',
             'script': "A kids tablet costs more than the regular version for one reason: the guarantee. Amazon's Fire "
                       'Kids editions add a thick case and a two-year promise to replace the tablet if it breaks. Drops '
                       "are how most kids' tablets die, so that alone can cover the price gap. They also include a year "
                       'of Amazon Kids plus, a library of books, apps and shows, which then renews for a monthly fee '
                       'unless you turn it off. For ages six to twelve, the Kids Pro versions use a slimmer case and '
                       'allow a filtered web browser. Set a reminder to cancel the renewal, because',
             'footage_queries': ['child using tablet',
                                 'kids watching tablet on couch',
                                 'tablet screen closeup',
                                 'child reading at home',
                                 'family living room christmas',
                                 'calendar reminder phone'],
             'captions': [{'text': 'Renews unless you cancel', 'at': 'renews'}],
             'graphics': [{'type': 'checklist',
                           'at': 'case',
                           'title': 'Kids edition adds',
                           'items': ['Kid-proof case', '2-year replacement', '1 year of Kids+'],
                           'reveal_at': ['case', 'promise', 'library']},
                          {'type': 'versus',
                           'at': 'Pro',
                           'left': ['Kids', 'ages 3-7'],
                           'right': ['Kids Pro', 'ages 6-12'],
                           'reveal_at': ['Pro', 'browser']}],
             'hashtags': ['kidstablet', 'giftsforkids', 'techgifts'],
             'tags': ['kids tablet', 'best tablet for kids gift', 'fire kids tablet', 'gifts for kids'],
             'question': 'How old were your kids when they got their first tablet?',
             'affiliate': {'product_name': 'Amazon Fire HD 10 Kids tablet', 'search_term': 'fire hd 10 kids tablet'}},
    {'slug': 'countdown_smart_bulbs',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'look_identical',
             'title': 'Smart bulb gift: these look identical, but one needs a hub',
             'hook_text': 'Smart bulbs: check for a hub',
             'hook_emph': 'hub',
             'script': "Smart bulbs look identical in the box, but some need a hub and some don't. Philips Hue bulbs "
                       'work over Bluetooth without one, but only from nearby and only up to ten bulbs. Control from '
                       'outside the house needs the Hue Bridge, which costs extra. Wi-Fi bulbs from brands like Kasa or '
                       'Wyze skip the hub, but each bulb joins the router, so dozens of them can crowd an older one. '
                       'Then check the voice assistant. Most work with Alexa and Google, and bulbs marked Matter work '
                       'with Apple Home too. So before you wrap a starter kit, check the hub, because',
             'footage_queries': ['smart light bulb',
                                 'lamp turning on in living room',
                                 'living room lights evening',
                                 'smart home phone app',
                                 'wifi router closeup',
                                 'voice assistant speaker'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'Bluetooth',
                           'left': ['Hue, no Bridge', 'nearby, 10 bulbs'],
                           'right': ['Hue + Bridge', 'control from anywhere'],
                           'reveal_at': ['Bluetooth', 'outside']},
                          {'type': 'checklist',
                           'at': 'assistant',
                           'title': 'Works with',
                           'items': ['Alexa / Google', 'Apple: Matter'],
                           'reveal_at': ['Alexa', 'Matter']}],
             'hashtags': ['smarthome', 'smartbulbs', 'techgifts'],
             'tags': ['smart bulbs', 'philips hue starter kit', 'do smart bulbs need a hub', 'smart home gifts'],
             'question': 'Would you rather control your lights by voice or by app?',
             'affiliate': {'product_name': 'Philips Hue starter kit with Bridge',
                           'search_term': 'philips hue white and color starter kit bridge'}},
    {'slug': 'countdown_smart_mug',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'one_spec',
             'title': 'Heated smart mug gift: check the battery before the price',
             'hook_text': '90-minute smart mug',
             'hook_emph': '90-minute',
             'script': 'A heated smart mug holds coffee at one exact temperature, but the battery lasts only about an '
                       "hour to an hour and a half. Ember's ten-ounce mug is rated for up to ninety minutes off its "
                       'coaster, and the fourteen-ounce one for about eighty. On the charging coaster it stays hot all '
                       'day, so it suits someone at a desk, not someone who carries coffee around the house. Two more '
                       "checks: it's hand-wash only, and the coaster is the only way to charge it. For the slow sipper "
                       'who reheats the same cup three times, remember that',
             'footage_queries': ['coffee mug on desk',
                                 'person working on laptop with coffee',
                                 'steaming coffee cup',
                                 'home office desk',
                                 'pouring coffee into mug',
                                 'microwave kitchen'],
             'captions': [{'text': 'Hand-wash only', 'at': 'hand-wash'}],
             'graphics': [{'type': 'specs',
                           'at': 'ten-ounce',
                           'title': 'Battery off the coaster',
                           'rows': [['10 oz', 'up to 90 min'], ['14 oz', 'up to 80 min']],
                           'reveal_at': ['ten-ounce', 'fourteen-ounce'],
                           'source': 'Ember Mug 2 specs'},
                          {'type': 'versus',
                           'at': 'desk',
                           'left': ['Desk sipper', 'great fit'],
                           'right': ['Coffee on the move', 'battery runs out'],
                           'winner': 'left',
                           'reveal_at': ['desk', 'carries']}],
             'hashtags': ['coffee', 'giftideas', 'kitchengifts'],
             'tags': ['ember mug', 'heated coffee mug gift', 'gifts for coffee lovers', 'smart mug'],
             'question': 'How many times do you reheat your coffee in a morning?',
             'affiliate': {'product_name': 'Ember Mug 2 (10 oz)', 'search_term': 'ember mug 2 10 oz'}},
    {'slug': 'switch2_game_key_card',
         'series': 'Before you buy',
         'format': 'before_you_buy',
         'hook_pattern': 'dont_until',
         'title': "Don't buy a Switch 2 game gift until you check for 'game-key card'",
         'hook_text': 'Switch 2 game? Check the box',
         'hook_emph': 'box',
         'script': "Some Switch 2 game boxes don't have the game on the cartridge. Nintendo calls them game-key "
                   'cards. The card only unlocks the game, and the full game downloads to the console. So it needs '
                   'internet the first time, it uses storage like a digital copy, and the card still has to be in '
                   'the console to play. Look for game-key card printed on the front of the box. Cartridges that '
                   "hold the whole game don't say that. If their console is getting full, add a microSD Express "
                   'card. So before you wrap a Switch 2 game, check the box, because',
         'footage_queries': ['playing video games on couch',
                             'video game controller closeup',
                             'person playing handheld game console',
                             'wifi router lights',
                             'micro sd card closeup',
                             'wrapping christmas gift'],
         'captions': [{'text': 'Look for: game-key card', 'at': 'printed'}],
         'graphics': [{'type': 'checklist',
                       'at': 'internet',
                       'title': 'Game-key card',
                       'items': ['Needs internet once', 'Uses console storage', 'Card stays inserted'],
                       'reveal_at': ['internet', 'storage', 'play']},
                      {'type': 'versus',
                       'at': 'Cartridges',
                       'left': ['Game-key card', 'download needed'],
                       'right': ['Full cartridge', 'game on card'],
                       'hold': 2}],
         'hashtags': ['nintendoswitch2', 'gaming', 'giftideas'],
         'tags': ['switch 2 game key card', 'switch 2 games gift', 'switch 2 physical vs digital', 'switch 2 gift'],
         'question': 'Physical or digital games at your place?'},
    {'slug': 'smartwatch_gift_phone_check',
             'series': 'Before you buy',
             'format': 'before_you_buy',
             'hook_pattern': 'still_need',
             'title': 'Still need a smartwatch gift? Check their phone first',
             'hook_text': 'Watch gift? Check phone',
             'hook_emph': 'phone',
             'script': 'An Apple Watch gift is useless to someone with an Android phone, because it only pairs with an '
                       "iPhone. It works the other way too. Google's Pixel Watch and recent Samsung Galaxy Watches need "
                       'an Android phone. Fitbit and Garmin work with both, which makes them the safe pick when you '
                       "aren't sure. Then check battery life. An Apple Watch usually needs charging about every day, "
                       'while many Fitbit and Garmin models go several days. And if they sleep with it on, longer '
                       'battery matters more. So before you wrap any smartwatch, remember that',
             'footage_queries': ['smartwatch on wrist',
                                 'checking smartwatch',
                                 'person running with smartwatch',
                                 'smartphone in hand',
                                 'watch charging on nightstand',
                                 'unwrapping christmas gift'],
             'captions': [],
             'graphics': [{'type': 'specs',
                           'at': 'Pixel',
                           'title': 'Works with',
                           'rows': [['Apple Watch', 'iPhone'], ['Pixel, Galaxy', 'Android'], ['Fitbit, Garmin', 'both']],
                           'highlight': 2,
                           'reveal_at': ['Pixel', 'Android', 'Fitbit'],
                           'source': 'maker compatibility pages'},
                          {'type': 'versus',
                           'at': 'battery',
                           'left': ['Apple Watch', 'about a day'],
                           'right': ['Fitbit, Garmin', 'several days'],
                           'reveal_at': ['Apple', 'several']}],
             'hashtags': ['smartwatch', 'giftideas', 'techgifts'],
             'tags': ['smartwatch gift', 'best smartwatch for android', 'apple watch vs fitbit', 'gifts for her'],
             'question': 'Do you wear a watch to bed?'},
    {'slug': 'bf_ipad_storage_pencil',
             'series': 'Before you buy',
             'affiliate': {'product_name': 'Apple iPad (A16, 128GB)', 'search_term': 'Apple iPad 11 inch A16 128GB'},
             'format': 'before_you_buy',
             'hook_pattern': 'dont_until',
             'title': "Don't buy a cheap iPad until you check the storage and the Pencil",
             'hook_text': 'iPad deal? Check storage',
             'hook_emph': 'storage',
             'script': "A cheap iPad on sale can be an older model, and two details decide whether it's a deal. First, "
                       'storage. The current base iPad starts at a hundred twenty-eight gigabytes, but older ones on '
                       'clearance can have sixty-four, and a few big games plus downloaded shows fill that fast. You '
                       "can't add storage later. Second, the Apple Pencil. The base iPad works with the USB-C Pencil, "
                       'but not the Pencil Pro, so check which one comes in the bundle. And look for the model year on '
                       'the box, because newer models get updates for longer. So before you add it to the cart, remember '
                       'that',
             'footage_queries': ['ipad tablet closeup',
                                 'drawing on tablet with stylus',
                                 'watching video on tablet',
                                 'child playing game on tablet',
                                 'tablet on sofa'],
             'captions': [],
             'graphics': [{'type': 'specs',
                           'at': 'current',
                           'title': 'Base iPad storage',
                           'rows': [['Current model', '128 GB'], ['Older clearance', '64 GB']],
                           'reveal_at': ['current', 'older'],
                           'source': 'source: Apple iPad (A16) tech specs',
                           'hold': 2},
                          {'type': 'versus',
                           'at': 'Pencil',
                           'left': ['USB-C Pencil', 'works'],
                           'right': ['Pencil Pro', 'not supported'],
                           'winner': 'left',
                           'reveal_at': ['works', 'Pro'],
                           'hold': 2}],
             'hashtags': ['ipad', 'giftideas', 'techtips'],
             'tags': ['ipad deal', 'ipad 64gb vs 128gb', 'ipad gift'],
             'question': 'What would you mostly use an iPad for?'},
    {'slug': 'keurig_pod_cost_per_cup',
         'series': 'Kitchen tech, decoded',
         'format': 'under_budget',
         'hook_pattern': 'price_vs',
         'title': 'Keurig gift? Pods cost about twice as much per cup as ground coffee',
         'hook_text': 'Pods vs ground: 2x per cup',
         'hook_emph': '2x',
         'script': 'A coffee pod usually costs about twice as much per cup as the same coffee bought ground. Most '
                   'pods run roughly fifty to seventy cents each, while a twelve-ounce bag of ground coffee makes '
                   'around thirty cups at about half the price per cup. At two cups a day, the gap can add up to a '
                   "couple hundred bucks a year. You don't have to ditch the machine. A reusable pod filter, around "
                   'ten bucks, lets a Keurig brew any ground coffee. Fill it, brew, rinse. So if a pod machine is '
                   'under the tree this year, add a reusable filter, because',
         'footage_queries': ['pouring coffee into mug',
                             'coffee machine making coffee',
                             'coffee capsules closeup',
                             'ground coffee scoop',
                             'coffee beans in bag',
                             'rinsing cup in sink',
                             'christmas tree with presents'],
         'captions': [{'text': 'About $200 a year at 2 cups a day', 'at': 'hundred'}],
         'graphics': [{'type': 'versus',
                       'at': 'fifty',
                       'left': ['Pods', '50-70 cents'],
                       'right': ['Ground', 'about half'],
                       'winner': 'right',
                       'reveal_at': ['fifty', 'thirty'],
                       'hold': 2},
                      {'type': 'steps',
                       'at': 'Fill',
                       'title': 'Reusable filter',
                       'items': ['Fill', 'Brew', 'Rinse'],
                       'reveal_at': ['Fill', 'brew', 'rinse']}],
         'hashtags': ['coffee', 'keurig', 'kitchentech'],
         'tags': ['keurig pods cost', 'reusable k cup', 'keurig gift', 'coffee maker gift'],
         'question': 'Pods or ground coffee in your kitchen?',
         'affiliate': {'product_name': 'reusable K-Cup coffee filter', 'search_term': 'reusable k cup filter keurig'}},
    {'slug': 'blender_or_food_processor',
             'series': 'Kitchen tech, decoded',
             'affiliate': {'product_name': 'Cuisinart 14-cup food processor',
                           'search_term': 'Cuisinart 14 cup food processor'},
             'format': 'comparison',
             'hook_pattern': 'dont_until',
             'title': 'Blender or food processor gift? Check what they cook first',
             'hook_text': 'Blender or food processor?',
             'hook_emph': 'food processor',
             'script': 'A blender and a food processor look like the same deal, but they do opposite jobs. A blender '
                       "pulls food down into a spinning vortex, so it needs liquid. That's smoothies, soups and frozen "
                       'drinks. A food processor has a wide, flat bowl and an S-shaped blade, so it chops dry food '
                       "without turning it to mush. That's salsa, pie crust and shredded cheese. Try chopping onions in "
                       'a blender and you get onion juice. Try a big smoothie in a processor and thin liquid can leak '
                       'around the center post. So pick the one for what you cook most, because',
             'footage_queries': ['food processor chopping closeup',
                                 'blender making smoothie',
                                 'chopping onions on cutting board',
                                 'making fresh salsa',
                                 'shredded cheese kitchen'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'vortex',
                           'left': ['Blender', 'needs liquid'],
                           'right': ['Processor', 'chops dry food'],
                           'reveal_at': ['vortex', 'flat'],
                           'hold': 2},
                          {'type': 'checklist',
                           'at': 'salsa',
                           'title': 'Processor jobs',
                           'items': ['Salsa', 'Pie crust', 'Shredded cheese'],
                           'reveal_at': ['salsa', 'crust', 'cheese'],
                           'hold': 2}],
             'hashtags': ['kitchen', 'cooking', 'kitchengifts'],
             'tags': ['blender vs food processor', 'food processor gift', 'kitchen gifts'],
             'question': 'Smoothies or salsa: which would you make more?'},
    {'slug': 'record_player_gift_of_week',
             'series': 'Gift of the week',
             'format': 'gift_pick',
             'hook_pattern': 'one_spec',
             'title': 'Record player gift: check for a built-in preamp before you buy',
             'hook_text': 'Record player? Check preamp',
             'hook_emph': 'preamp',
             'script': "A record player gift needs one part most first-time buyers miss: a phono preamp. A turntable's "
                       'signal is too weak for regular speakers, so a preamp has to boost it, either inside the '
                       "turntable or inside the speakers. Models like Audio-Technica's LP60X have one built in, so they "
                       'plug straight into powered speakers. Suitcase players with built-in speakers cost less, but many '
                       "track heavier, which can wear records faster. It's a gift for someone already buying vinyl. And "
                       'check whether they own powered speakers, or budget for a pair. So before you wrap it, remember '
                       'that',
             'footage_queries': ['vinyl record player',
                                 'record spinning on turntable',
                                 'record store browsing vinyl',
                                 'speakers on shelf',
                                 'listening to music in living room',
                                 'unwrapping christmas gift'],
             'captions': [{'text': 'No speakers? Budget for a pair', 'at': 'powered'}],
             'graphics': [{'type': 'checklist',
                           'at': 'preamp',
                           'title': 'Preamp lives in',
                           'items': ['The turntable', 'Or the speakers'],
                           'reveal_at': ['turntable', 'speakers']},
                          {'type': 'versus',
                           'at': 'Suitcase',
                           'left': ['Suitcase', 'can wear records'],
                           'right': ['Turntable', 'kinder to vinyl'],
                           'winner': 'right',
                           'reveal_at': ['suitcase', 'wear']}],
             'hashtags': ['vinyl', 'recordplayer', 'giftideas'],
             'tags': ['record player gift', 'best turntable for beginners', 'gifts for music lovers', 'vinyl gift'],
             'question': 'What was the first record you ever owned?',
             'affiliate': {'product_name': 'Audio-Technica AT-LP60X turntable', 'search_term': 'audio-technica at-lp60x'}},
    {'slug': 'countdown_electric_toothbrush',
             'series': "12 tech gifts that aren't junk",
             'post_from': '2026-12-01',
             'format': 'gift_pick',
             'hook_pattern': 'price_vs',
             'title': '$50 vs $250 electric toothbrush: the brush heads are the real cost',
             'hook_text': '$50 vs $250 toothbrush',
             'hook_emph': '$250',
             'script': 'An electric toothbrush around fifty bucks cleans about as well as one around two hundred fifty, '
                       'according to many independent reviews. The pricey models add app tracking, extra modes and '
                       'fancier chargers. Two features are worth paying for: a two-minute timer, which almost all have, '
                       'and a pressure sensor that warns you when you scrub too hard, which shows up on mid-range '
                       'models. The real cost is the heads. Dentists suggest a new one about every three months, and '
                       'brand-name heads often cost five to ten bucks each. Check the price of a head pack before you '
                       'pick, because',
             'footage_queries': ['brushing teeth',
                                 'electric toothbrush',
                                 'bathroom sink morning',
                                 'toothbrush closeup',
                                 'smiling teeth closeup',
                                 'bathroom shelf'],
             'captions': [],
             'graphics': [{'type': 'checklist',
                           'at': 'timer',
                           'title': 'Worth paying for',
                           'items': ['2-minute timer', 'Pressure sensor'],
                           'reveal_at': ['timer', 'pressure']},
                          {'type': 'stat',
                           'at': 'heads',
                           'from': 0,
                           'to': 3,
                           'unit': 'mo',
                           'label': 'how often to replace the head'}],
             'hashtags': ['electrictoothbrush', 'giftideas', 'techgifts'],
             'tags': ['electric toothbrush', 'best electric toothbrush gift', 'oral b vs sonicare', 'gifts under 50'],
             'question': 'Manual or electric toothbrush at your place?',
             'affiliate': {'product_name': 'Oral-B Pro 1000 electric toothbrush',
                           'search_term': 'oral-b pro 1000 electric toothbrush'}},
    # Follow-ups to the Dec 12-13 breakouts (blender 8.9x, record player 7.7x the usual pace), written Dec 14.
    {'slug': 'immersion_vs_countertop_blender',
     'title': 'Immersion blender vs countertop blender: check what they cook first',
     'series': 'Kitchen tech, decoded',
     'format': 'comparison',
     'hook_pattern': 'dont_until',
     'hook_text': 'Stick blender or countertop?',
     'hook_emph': 'Stick blender',
     'script': 'A stick blender and a countertop blender both blend, but they win at different jobs. A stick '
               'blender, also called an immersion blender, goes straight into the pot, so you can puree soup '
               'without pouring hot liquid anywhere. It also handles small jobs like one smoothie or a quick '
               'sauce, and it rinses clean in seconds. A countertop blender wins on ice and frozen fruit, '
               'because the sealed jar and bigger motor keep pulling food back into the blades. If you do blend '
               'hot soup in a jar, fill it less than halfway and vent the lid. So match the blender to what they '
               'cook most, because',
     'graphics': [{'type': 'versus',
                   'at': 'pot',
                   'left': ['Stick', 'soup, small jobs'],
                   'right': ['Jar', 'ice, frozen fruit'],
                   'reveal_at': ['pot', 'ice'],
                   'hold': 2},
                  {'type': 'checklist',
                   'at': 'halfway',
                   'title': 'Hot soup in a jar',
                   'items': ['Fill under half', 'Vent the lid'],
                   'reveal_at': ['halfway', 'vent'],
                   'hold': 2}],
     'captions': [],
     'affiliate': {'product_name': 'immersion blender', 'search_term': 'immersion blender'},
     'footage_queries': ['making soup in pot',
                         'hand blender',
                         'blender crushing ice',
                         'blender making smoothie',
                         'pouring soup into bowl',
                         'chopping vegetables kitchen'],
     'hashtags': ['kitchen', 'cooking', 'kitchengifts'],
     'tags': ['immersion blender vs blender', 'immersion blender', 'kitchen gifts'],
     'question': 'Do you blend soup right in the pot, or in a jar?',
     'followup_of': 'blender_or_food_processor'},
    {'slug': 'record_player_speakers_powered',
     'title': 'Record player speakers: why powered ones are the easy gift',
     'series': 'Before you buy',
     'format': 'gift_pick',
     'hook_pattern': 'one_spec',
     'hook_text': 'Turntable? Check speakers',
     'hook_emph': 'speakers',
     'script': 'Most record player gifts stall at the same spot: the speakers. Passive speakers have no '
               'amplifier inside, so they need a separate receiver before they make any sound. Powered speakers '
               'have the amplifier built in, so they just need an outlet and a cable from the turntable. If the '
               'turntable has a built-in preamp, a pair of powered bookshelf speakers is the simplest full '
               "setup. Plug it into the speakers' RCA input, set the turntable's switch to line, and it plays. "
               'Without that preamp, you need a separate one or speakers with a phono input. So before you buy '
               'the speakers, check the turntable, because',
     'graphics': [{'type': 'versus',
                   'at': 'amplifier',
                   'left': ['Passive', 'needs a receiver'],
                   'right': ['Powered', 'amp built in'],
                   'reveal_at': ['amplifier', 'Powered'],
                   'hold': 2,
                   'winner': 'right'},
                  {'type': 'steps',
                   'at': 'RCA',
                   'items': ['RCA into speakers', 'Switch to LINE', 'Play'],
                   'reveal_at': ['RCA', 'line', 'plays'],
                   'hold': 2}],
     'captions': [],
     'affiliate': {'product_name': 'Edifier R1280T powered bookshelf speakers',
                   'search_term': 'Edifier R1280T powered bookshelf speakers'},
     'footage_queries': ['vinyl record player',
                         'record spinning on turntable',
                         'speakers on shelf',
                         'plugging in cable',
                         'listening to music in living room',
                         'wrapping christmas gift'],
     'hashtags': ['vinyl', 'recordplayer', 'giftideas'],
     'tags': ['record player speakers', 'powered vs passive speakers', 'record player gift'],
     'question': 'Are your speakers powered or passive?',
     'followup_of': 'record_player_gift_of_week'},
    # Follow-up to the Dec 14 breakout (electric toothbrush countdown, 6.6x the usual pace), written Dec 15.
    {'slug': 'oralb_vs_sonicare_head',
     'title': 'Oral-B vs Sonicare: at $50, the brush head decides',
     'series': 'Before you buy',
     'format': 'comparison',
     'hook_pattern': 'price_vs',
     'hook_text': 'Oral-B vs Sonicare at $50',
     'hook_emph': '$50',
     'script': 'At around fifty dollars, Oral-B and Sonicare both clean well, so the real choice is the head. '
               'Oral-B uses a small round head that rotates back and forth, and you move it slowly from tooth to '
               'tooth. Sonicare uses a longer head that vibrates side to side, and you glide it along the gumline. '
               'A large review of clinical trials found powered brushes remove more plaque than manual ones, with '
               'the strongest evidence for the rotating kind. One check before you buy: Oral-B\'s newer iO heads '
               'only fit iO handles, and the classic round heads don\'t fit iO. So pick by the head, not the logo, '
               'because',
     'graphics': [{'type': 'versus',
                   'at': 'round',
                   'left': ['Oral-B', 'round, rotates'],
                   'right': ['Sonicare', 'long, vibrates'],
                   'reveal_at': ['round', 'longer'],
                   'hold': 2},
                  {'type': 'checklist',
                   'at': 'check',
                   'title': 'Heads that fit',
                   'items': ['iO heads: iO only', 'Classic: not iO'],
                   'reveal_at': ['handles', 'classic'],
                   'hold': 2}],
     'captions': [],
     'footage_queries': ['woman brushing teeth',
                         'electric toothbrush',
                         'man brushing teeth mirror',
                         'bathroom sink morning',
                         'dentist checkup',
                         'bathroom shelf toiletries'],
     'hashtags': ['electrictoothbrush', 'oralb', 'sonicare'],
     'tags': ['oral b vs sonicare', 'sonicare vs oral b', 'electric toothbrush', 'best electric toothbrush'],
     'question': 'Round head or long head: which one is in your bathroom?',
     'followup_of': 'countdown_electric_toothbrush'},
    # Follow-up to the Dec 15 breakout (record player speakers, 2.8x the usual pace), written Dec 16.
    {'slug': 'record_player_speaker_placement',
     'title': 'Record player skipping? Get the speakers off its shelf',
     'series': 'Before you buy',
     'format': 'common_mistake',
     'hook_pattern': 'one_spec',
     'hook_text': 'Skipping? Move the speakers',
     'hook_emph': 'speakers',
     'script': 'A record player on the same shelf as its speakers can skip every time the bass hits. Give the '
               'speakers their own stands or a separate surface, a few feet from the turntable. The needle reads '
               'tiny vibrations, so bass travels through the shelf and back into the record. Turn it up, and that '
               'loop can build into a low howl called feedback. With powered speakers, a longer RCA cable is usually all the '
               'move takes. For the best sound, put the speakers at ear '
               'height, about as far apart as you sit from them. And keep the turntable on something solid and '
               'level, because',
     'graphics': [{'type': 'versus',
                   'at': 'stands',
                   'left': ['Same shelf', 'skips, howls'],
                   'right': ['Own stands', 'clean bass'],
                   'reveal_at': ['stands', 'separate'],
                   'hold': 2,
                   'winner': 'right'},
                  {'type': 'checklist',
                   'at': 'best',
                   'title': 'Speaker setup',
                   'items': ['At ear height', 'Apart = your distance', 'Turntable level'],
                   'reveal_at': ['ear', 'apart', 'level'],
                   'hold': 2}],
     'captions': [{'text': 'Bass shakes the needle', 'at': 'vibrations'}],
     'footage_queries': ['vinyl record player',
                         'record spinning on turntable',
                         'stereo speaker',
                         'turntable needle close up',
                         'hifi speakers living room',
                         'plugging audio cable',
                         'listening to music in living room',
                         'placing record on turntable'],
     'hashtags': ['vinyl', 'recordplayer', 'turntable'],
     'tags': ['record player skipping', 'turntable speaker placement', 'record player setup', 'vinyl setup'],
     'question': 'Where do your speakers sit: on the turntable shelf, or on their own?',
     'followup_of': 'record_player_speakers_powered'},
    # Follow-up to the Dec 17 breakout (record player speaker placement, 5.7x the usual pace), written Dec 17.
    {'slug': 'record_player_tracking_force',
     'title': 'Record player still skipping? Check the tracking force in grams',
     'series': 'Before you buy',
     'format': 'common_mistake',
     'hook_pattern': 'one_spec',
     'hook_text': 'Still skipping? Check grams',
     'hook_emph': 'grams',
     'script': 'A record player that still skips after you move the speakers often has the wrong tracking force. '
               'That is how hard the needle presses into the groove, and most cartridges call for about one and a '
               'half to two and a half grams. Too light, and the needle bounces out. Too heavy, and it wears your '
               'records faster. If the tonearm has a counterweight, balance the arm so it floats level, set the '
               "dial to zero, then turn the weight to the number in your cartridge's manual. Set the anti-skate "
               'dial to match, if there is one. So check the grams before you buy a new needle, because',
     'graphics': [{'type': 'versus',
                   'at': 'light',
                   'left': ['Too light', 'skips out'],
                   'right': ['Too heavy', 'wears records'],
                   'reveal_at': ['light', 'heavy'],
                   'hold': 2},
                  {'type': 'checklist',
                   'at': 'counterweight',
                   'title': 'Set the grams',
                   'items': ['Balance arm level', 'Dial to zero', 'Turn to the spec'],
                   'reveal_at': ['balance', 'zero', 'number'],
                   'hold': 2}],
     'captions': [{'text': 'Most need 1.5 to 2.5 g', 'at': 'grams'}],
     'footage_queries': ['vinyl record player',
                         'turntable needle close up',
                         'record spinning on turntable',
                         'tonearm turntable',
                         'placing record on turntable',
                         'listening to music in living room',
                         'vinyl records collection'],
     'hashtags': ['vinyl', 'recordplayer', 'turntable'],
     'tags': ['record player skipping', 'turntable tracking force', 'how to set counterweight turntable', 'record player setup'],
     'question': 'Does your turntable have a counterweight, or is it fully automatic?',
     'followup_of': 'record_player_speaker_placement'},
    {'slug': 'has_everything_gifts_to_skip',
     'series': 'Before you buy',
     'format': 'before_you_buy',
     'hook_pattern': 'still_need',
     'title': 'Gifts for someone who has everything: 3 to skip before you buy',
     'hook_text': 'Has everything? Skip these 3',
     'hook_emph': 'Skip these 3',
     'script': "Skip any gift that doesn't fit what they already own, if you're shopping for someone who has everything. "
               'That rules out gadgets that still charge over micro-USB, because they need an old cable nobody keeps by '
               'the bed. Next, skip anything that needs an app plus a monthly plan; search the listing for the word '
               "subscription before you buy. And skip trackers or smart speakers that don't match their setup: an "
               "AirTag needs an iPhone, and an Echo won't group with Google speakers. The gifts that land work with the "
               'phone and chargers already on their nightstand, so',
     'footage_queries': ['person unwrapping gift',
                         'micro usb cable',
                         'person using smartphone app',
                         'smart speaker on table',
                         'keys on table',
                         'phone charging on nightstand',
                         'christmas gifts under tree'],
     'captions': [],
     'graphics': [{'type': 'checklist',
                   'at': 'micro-USB',
                   'title': 'Skip these',
                   'style': 'avoid',
                   'items': ['Micro-USB charging', 'A monthly plan', "Doesn't match their phone"],
                   'reveal_at': ['micro-USB', 'subscription', 'AirTag']},
                  {'type': 'checklist',
                   'at': 'land',
                   'title': 'Gifts that land',
                   'items': ['Works with their phone', 'Uses chargers they own'],
                   'reveal_at': ['phone', 'nightstand']}],
     'hashtags': ['giftideas', 'techgifts', 'christmasgifts'],
     'tags': ['gifts for someone who has everything',
              'gifts to avoid',
              'what not to gift',
              'christmas gift ideas'],
     'question': "What's a gift you got that never left the box?"},
    {'slug': 'has_everything_check_phone',
     'series': 'Before you buy',
     'format': 'before_you_buy',
     'hook_pattern': 'still_need',
     'followup_of': 'has_everything_gifts_to_skip',
     'title': 'Gifts for someone who has everything: check their phone first',
     'hook_text': 'Has everything? Phone first',
     'hook_emph': 'Phone first',
     'script': 'Check their phone first if you still need a gift for someone who has everything. '
               'An iPhone 15 or newer charges over USB-C, but an iPhone 14 or older still uses Lightning, so a cable '
               'or charging dock can be the wrong plug. Next, magnets: most iPhones from the 12 on have MagSafe, while '
               'most Android phones need a magnetic case before a snap-on stand or wallet will stick. And an Apple '
               "Watch only pairs with an iPhone, so it's no gift for an Android user. A quick look at the phone on "
               'their nightstand saves a return, so before you check out,',
     'footage_queries': ['person unwrapping gift',
                         'iphone charging cable',
                         'usb c cable plugged into phone',
                         'phone on wireless charger',
                         'android smartphone in hand',
                         'smartwatch on wrist',
                         'phone on nightstand',
                         'christmas gifts under tree'],
     'captions': [],
     'graphics': [{'type': 'versus',
                   'at': 'USB-C',
                   'left': ['iPhone 15 or newer', 'USB-C'],
                   'right': ['iPhone 14 or older', 'Lightning'],
                   'reveal_at': ['USB-C', 'Lightning']},
                  {'type': 'checklist',
                   'at': 'MagSafe',
                   'title': 'Also check',
                   'items': ['MagSafe magnets', 'iPhone for Apple Watch'],
                   'reveal_at': ['MagSafe', 'Watch']}],
     'hashtags': ['giftideas', 'techgifts', 'christmasgifts'],
     'tags': ['gifts for someone who has everything',
              'iphone gift ideas',
              'tech gift ideas',
              'christmas gift ideas'],
     'question': 'Is the person you are shopping for on iPhone or Android?'},
    {'slug': 'new_phone_before_wipe',
         'series': 'New gadget setup',
         'format': 'common_mistake',
         'hook_pattern': 'dont_until',
         'post_from': '2026-12-25',
         'two_part': {'id': 'newphone', 'part': 1},
         'title': "Don't wipe your old phone until you do these 3 things",
         'hook_text': "Don't wipe your old phone yet",
         'hook_emph': "Don't wipe",
         'script': "Don't wipe your old phone until the new one has everything, because three things are easy to "
                   'lose. First, run the built-in transfer: Quick Start on iPhone, or the copy data option on '
                   'Android, with both phones side by side. It moves photos, apps and most settings. Second, codes '
                   "in authenticator apps don't always move over, so open each app and use its transfer or backup "
                   'option. Third, WhatsApp keeps chats in its own backup, so run that before you switch. Then sign '
                   'out and reset the old phone. So on day one, with both phones on the table,',
         'footage_queries': ['unboxing new smartphone',
                             'two smartphones on table',
                             'person scrolling photos on phone',
                             'person typing code on phone',
                             'chat messages on phone',
                             'hand holding smartphone'],
         'captions': [{'text': 'Then sign out, then reset', 'at': 'reset'}],
         'graphics': [{'type': 'steps',
                       'at': 'transfer',
                       'title': 'Before you wipe',
                       'items': ['Built-in transfer', 'Authenticator codes', 'WhatsApp backup'],
                       'reveal_at': ['transfer', 'authenticator', 'WhatsApp']}],
         'hashtags': ['newphone', 'iphone', 'android'],
         'tags': ['new phone setup', 'transfer data to new phone', 'new iphone setup', 'what to do with a new phone'],
         'question': "What's the one thing you lost last time you switched phones?"},
    {'affiliate': {'product_name': '30W USB-C PD GaN charger', 'search_term': '30W USB-C charger'},
     'captions': [{'at': 'nobody', 'text': 'Nobody buys these for themselves'}],
     'footage_queries': ['phone charger plugged in',
                         'old phone charger cube',
                         'phone charging on bed',
                         'phone on stand video call',
                         'christmas gift box'],
     'format': 'under_budget',
     'graphics': [{'at': 'charger',
                   'hold': 2,
                   'items': ['30W USB-C charger', '10-foot USB-C cable', 'Folding phone stand'],
                   'reveal_at': ['charger', 'ten-foot', 'stand'],
                   'title': 'Under $30 upgrades',
                   'type': 'checklist'}],
     'hashtags': ['giftideas', 'techgifts', 'christmasgifts'],
     'hook_emph': '$30',
     'hook_pattern': 'still_need',
     'hook_text': 'Has everything? Under $30',
     'question': "Who on your list says they don't need anything?",
     'script': 'Gifts for someone who has everything work best as upgrades to things they already use every day. Start '
               'with the charger: plenty of people still use an old five-watt cube, and a thirty-watt USB-C charger fills '
               'a modern phone far faster. Next, a ten-foot USB-C cable, so the phone finally reaches the bed or the '
               'couch. Then a folding stand that holds the phone upright for video calls and recipes. Each one lands under '
               'about thirty bucks, and almost nobody buys these for themselves, which is why they work for the person who '
               "says they don't need anything, because",
     'series': 'Before you buy',
     'slug': 'has_everything_upgrades_under_30',
     'tags': ['gifts for someone who has everything',
              'gift ideas under 30',
              'tech gifts under 30',
              'last minute gift ideas'],
     'title': 'Gifts for someone who has everything: 3 everyday upgrades under $30',
     'two_part': {'id': 'haseverything', 'part': 1}},
    {'affiliate': {'product_name': 'rechargeable hand warmer', 'search_term': 'rechargeable hand warmer usb c'},
     'captions': [],
     'footage_queries': ['cold hands winter',
                         'hands in coat pocket',
                         'person walking dog in snow',
                         'usb c cable plugged in',
                         'winter stadium crowd'],
     'format': 'gift_pick',
     'graphics': [{'at': 'heating',
                   'items': ['Battery + heat plate', '3 heat levels', 'USB-C charging'],
                   'reveal_at': ['heating', 'levels', 'USB-C'],
                   'title': 'What it is',
                   'type': 'checklist'},
                  {'at': 'hours',
                   'left': ['Low heat', 'listed hours'],
                   'reveal_at': ['lowest', 'drain'],
                   'right': ['High heat', 'half or less'],
                   'type': 'versus'}],
     'hashtags': ['giftoftheweek', 'wintergifts', 'giftideas'],
     'hook_emph': 'always cold',
     'hook_pattern': 'still_need',
     'hook_text': 'Gift for someone always cold',
     'question': 'Who on your list is always cold?',
     'script': "If you still need a gift for someone who's always cold, a rechargeable hand warmer is the one they'll keep "
               "in a coat pocket all winter. It's a small battery with a heating plate, usually with three heat levels, "
               'and it charges over USB-C, so no more single-use packets. The one thing to check is the hours claim: most '
               'listings quote run time on the lowest setting, and high heat can drain it in half that time or less. Look '
               'for a stated battery size and at least two heat levels. It suits commuters, dog walkers and anyone at an '
               'outdoor game, so',
     'series': 'Gift of the week',
     'slug': 'gift_of_week_hand_warmer',
     'tags': ['gifts for someone who is always cold',
              'rechargeable hand warmer',
              'winter gift ideas',
              'stocking stuffer ideas'],
     'title': 'Gifts for someone who is always cold: a rechargeable hand warmer (check the hours)'},
    {'captions': [],
     'footage_queries': ['aa batteries closeup',
                         'tv remote in hand',
                         'smart plug in wall outlet',
                         'lamp turning on living room',
                         'keys on table',
                         'christmas gift box'],
     'format': 'under_budget',
     'graphics': [{'at': 'classic',
                   'hold': 2,
                   'items': ['Rechargeable AAs', 'Smart plug', 'Key tracker'],
                   'reveal_at': ['rechargeable', 'plug', 'tracker'],
                   'title': 'Stop re-buying',
                   'type': 'checklist'}],
     'hashtags': ['giftideas', 'techgifts', 'christmasgifts'],
     'hook_emph': 're-buying',
     'hook_pattern': 'one_spec',
     'hook_text': 'What they keep re-buying',
     'question': 'What do you keep re-buying every few months?',
     'script': 'Gifts for someone who has everything get easier once you look at what they keep re-buying. Batteries are '
               'the classic: a set of rechargeable double-A cells with a charger can be reused hundreds of times, and '
               'remotes, controllers and toys all run on them. Next, a smart plug, which puts a lamp or a fan on a '
               'schedule from the phone, with no rewiring. Then a Bluetooth tracker on their keys, matched to their phone, '
               'so lost keys ring from an app. Each lands around fifteen to thirty bucks and fixes a small daily hassle, '
               "which is why, when you're stuck on a list,",
     'series': 'Before you buy',
     'slug': 'has_everything_rebuy_fixes',
     'tags': ['gifts for someone who has everything', 'practical gift ideas', 'gifts under 30', 'stocking stuffer ideas'],
     'title': 'Gifts for someone who has everything: fix what they keep re-buying',
     'two_part': {'id': 'haseverything', 'part': 2}},
    {'slug': 'new_phone_theft_settings',
         'series': 'New gadget setup',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-26',
         'two_part': {'id': 'newphone', 'part': 2},
         'title': 'New phone? 2 theft settings most people never turn on',
         'hook_text': 'New phone: 2 missed settings',
         'hook_emph': '2',
         'script': 'A thief with your passcode can lock you out of your whole account in minutes, unless two '
                   'settings are on. On iPhone, turn on Stolen Device Protection under Face ID and Passcode. Away '
                   'from familiar places, it adds a one-hour delay before anyone can change your Apple Account '
                   'password. On Android, turn on Theft Protection in your Google settings, which can lock the '
                   'screen if someone grabs the phone and runs. Then ask your carrier for a number lock, so nobody '
                   'can move your number to their SIM and get your text codes. So set both up today, because without '
                   'them,',
         'footage_queries': ['using phone on street', 'woman texting outdoors', 'typing on smartphone', 'man using phone city', 'sim card closeup', 'person on phone call'],
         'captions': [{'text': 'Carrier: ask for a number lock', 'at': 'carrier'}],
         'graphics': [{'type': 'versus',
                       'at': 'Stolen',
                       'left': ['iPhone', 'Stolen Device Protection'],
                       'right': ['Android', 'Theft Protection'],
                       'reveal_at': ['Stolen', 'Theft'],
                       'hold': 2}],
         'hashtags': ['newphone', 'phonesecurity', 'iphone'],
         'tags': ['new phone settings',
                  'stolen device protection',
                  'android theft protection',
                  'new iphone settings'],
         'question': 'Did your carrier ever tell you about a number lock?'},
    {'slug': 'old_iphone_trade_in_checks',
     'series': 'New gadget setup',
     'format': 'common_mistake',
     'hook_pattern': 'dont_until',
     'two_part': {'id': 'oldphone', 'part': 1},
     'title': "Don't trade in your old iPhone until you check these 3 things",
     'hook_text': "Don't trade it in yet",
     'hook_emph': "Don't",
     'script': "Don't trade in your old iPhone until you check three things, because two of them can hold you up "
               'at the counter. First, open Settings, General, About. If you see a message that says Finish '
               "Repair, do that first, because Apple won't take the phone until it's done. Second, make sure you "
               'know your Apple Account password. With Stolen Device Protection on, changing it at the store can '
               'mean a one-hour wait. Third, when you erase the phone, choose the option that erases the eSIM '
               'too. So before you drive over there,',
     'footage_queries': ['old iphone on table',
                         'smartphone settings screen',
                         'phone repair closeup',
                         'person typing password on phone',
                         'phone store customer',
                         'sim card closeup'],
     'captions': [],
     'graphics': [{'type': 'checklist',
                   'at': 'Repair',
                   'title': 'Before you go',
                   'items': ['No repair pending', 'Know your password', 'Erase the eSIM too'],
                   'reveal_at': ['Repair', 'password', 'eSIM']}],
     'hashtags': ['iphone', 'tradein', 'techtips'],
     'tags': ['trade in iphone',
              'what to do before trading in iphone',
              'sell old iphone',
              'erase iphone before trade in'],
     'question': 'Are you trading in your old phone, selling it or keeping it?'},
    {'slug': 'old_apple_watch_unpair',
     'series': 'New gadget setup',
     'format': 'common_mistake',
     'hook_pattern': 'dont_until',
     'two_part': {'id': 'oldphone', 'part': 2},
     'title': "Don't give away an old Apple Watch until you unpair it",
     'hook_text': 'Unpair the watch first',
     'hook_emph': 'Unpair',
     'script': "Don't give away an old Apple Watch until you unpair it from your iPhone, because erasing it on "
               "the watch isn't enough. Do it that way and Activation Lock stays on, so the next owner still "
               'needs your password. Open the Watch app on your iPhone instead, tap All Watches, tap the info '
               'button, then Unpair Apple Watch. Enter your Apple Account password, and that wipes the watch and '
               'removes the lock together. If it has a cellular plan, choose to remove it, then ask your carrier '
               'to cancel the billing. So while the old iPhone is still in your hand,',
     'footage_queries': ['apple watch closeup',
                         'smartwatch on wrist',
                         'person using iphone at table',
                         'smartwatch and phone',
                         'smartwatch on desk',
                         'person on phone call'],
     'captions': [],
     'graphics': [{'type': 'versus',
                   'at': 'Activation',
                   'left': ['Erase on watch', 'lock stays on'],
                   'right': ['Unpair on iPhone', 'lock comes off'],
                   'winner': 'right',
                   'dur': 4.5},
                  {'type': 'checklist',
                   'at': 'wipes',
                   'title': 'Unpairing does this',
                   'items': ['Wipes the watch', 'Removes the lock', 'Asks about cellular'],
                   'reveal_at': ['wipes', 'lock', 'cellular']}],
     'hashtags': ['applewatch', 'iphone', 'techtips'],
     'tags': ['unpair apple watch',
              'apple watch activation lock',
              'sell old apple watch',
              'reset apple watch for new owner'],
     'question': "Who's getting your old watch?"},
    {
        "slug": "old_iphone_photo_delete_sync",
        "series": "New gadget setup",
        "format": "common_mistake",
        "hook_pattern": "dont_until",
        "title": "Trading in an old iPhone? Don't delete your photos first",
        "hook_text": "Don't delete those photos yet",
        "hook_emph": "Don't",
        "script": (
            "Don't delete the photos on your old iPhone before you trade it in, because they can vanish from your new phone too. "
            "With iCloud Photos on, both phones share one library, so deleting a photo on one deletes it on both. "
            "Contacts and calendars synced with iCloud work the same way. "
            "Instead, check that everything shows up on the new phone, then use Erase All Content and Settings on the old one. "
            "That clears the phone and leaves iCloud alone. "
            "Already deleted some? Open Recently Deleted in Photos, because you have thirty days to get them back. "
            "So when you're cleaning out that old phone,"
        ),
        "footage_queries": [
            "scrolling photos on phone",
            "two smartphones on table",
            "photo gallery smartphone",
            "person using iphone at table",
            "smartphone settings screen",
            "looking at photos on phone",
            "old iphone on table",
        ],
        "captions": [],
        "graphics": [
            {"type": "checklist", "at": "library", "title": "Delete one, lose both", "style": "avoid",
             "items": ["Photos", "Contacts", "Calendars"],
             "reveal_at": ["library", "Contacts", "calendars"]},
            {"type": "versus", "at": "Erase", "left": ["Delete photos", "gone on both"],
             "right": ["Erase the phone", "iCloud stays"], "winner": "right", "dur": 4.5},
        ],
        "hashtags": ["iphone", "tradein", "techtips"],
        "tags": ["trade in old iphone", "delete photos from old iphone", "does deleting photos delete from icloud", "erase iphone before trade in"],
        "question": "Have you ever lost photos while switching phones?",
    },
    {
        "slug": "used_apple_watch_lock_check",
        "series": "Before you buy",
        "format": "before_you_buy",
        "hook_pattern": "dont_until",
        "title": "Don't buy a used Apple Watch until you check this lock",
        "hook_text": "Used watch? Pair it first",
        "hook_emph": "Pair it first",
        "script": (
            "Don't buy a used Apple Watch until you start pairing it with your iPhone, because a locked one "
            "is no use to you. If setup asks for the previous owner's password, Activation Lock is still on, "
            "and a reset won't clear it. If you see a passcode screen, it hasn't been erased yet. "
            "The seller can fix both from any browser. They sign in to Find Devices on iCloud, erase the watch, "
            "then remove it from their account. Buying online? Pick a seller who takes returns, and pair it "
            "the day it arrives. So even if the price looks great,"
        ),
        "footage_queries": ["smartwatch on desk", "apple watch closeup", "person using smartphone",
                            "person typing on laptop", "opening small package"],
        "captions": [],
        "graphics": [
            {"type": "versus", "at": "previous", "left": ["Locked", "asks for password"],
             "right": ["Unlocked", "pairs normally"], "winner": "right", "dur": 5},
            {"type": "checklist", "at": "seller", "title": "The seller can fix it",
             "items": ["Sign in to iCloud", "Erase the watch", "Remove it from account"],
             "reveal_at": ["sign", "erase", "account"]},
        ],
        "hashtags": ["applewatch", "buyingused", "techtips"],
        "tags": ["buying used apple watch", "used apple watch activation lock", "check apple watch activation lock",
                 "second hand apple watch"],
        "question": "Would you buy a used smartwatch?",
    },
    {'captions': [],
     'footage_queries': ['gift card in hand',
                         'christmas gift opening',
                         'online shopping on laptop',
                         'phone shopping app',
                         'drawer opening'],
     'format': 'quick_tip',
     'graphics': [{'at': 'redeemed',
                   'items': ['Open account', 'Redeem code', 'Toss the card'],
                   'reveal_at': ['redeemed', 'login', 'plastic'],
                   'title': 'Today',
                   'type': 'checklist'},
                  {'at': 'expire',
                   'from': 0,
                   'label': 'minimum before most US gift cards expire',
                   'to': 5,
                   'type': 'stat',
                   'unit': ' yrs'}],
     'hashtags': ['giftcard', 'moneytips', 'shoppingtips'],
     'hook_emph': 'Gift card',
     'hook_pattern': 'one_spec',
     'hook_text': 'Gift card in a drawer?',
     'post_from': '2026-12-26',
     'question': "What's the first thing you'd buy with a gift card?",
     'script': "A gift card in a drawer is cash you can lose, so load it into the store's account the day you open it. "
               "Once it's redeemed to your Amazon, Apple or Google account, the balance follows your login instead of a "
               "piece of plastic. And there's less rush than it feels: under US law, most store gift cards can't expire "
               'within five years of being activated. So skip the after-Christmas panic buying, keep the balance safe, '
               'and spend it when the thing you actually want drops in price, because',
     'series': 'Before you buy',
     'slug': 'gift_card_load_it_now',
     'tags': ['what to do with a gift card', 'gift card expire', 'amazon gift card', 'after christmas sales'],
     'title': 'Got a gift card? Load it to your account today, then wait for a real deal'},
    {'slug': 'holiday_return_window',
             'series': 'Before you buy',
             'format': 'before_you_buy',
             'hook_pattern': 'dont_until',
             'title': "Return it or keep it? Amazon gifts bought Nov 1 to Dec 31 can go back until Jan 31",
             'hook_text': 'Keep the box until Jan 31',
             'hook_emph': 'Jan 31',
             'script': "Don't toss that gift box until you check the return date. Most items bought on Amazon between "
                       'November first and December thirty-first can go back until January thirty-first. If you got a '
                       "gift you won't use, the buyer can start the return from their orders page, or you "
                       "can use Amazon's gift return page with the order number on the packing slip, usually for a gift "
                       'card. Some items get a shorter window or are final sale, so check before you count on it. '
                       'Keep the box and accessories, since many returns need them. And before the wrapping paper goes out,',
             'footage_queries': ['opening cardboard box',
                                 'package delivery doorstep',
                                 'online shopping laptop',
                                 'returning package',
                                 'cardboard box closeup',
                                 'calendar closeup'],
             'captions': [],
             'graphics': [{'type': 'specs',
                           'at': 'thirty-first',
                           'title': 'Amazon holiday returns',
                           'rows': [['Bought', 'Nov 1 - Dec 31'], ['Return by', 'Jan 31']],
                           'source': 'Amazon holiday return policy, 2026'},
                          {'type': 'checklist',
                           'at': 'shorter',
                           'title': 'Before you count on it',
                           'items': ['Check the window', 'Keep box + accessories'],
                           'reveal_at': ['shorter', 'accessories']}],
             'hashtags': ['shoppingtips', 'amazon', 'returns'],
             'tags': ['amazon return policy', 'amazon holiday return policy', 'return a gift amazon', 'amazon return deadline'],
             'question': 'Do you return gifts you won\'t use, or keep them?'},
    {
        "slug": "used_apple_watch_battery_health",
        "series": "Before you buy",
        "format": "before_you_buy",
        "hook_pattern": "dont_until",
        "title": "Used Apple Watch: don't pay until you see the battery number",
        "hook_text": "Used watch? See the battery",
        "hook_emph": "battery",
        "script": (
            "Don't pay for a used Apple Watch until you see its maximum capacity, the number that shows how worn "
            "the battery is. On the watch, open Settings, tap Battery, then Battery Health, and scroll down. "
            "A new battery starts at 100 percent. Under 80 is where AppleCare would replace it for free, but "
            "without that plan, the bill is yours. Buying online? Ask the seller for a photo of that screen before "
            "you send any money. If the number is low, ask for a lower price or keep looking. So once you've made "
            "sure the watch isn't locked,"
        ),
        "footage_queries": ["smartwatch screen", "smartwatch closeup", "smartwatch and phone",
                            "person using smartphone", "person typing on phone", "person texting on phone"],
        "captions": [],
        "graphics": [
            {"type": "checklist", "at": "Settings", "title": "On the watch",
             "items": ["Open Settings", "Battery Health", "Scroll to the number"],
             "reveal_at": ["Settings", "Health", "scroll"]},
            {"type": "versus", "at": "Under", "left": ["80% or more", "less worn"],
             "right": ["Under 80%", "plan for a new battery"], "winner": "left", "dur": 5},
        ],
        "hashtags": ["applewatch", "buyingused", "techtips"],
        "tags": ["used apple watch battery health", "buying used apple watch", "apple watch maximum capacity",
                 "second hand apple watch"],
        "question": "What battery number would make you walk away?",
    },
    {'slug': 'air_fryer_first_use',
         'series': 'Kitchen tech, decoded',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-26',
         'title': 'New air fryer smells like plastic? Run it empty for 10 minutes first',
         'hook_text': 'New air fryer? Run it empty',
         'hook_emph': 'empty',
         'script': ('A new air fryer often smells like plastic the first time, and most manuals say to run it empty for '
               'about ten minutes before you cook. Pull out the stickers and packing pieces first, including any '
               'cardboard under the basket. Wash the basket and tray in warm soapy water, dry them, then run it hot '
               'and empty with a window open. The smell is coating residue burning off, and it should fade after one'
               ' or two runs. Skip aerosol cooking sprays, since they can wear down the nonstick coating over time. '
               "If yours smells odd on day one, don't send it back:"),
         'footage_queries': ['kitchen countertop appliances',
                             'unboxing box on kitchen counter',
                             'washing dishes in sink',
                             'open kitchen window',
                             'cooking oil bottle in kitchen',
                             'french fries on plate'],
         'captions': [],
         'graphics': [{'type': 'steps',
                       'at': 'stickers',
                       'title': 'First use',
                       'items': ['Remove packing', 'Wash basket', 'Run empty 10 min'],
                       'reveal_at': ['stickers', 'Wash', 'empty']},
                      {'type': 'checklist',
                       'at': 'aerosol',
                       'title': 'Skip',
                       'style': 'avoid',
                       'items': ['Aerosol cooking spray']}],
         'hashtags': ['airfryer', 'kitchentech', 'cooking'],
         'tags': ['new air fryer first use', 'air fryer plastic smell', 'air fryer tips', 'how to use air fryer'],
         'question': "What's the first thing going in the air fryer?"},
    {'captions': [],
     'footage_queries': ['phone text message screen',
                         'person selling phone',
                         'smartphone verification code',
                         'typing on phone',
                         'handing over smartphone'],
     'format': 'security_tip',
     'graphics': [{'at': 'Marketplace',
                   'items': ['Buyer asks to verify', 'Code hits your phone', 'They take the account'],
                   'reveal_at': ['verify', 'triggers', 'Voice'],
                   'style': 'avoid',
                   'title': 'How it works',
                   'type': 'checklist'},
                  {'at': 'inside',
                   'items': ['Chat in the app', 'Pay in person', 'Never share codes'],
                   'reveal_at': ['inside', 'payment', 'text'],
                   'title': 'Stay safe',
                   'type': 'checklist'}],
     'hashtags': ['scamalert', 'cybersecurity', 'marketplace'],
     'hook_emph': 'code',
     'hook_pattern': 'dont_until',
     'hook_text': 'Never read back this code',
     'question': 'Has a buyer ever asked you for a code?',
     'script': 'If a buyer for your old phone asks you to read back a six-digit code, stop, because that code can unlock '
               "an account in your name. It's a common Marketplace scam: the buyer says they need to verify you're real, "
               'triggers a code to your number, and uses it to set up a Google Voice number or reset one of your logins. '
               'No real buyer needs a code. Keep the chat inside the app, take payment in person or through the platform, '
               "and don't move the chat to text. Lots of old phones get listed right after an upgrade, so",
     'series': 'Security in 30 seconds',
     'slug': 'marketplace_code_scam',
     'bet': 'A scam warning gets shared more than a buying tip.',
     'tags': ['facebook marketplace scam', 'google voice code scam', 'selling old phone safely', 'verification code scam'],
     'title': 'Selling your old phone? Never read a buyer this 6-digit code'},
    {'slug': 'hand_down_phone_signout',
     'bet': 'Old-device warnings still beat the usual once the holidays are over.',
         'series': 'Settings worth changing',
         'format': 'before_you_buy',
         'hook_pattern': 'dont_until',
         'title': "Don't hand down your old phone until you sign out, or it can lock",
         'hook_text': "Don't hand it down yet",
         'hook_emph': 'hand it down',
         'script': "Don't hand down your old phone until you sign out of your account, or the next person may get a locked brick. iPhones have Activation Lock, and Android has Factory Reset Protection. Both tie the phone to your account, even after a wipe. On iPhone, back up, then go to Settings, tap your name, sign out, and erase all content and settings. On Android, back up, remove your Google account under Settings, Accounts, then factory reset. Take out the SIM card or delete the eSIM too. The whole thing takes about ten minutes, so when you upgrade this year,",
         'footage_queries': ['old smartphone',
                             'person giving phone gift',
                             'smartphone settings screen',
                             'unboxing new smartphone',
                             'sim card tray',
                             'phone factory reset screen'],
         'captions': [],
         'graphics': [{'type': 'steps',
                       'at': 'back',
                       'title': 'iPhone',
                       'items': ['Back up', 'Sign out', 'Erase all content'],
                       'reveal_at': ['back', 'sign', 'erase'],
                       'hold': 1.0},
                      {'type': 'steps',
                       'at': 'google',
                       'title': 'Android',
                       'items': ['Remove Google account', 'Factory reset'],
                       'reveal_at': ['google', 'factory']}],
         'hashtags': ['iphone', 'android', 'techtips'],
         'tags': ['reset phone before giving away', 'factory reset protection', 'activation lock'],
         'question': "Who's getting your old phone this year?",
         'post_from': '2026-12-27'},
    {'slug': 'new_laptop_three_settings',
     'bet': "A don't-until opening beats a list intro on a setup video.",
         'series': 'New gadget setup',
         'format': 'quick_tip',
         'hook_pattern': 'dont_until',
         'post_from': '2026-12-29',
         'title': "Don't install anything on a new laptop until you change these 3 settings",
         'hook_text': "Don't install anything yet",
         'hook_emph': 'install',
         'script': ("Don't install a single app on a new laptop until you run every update. New laptops often ship months behind, and the first round can take an hour. Next, turn on the battery charge limit if it has one. Macs have Optimized Charging, and many Windows laptops from Lenovo, Asus and Dell can cap charging around eighty percent in their own app, which helps when it's plugged in all day. Then set up a backup: Time Machine on a Mac, or OneDrive or File History on Windows. Do all three before anything else, so"),
         'footage_queries': ['unboxing new laptop', 'opening laptop on desk', 'laptop screen loading', 'laptop plugged in charging on desk', 'laptop battery icon screen', 'external hard drive with laptop', 'backup hard drive on desk', 'typing on laptop keyboard'],
         'captions': [],
         'graphics': [{'type': 'checklist', 'at': 'behind', 'title': 'New laptop', 'items': ['Run updates', 'Charge limit', 'Backup'], 'reveal_at': ['behind', 'limit', 'backup']}],
         'hashtags': ['newlaptop', 'windows', 'macbook'],
         'tags': ['new laptop setup',
                  'new laptop settings',
                  'things to do with a new laptop',
                  'laptop battery charge limit'],
         'question': 'Is your new laptop a Mac or Windows?'},
    {'slug': 'airtag_setup_battery',
     'bet': 'One surprising fact can carry a video without a warning in the hook.',
         'series': 'New gadget setup',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-27',
         'title': "Got an AirTag? Some replacement batteries won't work in it",
         'hook_text': 'AirTag? Check the battery',
         'hook_emph': 'battery',
         'script': "Some coin batteries with a bitter coating won't work in an AirTag, which matters when the first "
                   'one dies after a year or so. AirTag takes a coin battery, and Apple notes that coated versions '
                   'may not make contact. Setup is quick: pull the tab, hold it near your iPhone, and give it a '
                   'name. If a bag goes missing on a flight, Share Item Location in the Find My app sends a link '
                   'that some airlines accept. And it only works with iPhone or iPad, so Android users need a '
                   "tracker made for Google's Find Hub. So when it's time to swap the battery,",
         'footage_queries': ['keys on keychain',
                             'suitcase at airport',
                             'airport baggage claim',
                             'iphone in hand',
                             'coin battery closeup',
                             'person packing suitcase'],
         'captions': [{'text': 'CR2032, without a bitter coating', 'at': 'coated'}],
         'graphics': [{'type': 'steps',
                       'at': 'tab',
                       'title': 'AirTag setup',
                       'items': ['Pull the tab', 'Hold near iPhone', 'Give it a name'],
                       'reveal_at': ['tab', 'near', 'name']}],
         'hashtags': ['airtag', 'iphone', 'travel'],
         'tags': ['airtag setup', 'airtag battery', 'airtag battery replacement', 'new airtag'],
         'question': "What's your AirTag on: keys, wallet or luggage?"},
    {'slug': 'router_end_of_life_check',
     'bet': 'People will look up a date on something they already own.',
     'series': 'Security in 30 seconds',
     'format': 'red_flag',
     'hook_pattern': 'dont_until',
     'title': "Don't trust an old Wi-Fi router until you look up this date",
     'hook_text': 'Old router? Check this date',
     'hook_emph': 'this date',
     'script': "Don't trust an old Wi-Fi router until you look up one date: when its maker stopped updating it. "
               'After that, new security holes never get fixed. In 2025 the FBI warned that criminals were '
               'taking over routers like that and hiding their own traffic behind them, and said models from '
               '2010 or earlier have likely lost support. Find the model number on the label, then search it '
               'with the words end of life. Still supported? Install the latest firmware and turn off remote '
               "management. If it isn't, replace it. Everything in your house goes online through that box, so",
     'footage_queries': ['wifi router on desk', 'wifi router closeup', 'fiber optic lights', 'person typing on laptop', 'laptop on couch at home', 'working on laptop at home', 'person using phone on couch'],
     'captions': [],
     'graphics': [{'type': 'specs',
                   'at': 'FBI',
                   'title': 'FBI router alert',
                   'rows': [['Issued', 'May 2025'], ['Risky age', '2010 or older']],
                   'source': 'source: FBI IC3 alert, May 7, 2025',
                   'reveal_at': ['FBI', 'earlier']},
                  {'type': 'checklist',
                   'at': 'supported',
                   'title': 'Still supported?',
                   'items': ['Update the firmware', 'Remote access off'],
                   'reveal_at': ['firmware', 'remote']}],
     'hashtags': ['wifi', 'router', 'cybersecurity'],
     'tags': ['wifi router', 'router end of life', 'when to replace router', 'router security'],
     'question': 'How old is your router?'},
    {'slug': 'old_airpods_find_my_lock',
     'bet': 'The unpair-first warning that worked for the Apple Watch works for AirPods too.',
     'series': 'New gadget setup',
     'format': 'common_mistake',
     'hook_pattern': 'dont_until',
     'title': "Don't give away old AirPods until you remove them from Find My",
     'hook_text': 'Unlink your AirPods first',
     'hook_emph': 'Unlink',
     # checked Dec 31 2026: support.apple.com/en-us/102620 and /118531
     'script': ("Don't give away your old AirPods until you remove them from Find My, because a reset doesn't unlink "
                "them. Apple calls it Find My Lock. While it's on, the next owner can't pair them with their own "
                'account, and Apple says it can\'t take the lock off for you. On your iPhone, open Find My, tap '
                'Devices, pick your AirPods, open the details, and tap Remove This Device. No iPhone nearby? Sign in '
                'to Find My on the iCloud website and remove them there. '
                'So before you hand over that little white case,'),
     'footage_queries': ['wireless earbuds case closeup',
                         'white wireless earbuds',
                         'person putting in wireless earbuds',
                         'person using iphone at table',
                         'typing on laptop keyboard',
                         'cleaning earbuds',
                         'person giving small gift'],
     'captions': [],
     'graphics': [{'type': 'versus',
                   'at': 'Lock',
                   'left': ['Reset only', 'lock stays on'],
                   'right': ['Remove in Find My', 'lock comes off'],
                   'winner': 'right',
                   'dur': 4.5},
                  {'type': 'checklist',
                   'at': 'Devices',
                   'title': 'In Find My',
                   'items': ['Tap Devices', 'Pick your AirPods', 'Remove This Device'],
                   'reveal_at': ['Devices', 'pick', 'Remove'],
                   'hold': 1.8}],
     'hashtags': ['airpods', 'iphone', 'techtips'],
     'tags': ['remove airpods from find my', 'sell old airpods', 'airpods find my lock', 'reset airpods for new owner'],
     'question': 'Who gets your old AirPods when you upgrade?'},
    {'captions': [{'at': 'Filmmaker', 'text': 'Shortcut: Filmmaker Mode'}],
     'footage_queries': ['tv remote in hand', 'watching movie on tv', 'living room tv', 'sports on television', 'family watching tv', 'couple watching television', 'flat screen tv on wall'],
     'format': 'quick_tip',
     'graphics': [{'at': 'brand',
                   'reveal_at': ['Samsung', 'LG', 'Sony'],
                   'rows': [['Samsung', 'Clarity'], ['LG', 'TruMotion'], ['Sony', 'Motionflow']],
                   'source': 'Samsung / LG / Sony TV menus',
                   'title': 'Where it hides',
                   'type': 'specs'}],
     'hashtags': ['newtv', 'tvsettings', 'techtips'],
     'hook_emph': 'New TV',
     'hook_pattern': 'one_spec',
     'hook_text': 'New TV? One setting first',
     'post_from': '2026-12-26',
     'question': 'Did you get a new TV this year?',
     'script': ("Most new TVs ship with motion smoothing turned on, and it's why movies can look like a cheap soap "
               'opera. The TV invents extra frames between the real ones, which helps sports but makes film look '
               'sped up and plastic. Every brand hides it under its own name: Samsung calls it Picture Clarity or '
               'Auto Motion Plus, LG uses TruMotion, and Sony uses Motionflow. The fast route is Filmmaker Mode, a '
               'picture preset on many newer TVs that turns it off in one step. Keep it for sports if you like it. '
               "And if tonight's movie looks strangely smooth, nothing's broken. It's just that"),
     'series': 'Settings worth changing',
     'slug': 'new_tv_motion_smoothing',
     'bet': 'Naming a problem people have seen works without a price or a warning.',
     'tags': ['new tv settings', 'turn off motion smoothing', 'soap opera effect', 'filmmaker mode'],
     'title': 'New TV? Turn off motion smoothing before your first movie'},
    {'slug': 'old_laptop_erase_before_selling',
     'bet': 'Hand-off warnings work for laptops, not just phones and watches.',
     'series': 'New gadget setup',
     'format': 'common_mistake',
     'hook_pattern': 'dont_until',
     'title': "Don't sell your old laptop until you erase it with this setting",
     'hook_text': "Don't sell that laptop yet",
     'hook_emph': "Don't sell",
     # checked Dec 31 2026: support.apple.com/en-us/102664 and /102541, Microsoft "Reset your PC"
     'script': ("Don't sell your old laptop until you run its built-in erase, because deleting your files isn't enough. "
                'Back up first. On Windows 11, open Settings, System, Recovery, and choose Reset PC. Pick Remove '
                'everything, then turn on Clean data, which Microsoft recommends when you sell or donate. On most Macs '
                'from the last several years, turn off Find My first, so Activation Lock can\'t block the next owner. '
                'Then open System Settings, General, Transfer or Reset, and choose Erase All Content and Settings. '
                'So before you post that listing,'),
     'footage_queries': ['old laptop on desk',
                         'closing laptop on desk',
                         'external hard drive with laptop',
                         'typing on laptop keyboard',
                         'laptop screen loading',
                         'person using macbook',
                         'handing over laptop'],
     'captions': [],
     'graphics': [{'type': 'checklist',
                   'at': 'Recovery',
                   'title': 'Windows 11',
                   'items': ['Reset PC', 'Remove everything', 'Clean data: on'],
                   'reveal_at': ['Reset', 'everything', 'Clean']},
                  {'type': 'checklist',
                   'at': 'Macs',
                   'title': 'Mac',
                   'items': ['Find My: off', 'Transfer or Reset', 'Erase All Content'],
                   'reveal_at': ['Find', 'Transfer', 'Erase']}],
     'hashtags': ['laptop', 'windows11', 'macbook'],
     'tags': ['erase laptop before selling', 'reset windows 11 before selling', 'erase mac before selling',
              'sell old laptop'],
     'question': 'Do you sell your old laptop, hand it down or keep it?'},
    {'slug': 'instant_pot_water_test',
     'bet': 'Kitchen setup holds viewers as well as kitchen buying advice.',
         'series': 'Kitchen tech, decoded',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-28',
         'title': 'New Instant Pot? Do the water test before your first recipe',
         'hook_text': 'Instant Pot? Water test first',
         'hook_emph': 'Water test',
         'script': 'Before the first recipe, a new Instant Pot needs a test run with just water, and it shows you '
                   'how the lid works with no food at risk. Pour in three cups of water, lock the lid, set the valve '
                   'to sealing, and pressure cook for about five minutes. Coming up to pressure often takes ten '
                   'minutes or more, which is why recipe times look shorter than they are. When it beeps, turn the '
                   "valve to venting with a spoon, not your hand. The float valve drops when it's safe to open. So "
                   'when it comes out of the box,',
         'footage_queries': ['steam rising from cooking pot',
                             'pouring water into pot',
                             'pressure cooker on kitchen counter',
                             'stirring soup in pot',
                             'family dinner table'],
         'captions': [{'text': 'Vent with a spoon, not a hand', 'at': 'spoon'}],
         'graphics': [{'type': 'steps',
                       'at': 'Pour',
                       'title': 'Water test',
                       'items': ['3 cups water', 'Valve: sealing', 'Pressure cook 5 min'],
                       'reveal_at': ['Pour', 'sealing', 'five']},
                      {'type': 'stat',
                       'at': 'shorter',
                       'from': 0,
                       'to': 10,
                       'unit': ' min',
                       'label': 'just to reach pressure'}],
         'hashtags': ['instantpot', 'kitchentech', 'cooking'],
         'tags': ['instant pot water test', 'new instant pot', 'instant pot first use', 'instant pot tips'],
         'question': "What's the first recipe going in it?"},
    {'slug': 'kindle_library_books',
     'bet': 'Free beats a warning for getting saves.',
         'series': 'New gadget setup',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-28',
         'title': 'Got a Kindle? Free library books are the first thing to set up',
         'hook_text': 'Kindle? Free library books',
         'hook_emph': 'Free',
         'script': ('A new Kindle can borrow free ebooks from your local library, and most people never set it up. Get '
               'the Libby app, add your library card, and borrow a book. In the US, most titles show a Read with '
               'Kindle option, which sends the loan to your Kindle through Amazon. Popular books have waitlists, so '
               "place holds on a few at once. Next, find your Send to Kindle email in Amazon's device settings, so "
               'you can email documents to it. And if it shows lock screen ads, removing them later costs about '
               'twenty bucks. So find your library card before you pay for an ebook, since'),
         'footage_queries': ['reading ebook reader',
                             'library bookshelves',
                             'person reading on couch',
                             'person using phone app',
                             'email on laptop',
                             'reading in bed with lamp'],
         'captions': [{'text': 'Place holds on a few at once', 'at': 'holds'}],
         'graphics': [{'type': 'steps',
                       'at': 'Libby',
                       'title': 'Free library books',
                       'items': ['Libby app', 'Library card', 'Read with Kindle'],
                       'reveal_at': ['Libby', 'card', 'Read']},
                      {'type': 'checklist',
                       'at': 'ads',
                       'title': 'Lock screen ads',
                       'items': ['Remove later: ~$20']}],
         'hashtags': ['kindle', 'books', 'reading'],
         'tags': ['new kindle setup', 'kindle library books', 'libby kindle', 'kindle tips'],
         'question': "What's the first book going on the new Kindle?"},
    {'slug': 'new_earbuds_fit_test',
     'bet': "Don't-until works for fixing something, not just for buying.",
         'series': 'New gadget setup',
         'format': 'quick_tip',
         'hook_pattern': 'dont_until',
         'post_from': '2026-12-30',
         'title': "Don't return new earbuds until you try every ear tip size",
         'hook_text': "Don't return earbuds yet",
         'hook_emph': 'earbuds',
         'script': ("Don't return new earbuds that sound thin until you try every ear tip in the box. A lot of them just have the wrong size on. The medium tips come installed, and they don't fit everyone. AirPods Pro have an Ear Tip Fit Test in their settings, and the Samsung and Sony apps have a similar fit check. Try each size, and it's normal to need a different size in each ear. Then update the firmware in the companion app, because updates often improve noise cancelling and the connection. A good seal is where most of the bass comes from, so"),
         'footage_queries': ['wireless earbuds closeup',
                             'person putting in earbuds',
                             'earbuds charging case open',
                             'person listening to music on train',
                             'phone settings screen'],
         'captions': [{'text': 'Different size per ear is normal', 'at': 'normal'}],
         'graphics': [{'type': 'specs', 'at': 'AirPods', 'title': 'Where the fit check is', 'rows': [['AirPods Pro', 'Settings'], ['Samsung', 'in the app'], ['Sony', 'in the app']], 'reveal_at': ['AirPods', 'Samsung', 'Sony'], 'source': 'Apple / Samsung / Sony support pages'}, {'type': 'checklist', 'at': 'Fit', 'title': 'Before you return them', 'items': ['Try every tip size', 'Update firmware'], 'reveal_at': ['size', 'firmware']}],
         'hashtags': ['earbuds', 'airpods', 'audio'],
         'tags': ['new earbuds setup', 'ear tip fit test', 'airpods pro fit test', 'earbuds sound bad'],
         'question': 'Which tip size ended up fitting you?'},
    {'slug': 'used_apple_watch_update_cutoff',
     'bet': 'The Apple Watch topic still pulls after a break of over a week.',
         'series': 'Before you buy',
         'format': 'before_you_buy',
         'hook_pattern': 'dont_until',
         'title': "Don't buy a used Apple Watch until you check it still gets updates",
         'hook_text': 'Used watch? Check the series',
         'hook_emph': 'series',
         'script': ("Don't buy a used Apple Watch until you know which series it is, because some stopped getting new "
                    'versions. watchOS 27 needs a Series 9 or later, an Ultra 2 or later, or an SE 3. A Series 8 '
                    "still works fine, but it misses the new features, so it shouldn't cost close to what a Series 9 "
                    'does. Sellers mix up the names, so ask for a photo of the About screen. On the watch, open '
                    "Settings, tap General, then About, and look for the model name. You'll also need an iPhone 11 "
                    'or newer to run the latest version. So before you jump on a cheap listing,'),
         'footage_queries': ['smartwatch closeup',
                             'using a smartwatch',
                             'man using smartwatch',
                             'apple watch',
                             'person typing on phone',
                             'person holding iphone',
                             'person shopping online on phone'],
         'captions': [],
         'graphics': [{'type': 'checklist',
                       'at': 'needs',
                       'title': 'Gets watchOS 27',
                       'items': ['Series 9 or later', 'Ultra 2 or later', 'SE 3'],
                       'reveal_at': ['Series', 'Ultra', 'SE']},
                      {'type': 'versus',
                       'at': 'misses',
                       'left': ['Series 8', 'no new features'],
                       'right': ['Series 9', 'gets watchOS 27'],
                       'winner': 'right',
                       'dur': 4.2},
                      {'type': 'checklist',
                       'at': 'Settings',
                       'title': 'On the watch',
                       'items': ['Open Settings', 'Tap General', 'Tap About'],
                       'reveal_at': ['Settings', 'General', 'About']}],
         'hashtags': ['applewatch', 'buyingused', 'techtips'],
         'tags': ['buying used apple watch', 'which apple watch still gets updates', 'watchos 27 compatibility', 'used apple watch series 8'],
         'question': 'Which series are you wearing right now?'},
    {'slug': 'trade_in_credit_vs_cash',
             'series': 'Before you buy',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': 'Phone trade-in deals: $800 in bill credits vs cash up front',
             'hook_text': '$800 trade-in? Read the terms',
             'hook_emph': '$800',
             'script': ("An eight-hundred-dollar trade-in offer from a carrier usually isn't eight hundred dollars up front. "
               'Most carrier deals pay it as monthly bill credits over twenty-four to thirty-six months, and if you '
               'switch carriers or pay off the phone early, the remaining credits often stop. Many also require a '
               "specific plan. A cash buyer or the phone maker's own trade-in pays less on paper, but it pays once, "
               'with no strings. So compare the two by asking one thing: what do I get if I leave in a year? Ask '
               'that before you hand over your old phone, since'),
             'footage_queries': ['smartphone in hand',
                                 'phone store',
                                 'new phone unboxing',
                                 'old smartphone on table',
                                 'person using smartphone at home',
                                 'signing contract'],
             'captions': [{'text': 'Leave early = credits stop', 'at': 'remaining'}],
             'graphics': [{'type': 'versus',
                           'at': 'monthly',
                           'left': ['Carrier credit', 'over 24-36 months'],
                           'right': ['Cash trade-in', 'paid once'],
                           'dur': 4.5}],
             'hashtags': ['smartphone', 'iphone', 'techtips'],
             'tags': ['phone trade in deal', 'carrier trade in credit', 'trade in iphone'],
             'question': 'Did you trade in your last phone or sell it?'},
    {'captions': [],
     'footage_queries': ['holding iphone close up', 'iphone on table closeup',
                         'unboxing new phone',
                         'phone battery settings screen',
                         'macbook on desk',
                         'online shopping on laptop'],
     'format': 'comparison',
     'graphics': [{'at': 'battery',
                   'left': ['Apple refurb', 'new battery + shell'],
                   'reveal_at': ['battery', 'renewed'],
                   'right': ['Random renewed', 'depends on seller'],
                   'type': 'versus',
                   'winner': 'left'},
                  {'at': 'minimum',
                   'items': ['Battery 80%+', '90-day returns'],
                   'reveal_at': ['minimum', 'return'],
                   'title': 'Before you buy renewed',
                   'type': 'checklist'}],
     'hashtags': ['iphone', 'refurbished', 'techtips'],
     'hook_emph': '15%',
     'hook_pattern': 'price_vs',
     'hook_text': 'Refurb vs new: 15% off',
     'question': 'Would you buy a refurbished phone?',
     'script': "Apple's certified refurbished store sells iPhones, iPads and Macs with the same one-year warranty as new, "
               'usually for around fifteen percent less. Refurbished iPhones from Apple get a new battery and a new outer '
               'shell, and each one is tested and ships in a fresh box. A random renewed listing is different: battery '
               'health and the warranty depend on the seller. So check for a stated battery minimum, like eighty percent '
               "or higher, and at least a ninety-day return window. If you're turning gift money into a phone or a laptop, "
               'before you pay full price,',
     'series': 'Before you buy',
     'slug': 'certified_refurb_vs_new',
     'tags': ['refurbished iphone worth it', 'apple certified refurbished', 'refurbished vs new', 'renewed iphone'],
     'title': "Refurbished vs new iPhone: what Apple's refurb store actually gives you"},
    {'affiliate': {'product_name': 'portable induction cooktop', 'search_term': 'portable induction cooktop 1800W'},
     'captions': [],
     'footage_queries': ['induction cooktop cooking', 'cooking on glass cooktop', 'pan on electric stove', 'cast iron skillet', 'stainless steel pot', 'cookware on kitchen counter', 'boiling water in pot', 'cooking pancakes in pan'],
     'format': 'before_you_buy',
     'graphics': [{'at': 'cast',
                   'left': ['Works', 'cast iron, steel'],
                   'reveal_at': ['cast', 'aluminum'],
                   'right': ['Usually not', 'aluminum, copper'],
                   'type': 'versus',
                   'winner': 'left'},
                  {'at': 'portable',
                   'items': ['Normal outlet', 'Fast boil', 'Cooler top'],
                   'reveal_at': ['outlet', 'boils', 'cooler'],
                   'title': 'Portable burner',
                   'type': 'checklist'}],
     'hashtags': ['kitchentech', 'induction', 'cooking'],
     'hook_emph': 'induction',
     'hook_pattern': 'dont_until',
     'hook_text': "Don't buy induction yet",
     'question': 'Gas, electric or induction at your place?',
     'script': "Don't buy an induction cooktop until you try a fridge magnet on your pans. If it sticks to the bottom, the pan should work. Induction heats the pan itself with a magnetic field, so it needs cookware a magnet grabs: cast iron, most stainless steel and enameled steel. Aluminum, copper and glass usually do nothing unless the base is marked induction-ready. A single portable burner plugs into a normal outlet, boils water quickly, and the glass top stays much cooler than a gas flame. If the magnet slides off, you'll need new pans too, so",
     'series': 'Kitchen tech, decoded',
     'slug': 'induction_cooktop_magnet_test',
     'tags': ['induction cooktop', 'portable induction cooktop', 'induction compatible pans', 'kitchen gadgets'],
     'title': "Don't buy an induction cooktop until you do the fridge magnet test"},
    {'slug': 'airpods4_anc_worth_it',
             'series': 'Before you buy',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': 'AirPods 4 vs AirPods 4 with noise cancelling: what the extra $50 buys',
             'hook_text': '$50 more AirPods: worth it?',
             'hook_emph': '$50',
             'script': 'AirPods 4 with noise cancelling cost about fifty bucks more than regular AirPods 4, and noise '
                       'cancelling is only part of what that buys. The pricier pair adds transparency mode, wireless '
                       "charging, and a speaker in the case, so Find My can make it chirp when it's lost in the couch. "
                       'The catch: both have an open fit with no silicone tips, so the noise cancelling is milder than '
                       "on AirPods Pro, which seal the ear. For flights or a loud train, the Pro's seal does more. For a "
                       "quiet office, the regular pair is plenty. So before you pick, think about where they'll wear "
                       'them, because',
             'footage_queries': ['wireless earbuds closeup',
                                 'person on train with earbuds',
                                 'airplane cabin',
                                 'office desk working',
                                 'couch cushions living room',
                                 'earbuds charging case'],
             'captions': [],
             'graphics': [{'type': 'checklist',
                           'at': 'transparency',
                           'title': 'The extra $50 also adds',
                           'items': ['Transparency mode', 'Wireless charging', 'Case speaker'],
                           'reveal_at': ['transparency', 'wireless', 'speaker']},
                          {'type': 'versus',
                           'at': 'flights',
                           'left': ['Flights', 'AirPods Pro'],
                           'right': ['Quiet office', 'regular AirPods 4'],
                           'reveal_at': ['flights', 'office']}],
             'hashtags': ['airpods', 'earbuds', 'techtips'],
             'tags': ['airpods 4 vs airpods 4 anc', 'airpods 4 noise cancelling', 'airpods 4 vs pro', 'airpods 4 worth it'],
             'question': 'Where do you use your earbuds most?'},
    {'affiliate': {'product_name': 'thermal carafe coffee maker',
                   'search_term': 'thermal carafe coffee maker SCA certified'},
     'captions': [],
     'footage_queries': ['drip coffee maker brewing',
                         'glass coffee pot',
                         'pouring coffee into mug',
                         'stainless steel coffee carafe',
                         'morning coffee kitchen'],
     'format': 'comparison',
     'graphics': [{'at': 'bitter',
                   'left': ['Glass + burner', 'keeps cooking'],
                   'reveal_at': ['bitter', 'vacuum'],
                   'right': ['Thermal', 'stays hot, no burner'],
                   'type': 'versus',
                   'winner': 'right'},
                  {'at': 'SCA',
                   'rows': [['Glass + burner', 'base'], ['Thermal', '+$20-40']],
                   'source': 'typical store listings',
                   'title': 'Price gap',
                   'type': 'specs'}],
     'hashtags': ['coffee', 'kitchentech', 'coffeemaker'],
     'hook_emph': 'thermal',
     'hook_pattern': 'price_vs',
     'hook_text': 'Glass vs thermal carafe',
     'question': 'How long does your pot sit on the warmer?',
     'script': 'A coffee maker with a glass carafe keeps coffee hot with a burner underneath, and that burner keeps '
               'cooking it, so the second hour tastes bitter. A thermal carafe is a steel vacuum jug with no burner, so '
               'the coffee stays hot for a few hours without changing taste. It usually adds about twenty to forty bucks. '
               'For better brewing, look for the SCA certified badge, which means the machine was tested to brew within a '
               'set temperature and time range. One cup a day? Glass is fine. But if your pot sits on the warmer all '
               'morning,',
     'series': 'Kitchen tech, decoded',
     'slug': 'thermal_vs_glass_carafe',
     'tags': ['thermal carafe coffee maker',
              'best drip coffee maker',
              'glass vs thermal carafe',
              'why does my coffee taste burnt'],
     'title': 'Glass vs thermal carafe coffee maker: why the second hour tastes burnt'},
    {'slug': 'headphone_battery_anc_on',
             'series': 'Before you buy',
             'affiliate': {'product_name': 'Soundcore Q20i noise cancelling headphones',
                           'search_term': 'Soundcore Life Q20i headphones'},
             'format': 'before_you_buy',
             'hook_pattern': 'dont_until',
             'title': "Don't buy headphones for battery life until you check the ANC number",
             'hook_text': "Don't trust '60 hours' yet",
             'hook_emph': "'60 hours'",
             'script': ("Don't buy headphones for the battery life until you find the number with noise cancelling on. The big one on the box is usually with it off. One popular Soundcore pair is rated for sixty hours, but forty with noise cancelling on. Sony's XM5 drops from forty to thirty. Noise cancelling runs microphones and processing the whole time, and that costs power. So go by the smaller number in the specs. That's what you'll actually get on a flight or a commute. Check for fast charging too, where a few minutes plugged in adds hours. So when two boxes claim the same hours,"),
             'footage_queries': ['over ear headphones closeup',
                                 'man wearing headphones on train',
                                 'airplane passenger with headphones',
                                 'charging headphones cable',
                                 'headphones on desk'],
             'captions': [],
             'graphics': [{'type': 'specs',
                           'at': 'popular',
                           'title': 'Rated battery',
                           'rows': [['Q20i, ANC off', '60 h'], ['Q20i, ANC on', '40 h'], ['XM5, ANC on', '30 h']],
                           'reveal_at': ['sixty', 'forty', 'thirty'],
                           'highlight': 1,
                           'source': 'source: Anker and Sony spec sheets',
                           'hold': 2},
                          {'type': 'checklist',
                           'at': 'smaller',
                           'title': 'Read the box for',
                           'items': ['Hours with ANC on', 'Fast charging'],
                           'reveal_at': ['smaller', 'fast'],
                           'hold': 2}],
             'hashtags': ['headphones', 'audio', 'techtips'],
             'tags': ['headphone battery life', 'noise cancelling headphones', 'noise cancelling battery'],
             'question': 'Over-ear or earbuds for your commute?'},
    {'affiliate': {'product_name': '65W 2-port USB-C GaN charger', 'search_term': '65W USB-C GaN charger 2 port'},
     'captions': [{'at': 'chart', 'text': 'Check the split chart'}],
     'footage_queries': ['phone charger plugged in',
                         'usb c charger closeup',
                         'laptop charging on desk',
                         'tablet charging',
                         'phone charging on desk'],
     'format': 'comparison',
     'graphics': [{'at': 'laptops',
                   'reveal_at': ['laptops', 'phones'],
                   'rows': [['Phones', '20-45W'], ['Thin laptops', '~65W']],
                   'source': 'USB-C Power Delivery / maker specs',
                   'title': 'Typical draw',
                   'type': 'specs'},
                  {'at': 'catch',
                   'left': ['One device', 'full 65W'],
                   'reveal_at': ['catch', 'splits'],
                   'right': ['Two devices', 'watts split'],
                   'type': 'versus'}],
     'hashtags': ['usbc', 'charger', 'techtips'],
     'hook_emph': '65W',
     'hook_pattern': 'price_vs',
     'hook_text': '20W vs 65W charger',
     'question': 'How many charger bricks are in your bag right now?',
     'script': ("A sixty-five watt charger won't overload a phone that only takes twenty, because USB-C Power "
               'Delivery lets the phone ask for what it can handle. So one bigger charger can replace the phone '
               'brick, the tablet brick and often the laptop brick. Most thin laptops charge fine on sixty-five '
               'watts, while phones take about twenty to forty-five. The catch is two ports: plug in two devices and'
               ' the sixty-five usually splits, so the laptop charges slower while the phone is on. Check the split '
               'chart in the listing. One good charger can replace a drawer of little bricks, and'),
     'series': 'Charging, decoded',
     'slug': 'one_65w_charger_for_all',
     'tags': ['65w charger for phone', 'is a bigger charger safe', 'usb c charger', 'laptop and phone charger'],
     'title': "20W vs 65W charger: a bigger charger won't hurt your phone"},
    {'slug': 'rice_cooker_25_vs_150',
             'series': 'Kitchen tech, decoded',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': '$25 vs $150 rice cooker: what fuzzy logic actually does',
             'hook_text': '$25 vs $150 rice cooker',
             'hook_emph': '$150',
             'script': ('A twenty-five-buck rice cooker makes good white rice, because it simply switches to warm once the '
               'water is absorbed. The pricier models use a chip, often called fuzzy logic, to adjust heat as they '
               'cook. That helps with brown rice, sushi rice and porridge, and keeps rice from drying out on warm '
               'for hours. Some top models heat with induction, warming the whole pot instead of just the bottom. So'
               ' it comes down to what they cook. White rice a few times a week: the basic one is fine. Brown rice, '
               "or rice held warm all evening: that's what the extra buys. If white rice is most of what you make, "
               'save your money:'),
             'footage_queries': ['bowl of rice steaming', 'cooking rice', 'rice cooker', 'brown rice bowl', 'sushi rolling', 'steamed rice spoon', 'cooking dinner in kitchen', 'family dinner table'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'chip',
                           'left': ['Basic', 'white rice, shuts off'],
                           'right': ['Fuzzy logic', 'brown, sushi, long warm'],
                           'reveal_at': ['warm', 'chip']},
                          {'type': 'checklist',
                           'at': 'White',
                           'title': 'Pick by what they cook',
                           'items': ['White rice: basic', 'Brown rice: pricier'],
                           'reveal_at': ['white', 'brown']}],
             'hashtags': ['ricecooker', 'kitchentech', 'cooking'],
             'tags': ['rice cooker', 'fuzzy logic rice cooker', 'best rice cooker', 'cheap vs expensive rice cooker'],
             'question': 'White rice or brown rice at your place?'},
    {'slug': 'car_charger_watts',
             'series': 'Charging, decoded',
             'format': 'before_you_buy',
             'hook_pattern': 'one_spec',
             'title': "Car charger: 'fast' can mean 12 watts. Check for this label",
             'hook_text': "'Fast' can mean 12W",
             'hook_emph': '12W',
             'script': 'A car charger labeled fast can still put out as little as twelve watts, which barely keeps up '
                       'with navigation. Look for USB-C with Power Delivery and a watt number on the label. Twenty watts '
                       'fast-charges most iPhones, and recent Samsung phones can use twenty-five to forty-five. On a '
                       'two-port charger, the number on the box is often the total, so it gets split when both ports are '
                       'in use. And the USB ports built into older dashboards often give five to seven and a half watts, '
                       'which is why a phone can lose charge while plugged in. So before your next road trip on a dying '
                       'phone,',
             'footage_queries': ['car dashboard phone navigation',
                                 'driving car highway',
                                 'phone in car mount',
                                 'road trip car',
                                 'phone battery low',
                                 'gps navigation phone'],
             'captions': [{'text': 'Two ports? Watts get split', 'at': 'two-port'}],
             'graphics': [{'type': 'specs',
                           'at': 'iPhones',
                           'title': 'Watts that matter',
                           'rows': [['Most iPhones', '20W'], ['Recent Samsung', '25-45W'], ['Old dash USB', '5-7.5W']],
                           'reveal_at': ['iPhones', 'Samsung', 'dashboards'],
                           'source': 'Apple / Samsung charging specs'}],
             'hashtags': ['carcharger', 'fastcharging', 'techtips'],
             'tags': ['best car charger', 'usb c car charger', 'fast car charger iphone', 'road trip tech'],
             'question': "Does your phone gain or lose charge on the car's built-in USB port?",
             'affiliate': {'product_name': 'dual-port USB-C PD car charger',
                           'search_term': 'usb c pd car charger 2 port 45w'}},
    {'slug': 'tv_size_black_friday',
             'series': 'Before you buy',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': '55 vs 65 inch TV: measure your couch distance first',
             'hook_text': '55 vs 65 inch TV: measure',
             'hook_emph': '65',
             'script': 'Whether a sixty-five-inch TV is too big depends on one measurement: how far your couch is from '
                       'the screen. For four K, a common guideline is to sit about one to one and a half times the '
                       'screen size away. So a fifty-five-inch TV fits about four and a half to seven feet, and a '
                       'sixty-five fits roughly five and a half to eight. Sit much farther back and the extra detail is '
                       'hard to see. During big sales the price gap between those two sizes is often smaller than '
                       'people expect, so measure before you shop. Grab a tape measure tonight, because',
             'footage_queries': ['living room tv',
                                 'couch living room',
                                 'tape measure',
                                 'watching tv on couch',
                                 'tv store display',
                                 'family watching tv'],
             'captions': [{'text': 'Measure couch to screen', 'at': 'measure'}],
             'graphics': [{'type': 'specs',
                           'at': 'guideline',
                           'title': '4K viewing distance',
                           'rows': [['55-inch', '4.5-7 ft'], ['65-inch', '5.5-8 ft']],
                           'reveal_at': ['fits', 'roughly'],
                           'source': 'guideline: 1-1.5x the screen size'}],
             'hashtags': ['tv', 'hometheater', 'techtips'],
             'tags': ['55 vs 65 inch tv', 'what size tv should i get', 'tv size for room'],
             'question': 'How far is your couch from your TV?'},
    {   'slug': 'gift_card_drain',
                'series': 'Security in 30 seconds',
                'format': 'red_flag',
                'hook_pattern': 'one_spec',
                'title': 'Check the back of a gift card before you buy it off the rack',
                'hook_text': '$100 gift card, already empty',
                'hook_emph': '$100',
                'script': 'A hundred-dollar gift card can be drained before the person you gave it to even opens it. '
                          'Scammers peel open cards on store racks, copy the number and PIN, and reseal them. Once '
                          'you pay and the card is activated, they spend the balance. So flip it over before you '
                          'buy. Pass on any card with torn packaging, a scratched PIN strip, or a sticker over the '
                          'numbers. And anyone asking you to pay a bill with gift cards is a scammer. Buy from '
                          "behind the counter or the brand's own website, and keep the receipt, because",
                'footage_queries': ['gift box in hand', 'plastic card in hand', 'paying with card in store',
                                       'store shelf shopping',
                                       'person paying at checkout',
                                       'receipt closeup',
                                       'online shopping laptop'],
                'captions': [{'text': 'Bill paid in gift cards = scam', 'at': 'bill'}],
                'graphics': [   {   'type': 'checklist',
                                    'at': 'flip',
                                    'title': 'Pass on it if',
                                    'style': 'avoid',
                                    'items': ['Torn packaging', 'Scratched PIN strip', 'Sticker over numbers'],
                                    'reveal_at': ['torn', 'scratched', 'sticker'],
                                    'hold': 1.2}],
                'hashtags': ['scamalert', 'giftcards', 'cybersecurity'],
                'tags': ['gift card scam', 'gift card draining', 'gift card tampering'],
                'question': 'Have you ever had a gift card come up empty?'},
    {'slug': 'instant_pot_6_vs_8',
             'series': 'Kitchen tech, decoded',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': '6 vs 8 quart Instant Pot: count who you cook for first',
             'hook_text': '6 or 8 quart? Count people',
             'hook_emph': '8 quart',
             'script': ('A six-quart pressure cooker handles most families of up to about six people, and the eight-quart '
               'mostly earns its space when you batch cook. The bigger pot takes longer to come up to pressure, and '
               'it needs more liquid to reach its minimum line, so small meals for two get less convenient. The '
               'eight-quart does fit a whole chicken or a big pot of stock more easily. So the question is simple: '
               'how many people do you usually cook for, and do you freeze leftovers? Both sizes go on sale often, '
               "so don't let the discount pick for you:"),
             'footage_queries': ['electric pressure cooker',
                                 'cooking stew in pot',
                                 'family dinner table',
                                 'whole roast chicken',
                                 'food storage containers',
                                 'kitchen countertop appliances'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'bigger',
                           'left': ['6-quart', 'faster, 2-6 people'],
                           'right': ['8-quart', 'whole chicken, stock'],
                           'reveal_at': ['bigger', 'chicken']},
                          {'type': 'checklist',
                           'at': 'question',
                           'title': 'Ask first',
                           'items': ['How many you cook for', 'Freeze leftovers?'],
                           'reveal_at': ['many', 'freeze']}],
             'hashtags': ['instantpot', 'kitchentech', 'cooking'],
             'tags': ['6 vs 8 quart instant pot', 'instant pot size', 'what size instant pot'],
             'question': 'How many people do you usually cook for?'},
    {'slug': 'air_fryer_oven_vs_basket',
             'series': 'Kitchen tech, decoded',
             'format': 'comparison',
             'hook_pattern': 'price_vs',
             'title': '$70 basket air fryer vs $150 air fryer oven: what the extra buys',
             'hook_text': '$70 vs $150 air fryer',
             'hook_emph': '$150',
             'script': 'A seventy-dollar basket air fryer usually crisps food faster than a hundred-fifty-dollar air '
                       'fryer oven, because the fan sits right above a small basket. What the oven adds is shape. A flat '
                       'rack fits toast, a small pizza or a tray of cookies, and many models also bake, broil and '
                       'dehydrate, so it can replace a toaster. The trade-off is counter space: a lot of them take up '
                       'nearly as much room as a microwave, and the glass door gets hot. So ask whether they want fries '
                       "and wings or a second oven. If you're buying one this week, start with the fact that",
             'footage_queries': ['person cleaning air fryer basket',
                                 'crispy chicken wings',
                                 'toaster oven',
                                 'pizza in oven',
                                 'baking cookies tray',
                                 'modern kitchen appliances'],
             'captions': [],
             'graphics': [{'type': 'versus',
                           'at': 'shape',
                           'left': ['Basket', 'faster crisping'],
                           'right': ['Oven', 'toast, pizza, bake'],
                           'reveal_at': ['shape', 'toast'],
                           'hold': 4.0},
                          {'type': 'checklist',
                           'at': 'ask',
                           'title': 'Ask first',
                           'items': ['Fries and wings?', 'A second oven?'],
                           'reveal_at': ['fries', 'second']}],
             'hashtags': ['airfryer', 'kitchentech', 'cooking'],
             'tags': ['air fryer oven vs basket', 'best air fryer', 'air fryer oven worth it'],
             'question': 'Basket or oven style at your place?'},
    {   'slug': 'qi2_25w_iphone_check',
                'series': 'Charging, decoded',
                'format': 'comparison',
                'hook_pattern': 'price_vs',
                'title': '$30 vs $60 Qi2 charger: 25W only helps on newer iPhones',
                'hook_text': '$30 vs $60 Qi2 charger',
                'hook_emph': '$60',
                'script': ('A sixty-dollar Qi2 charger rated at twenty-five watts only beats the thirty-dollar one if the iPhone'
               ' can take the extra power. The iPhone 16 models got the faster wireless charging with the iOS 26 '
               'update, except the 16e, which has no MagSafe, and newer iPhones generally support it too. Older '
               'iPhones top out at fifteen watts or less, so the pricier charger fills them at the same speed. Look '
               "for twenty-five watts on the box, then check the phone's model in Settings, General, About. If yours"
               " can't take it, the cheaper one is plenty, since"),
                'footage_queries': [   'phone wireless charging',
                                       'phone on charging pad',
                                       'phone battery charging screen',
                                       'phone settings menu',
                                       'electronics store accessories',
                                       'nightstand phone charging'],
                'captions': [],
                'graphics': [   {   'type': 'specs',
                                    'at': 'models',
                                    'title': 'Qi2 25W support',
                                    'rows': [   ['iPhone 16 (iOS 26)', '25W'],
                                                ['Older iPhones', '15W max']],
                                    'reveal_at': ['models', 'older'],
                                    'source': 'MacRumors, Aug 2025'},
                                {   'type': 'steps',
                                    'at': 'box',
                                    'title': 'Check',
                                    'items': ['Box says Qi2 25W', 'Settings > About'],
                                    'reveal_at': ['box', 'settings']}],
                'hashtags': ['iphone', 'wirelesscharging', 'techtips'],
                'tags': ['qi2 25w charger', 'qi2.2 iphone 16', 'best wireless charger for iphone'],
                'question': 'Which iPhone are you on right now?'},
    {   'slug': 'screen_cleaner_vs_water',
                'series': 'Before you buy',
                'format': 'comparison',
                'title': "Glass cleaner vs water: what's actually safe for your laptop screen",
                'hook_text': 'Glass cleaner vs your screen',
                'hook_emph': 'Glass cleaner',
                'script': 'Glass cleaner and a paper towel can slowly ruin your screen, even though they feel like '
                          'the obvious choice. Most laptop and phone screens have a thin coating that resists '
                          'fingerprints, and ammonia-based cleaners wear it down over time. Paper towels are '
                          'slightly abrasive, so they leave fine scratches you only notice in bright light. The safe '
                          'way is simple: a microfiber cloth, lightly dampened with plain water, wiped gently. Spray '
                          'the cloth, never the screen, so nothing seeps into the edges. Because',
                'footage_queries': [   'cleaning screen',
                                       'cleaning laptop screen cloth',
                                       'glass cleaner spray bottle',
                                       'paper towel',
                                       'microfiber cloth closeup',
                                       'laptop screen closeup',
                                       'spray bottle'],
                'captions': [{'text': 'Spray the cloth, never the screen', 'at': 'spray'}],
                'graphics': [   {   'type': 'checklist',
                                    'at': 'coating',
                                    'title': 'What goes wrong',
                                    'style': 'avoid',
                                    'items': ['Ammonia strips coating', 'Paper towels scratch'],
                                    'reveal_at': ['ammonia', 'paper'],
                                    'hold': 4.6},
                                {   'type': 'versus',
                                    'at': 'safe',
                                    'left': ['Glass cleaner', 'strips coating, scratches'],
                                    'right': ['Microfiber', '+ plain water, gently'],
                                    'winner': 'right',
                                    'dur': 5.4}],
                'hashtags': ['laptop', 'cleaning', 'techtips'],
                'tags': ['how to clean laptop screen', 'screen cleaning', 'microfiber cloth'],
                'question': 'What have you been cleaning your screen with?',
                'affiliate': {   'product_name': 'microfiber cleaning cloths for screens',
                                 'search_term': 'microfiber cleaning cloth screens'}},
    {   'slug': 'browser_passwords_vs_manager',
                'series': 'Security in 30 seconds',
                'format': 'comparison',
                'title': 'Browser passwords vs a password manager: is the built-in one enough?',
                'hook_text': 'Your password saver is enough',
                'hook_emph': 'password saver',
                'script': 'Is the password saver in your browser actually good enough? For most people, yes. The '
                          'ones built into your iPhone, your Android phone or your browser now create strong '
                          'passwords, sync across your devices, and warn you about leaks. A dedicated manager makes '
                          'sense if you mix ecosystems, like an iPhone with a Windows PC, share logins with family, '
                          "or want to store things like recovery codes. But the real danger isn't picking the wrong "
                          "one. It's reusing the same password. So open your saved passwords today, fix any reuse "
                          'warnings starting with your email, and then ask yourself:',
                'footage_queries': [   'password',
                                       'typing password on laptop',
                                       'smartphone and laptop on desk',
                                       'family sharing tablet couch',
                                       'using smartphone on couch',
                                       'laptop keyboard closeup',
                                       'padlock security concept'],
                'captions': [   {'text': 'Strong passwords, sync, leak alerts', 'at': 'strong'},
                                {'text': 'Reused passwords are the real risk', 'at': 'danger'}],
                'graphics': [   {   'type': 'versus',
                                    'at': 'dedicated',
                                    'left': ['Built-in', 'fine for most people'],
                                    'right': ['Manager', 'iPhone + PC, sharing'],
                                    'dur': 8.4},
                                {   'type': 'checklist',
                                    'at': 'open',
                                    'title': 'Do this today',
                                    'items': ['Open saved passwords', 'Fix reuse warnings', 'Start with your email'],
                                    'reveal_at': ['open', 'reuse', 'email']}],
                'hashtags': ['cybersecurity', 'passwords', 'techtips'],
                'tags': ['password manager', 'browser password manager', 'password security'],
                'question': 'Built-in password saver or a dedicated manager?'},
    {   'slug': 'five_g_battery_drain',
                'series': 'Settings worth changing',
                'format': 'did_you_know',
                'title': 'Why 5G might be draining your battery faster than 4G',
                'hook_text': 'Weak 5G drains your battery',
                'hook_emph': '5G',
                'script': '5G could be the reason your battery dies faster than it used to. When the 5G signal is '
                          'weak, your phone keeps hunting between 5G and 4G, and that burns power. For texting, maps '
                          "and music, you usually can't tell the difference anyway. On iPhone, go to Settings, "
                          'Cellular, Cellular Data Options, Voice and Data, and pick 5G Auto. On Android, open your '
                          'network settings, find preferred network type, and choose LTE if 5G is spotty where you '
                          'live. Try it for a week and watch your battery screen, because',
                'footage_queries': ['low battery phone screen',
                                       'phone signal bars city',
                                       'person using phone on street',
                                       'texting on phone',
                                       'listening to music on phone',
                                       'phone settings menu scrolling'],
                'captions': [{'text': 'Try it for a week', 'at': 'try'}],
                'graphics': [   {   'type': 'versus',
                                    'at': 'weak',
                                    'left': ['Always 5G', 'hunts on a weak signal'],
                                    'right': ['5G Auto', '5G only when it helps'],
                                    'winner': 'right',
                                    'dur': 4.4},
                                {   'type': 'steps',
                                    'at': 'iphone',
                                    'title': 'iPhone',
                                    'items': [   'Settings',
                                                 'Cellular',
                                                 'Cellular Data Options',
                                                 'Voice & Data: 5G Auto'],
                                    'reveal_at': ['settings', 'cellular', 'options', 'voice']},
                                {   'type': 'steps',
                                    'at': 'android',
                                    'title': 'Android',
                                    'items': ['Network settings', 'Preferred network type', 'LTE if 5G is spotty'],
                                    'reveal_at': ['network', 'preferred', 'lte']}],
                'hashtags': ['iphone', 'battery', 'techtips'],
                'tags': ['5g battery drain', 'iphone battery tips', '5g auto'],
                'question': 'Do you keep 5G on, or Auto?'},
    {   'slug': 'search_with_your_camera',
                'series': 'Settings worth changing',
                'format': 'comparison',
                'title': "Stop typing what you're trying to find. Search with your camera instead",
                'hook_text': 'Your camera is a search bar',
                'hook_emph': 'camera',
                'script': 'Stop trying to describe things in a search bar. Your phone can search with a photo '
                          'instead. On iPhone, open any photo and tap the info button with the little sparkles, or '
                          'touch and hold something in the picture. It identifies plants, products, landmarks and '
                          'even dog breeds. On Android, open Google Lens from the camera or the search bar, and on '
                          "many phones you can circle anything on screen to search it. It's the fastest way to find "
                          "where to buy something you saw, or to translate a sign. So next time you can't find the "
                          'right words,',
                'footage_queries': ['taking photo with smartphone',    'phone camera',
                                       'phone camera scanning object',
                                       'person taking photo of plant',
                                       'landmark tourist photo',
                                       'dog breed',
                                       'street sign foreign city',
                                       'phone identifying product photo'],
                'captions': [   {'text': 'iPhone: tap the info button', 'at': 'tap'},
                                {'text': 'Fastest way to shop or translate', 'at': 'fastest'}],
                'graphics': [   {   'type': 'versus',
                                    'at': 'photo',
                                    'left': ['Typing', 'guessing the right words'],
                                    'right': ['Camera', 'point and tap'],
                                    'winner': 'right',
                                    'dur': 4.0},
                                {   'type': 'checklist',
                                    'at': 'identifies',
                                    'title': 'It identifies',
                                    'items': ['Plants', 'Products', 'Landmarks + dog breeds'],
                                    'reveal_at': ['plants', 'products', 'landmarks']},
                                {   'type': 'steps',
                                    'at': 'android',
                                    'title': 'Android',
                                    'items': ['Open Google Lens', 'Or circle to search'],
                                    'reveal_at': ['google', 'circle']}],
                'hashtags': ['iphone', 'android', 'techtips'],
                'tags': ['google lens', 'visual look up', 'circle to search'],
                'question': 'Have you tried searching with a photo yet?'},
]

# Parked Dec 26, 2026 (weekly learning run): Christmas-dated scripts that went stale
# when posting stalled after Dec 19. Not in the queue; renders stay cached in videos/.
# Move back into SCRIPTS next Oct-Dec if still accurate.
PARKED_SEASONAL = [
    {'slug': 'last_minute_store_pickup',
         'series': 'Before you buy',
         'format': 'quick_tip',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-22',
         'title': 'Last-minute gift? Order online, pick up in store the same day',
         'hook_text': 'Gift by tonight? Use pickup',
         'hook_emph': 'pickup',
         'script': 'When shipping is too late, most big stores can still get you a gift the same day. Order on the '
                   "store's website or app, choose pickup, and pick a store that shows the item in stock. At Best "
                   "Buy, Target and Walmart, pickup orders are often ready within a few hours, and you'll get a "
                   'message when yours is ready. Wait for that message before you drive over, and bring the order '
                   "email and an ID. Check the stock filter first, because the closest store isn't always the one "
                   'that has it. So this close to Christmas,',
         'footage_queries': ['christmas shopping mall',
                             'person shopping online on phone',
                             'electronics store shelves',
                             'phone notification message',
                             'person holding shopping bag',
                             'wrapped christmas gifts'],
         'captions': [{'text': 'Bring the order email + ID', 'at': 'ID'}],
         'graphics': [{'type': 'steps',
                       'at': 'website',
                       'title': 'Pickup order',
                       'items': ['Order online', 'Choose pickup', 'Wait for the text'],
                       'reveal_at': ['website', 'pickup', 'message']}],
         'hashtags': ['lastminutegifts', 'christmasshopping', 'giftideas'],
         'tags': ['last minute gifts', 'last minute christmas gifts', 'buy online pick up in store', 'same day gift'],
         'question': "Who's still on your list?"},
    {'slug': 'cloud_storage_gift',
         'series': 'Before you buy',
         'format': 'gift_pick',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-23',
         'title': 'Last-minute digital gift: a year of cloud storage for a full phone',
         'hook_text': 'Storage full? Gift a year',
         'hook_emph': 'year',
         'script': "If someone's phone keeps saying storage full, a year of cloud storage is a gift they'll notice "
                   'every day. On iPhone, iCloud plus with two hundred gigabytes is about three bucks a month in the '
                   'US, and an Apple gift card can pay for it. On Android, Google One works the same way, and a '
                   'Google Play gift card covers it. For most people, two hundred gigabytes holds years of photos '
                   "plus a full phone backup. It's digital, it arrives instantly, and it fixes a real problem. So "
                   "when it's too late to ship anything,",
         'footage_queries': ['person taking photo with smartphone',
                             'scrolling photos on phone',
                             'family taking selfie',
                             'gift card in hand',
                             'phone backup laptop',
                             'person smiling at phone'],
         'captions': [],
         'graphics': [{'type': 'specs',
                       'at': 'iCloud',
                       'title': '200 GB cloud storage',
                       'rows': [['iCloud+', '~$3/mo'], ['Google One', '~$3/mo']],
                       'source': 'source: Apple, Google US pricing',
                       'reveal_at': ['iCloud', 'Google']},
                      {'type': 'checklist',
                       'at': 'digital',
                       'title': 'Why it works',
                       'items': ['Arrives instantly', 'Fixes a real problem'],
                       'reveal_at': ['instantly', 'problem']}],
         'hashtags': ['lastminutegifts', 'digitalgifts', 'iphone'],
         'tags': ['last minute digital gifts', 'icloud storage gift', 'google one gift', 'digital gift ideas'],
         'question': 'How full is your phone right now?'},
    {'slug': 'gadget_gift_ready_day_one',
         'series': 'New gadget setup',
         'format': 'before_you_buy',
         'hook_pattern': 'one_spec',
         'post_from': '2026-12-24',
         'title': '3 checks before you wrap a gadget gift so it works on Christmas morning',
         'hook_text': '3 checks before you wrap',
         'hook_emph': '3',
         'script': "A lot of gadgets under the tree can't be used right away, so do three checks before you wrap. "
                   'First, batteries: remotes, toys and some controllers ship without them, so tape the right size '
                   'to the box. Second, the charger: many phones, watches and earbuds now come with only a cable, so '
                   "add a USB-C wall charger if they don't have one. Third, the account: consoles, smart speakers "
                   'and tablets need Wi-Fi and a login, so make sure they know their passwords. And keep the gift '
                   'receipt in the box. So before the tape goes on, keep in mind that',
         'footage_queries': ['wrapping christmas gift',
                             'aa batteries closeup',
                             'phone charger plugged into wall',
                             'game controller in hands',
                             'wifi router lights',
                             'christmas tree with presents'],
         'captions': [{'text': 'Keep the gift receipt in the box', 'at': 'receipt'}],
         'graphics': [{'type': 'checklist',
                       'at': 'batteries',
                       'title': 'Before you wrap',
                       'items': ['Batteries', 'Charger', 'Wi-Fi + login'],
                       'reveal_at': ['batteries', 'charger', 'account']}],
         'hashtags': ['christmasgifts', 'giftwrapping', 'techgifts'],
         'tags': ['how to wrap a gadget gift', 'christmas eve gift tips', 'tech gift setup', 'gift wrapping tips'],
         'question': "What's the one gadget gift you're wrapping this year?",
         'affiliate': {'product_name': '30W USB-C PD GaN charger', 'search_term': '30W USB-C charger'}},
    {'captions': [{'at': 'slack', 'text': 'Leave a day of slack'}],
     'footage_queries': ['online shopping on laptop',
                         'shopping cart on phone screen',
                         'delivery boxes at door',
                         'warehouse packages conveyor',
                         'christmas tree with presents'],
     'format': 'before_you_buy',
     'graphics': [{'at': 'color',
                   'items': ['Date at checkout', 'Who ships it', 'Store pickup backup'],
                   'reveal_at': ['color', 'ships', 'pickup'],
                   'title': 'Before you order',
                   'type': 'checklist'}],
     'hashtags': ['christmasshopping', 'lastminutegifts', 'shoppingtips'],
     'hook_emph': 'this date',
     'hook_pattern': 'one_spec',
     'hook_text': 'Check this date, not Prime',
     'question': 'How many gifts do you still have to order?',
     'script': 'The delivery date that matters is the one on the final checkout page, not the Prime badge on the listing. '
               'A listing can show Prime and still give a date after Christmas once you pick a color or size, because each '
               'version can ship from a different warehouse. Check who ships it, too: items sent by a third-party seller '
               'often take longer than ones shipped by Amazon. If the checkout date lands after the twenty-fourth, choose '
               "a store's pickup option or another listing. And leave a day of slack for a busy week. So before you place "
               'the order for a gift,',
     'series': 'Before you buy',
     'slug': 'arrives_by_christmas_checkout_date',
     'tags': ['arrives by christmas',
              'last minute christmas gifts',
              'christmas delivery deadline',
              'amazon christmas delivery'],
     'title': 'Arrives by Christmas? Check the checkout date, not the Prime badge'},
    {'slug': 'stocking_stuffers_under_15_tech',
             'series': 'Before you buy',
             'format': 'under_budget',
             'hook_pattern': 'price_vs',
             'two_part': {'id': 'stuffers', 'part': 1},
             'title': 'Stocking stuffers under $15: three tech ones that actually get used',
             'hook_text': 'Stocking stuffers under $15',
             'hook_emph': '$15',
             'script': 'Stocking stuffers under fifteen bucks get used when they fit the phone someone already has. A '
                       'short USB-C cable for the car or a bag, since the long one never leaves the nightstand. If they '
                       'have an iPhone 14 or older, it needs Lightning on the other end. A folding phone stand for video '
                       'calls and recipes, which works with any phone. And a key ring for their AirTag, but only if they '
                       'already use one. Skip anything with its own battery at this price, because cheap power banks are '
                       'where corners get cut. So when the stocking still looks empty,',
             'footage_queries': ['christmas stockings fireplace',
                                 'usb c cable plugged into phone',
                                 'phone on stand video call',
                                 'phone on kitchen counter recipe',
                                 'keys on keychain',
                                 'wrapped christmas gifts'],
             'captions': [],
             'graphics': [{'type': 'checklist',
                           'at': 'cable',
                           'title': 'Under $15',
                           'items': ['Short USB-C cable', 'Folding phone stand', 'AirTag key ring'],
                           'reveal_at': ['cable', 'stand', 'AirTag']},
                          {'type': 'checklist',
                           'at': 'battery',
                           'title': 'Skip at this price',
                           'style': 'avoid',
                           'items': ['Anything with a battery'],
                           'reveal_at': ['battery']}],
             'hashtags': ['stockingstuffers', 'giftideas', 'techgifts'],
             'tags': ['stocking stuffers under 15',
                      'stocking stuffer ideas',
                      'tech stocking stuffers',
                      'cheap tech gifts'],
             'question': "What's the best stocking stuffer you've ever gotten?",
             'affiliate': {'product_name': 'folding phone stand', 'search_term': 'adjustable folding phone stand desk'}},
    {'slug': 'stocking_stuffers_under_15_kitchen',
             'series': 'Before you buy',
             'format': 'under_budget',
             'hook_pattern': 'price_vs',
             'two_part': {'id': 'stuffers', 'part': 2},
             'title': 'Kitchen stocking stuffers under $15: three that measure something',
             'hook_text': 'Kitchen stuffers under $15',
             'hook_emph': '$15',
             'script': 'Kitchen stocking stuffers under fifteen bucks work best when they measure something. A basic '
                       'instant-read thermometer tells you when chicken hits one sixty-five, so nobody has to cut it '
                       'open to check. An oven thermometer hangs on the rack and shows what the oven is really doing, '
                       'since many ovens run hotter or cooler than the dial says. And a digital kitchen scale weighs '
                       'flour in grams, which is why the same recipe can come out different with measuring cups. All '
                       'three fit in a stocking and get used the first week. So for the person who does the cooking,',
             'footage_queries': ['christmas stockings fireplace',
                                 'cooking chicken in pan',
                                 'oven baking',
                                 'weighing flour on kitchen scale',
                                 'baking cookies in kitchen',
                                 'family dinner table'],
             'captions': [{'text': 'Chicken: 165°F', 'at': 'chicken'}],
             'graphics': [{'type': 'checklist',
                           'at': 'instant-read',
                           'title': 'Under $15',
                           'items': ['Meat thermometer', 'Oven thermometer', 'Kitchen scale'],
                           'reveal_at': ['instant-read', 'oven', 'scale']}],
             'hashtags': ['stockingstuffers', 'kitchen', 'giftideas'],
             'tags': ['kitchen stocking stuffers', 'stocking stuffers under 15', 'gifts for cooks', 'kitchen gadgets'],
             'question': 'Does your oven run hot, cold or true?',
             'affiliate': {'product_name': 'instant-read meat thermometer',
                           'search_term': 'instant read meat thermometer'}},
    {'captions': [],
     'footage_queries': ['wireless earbuds case closeup',
                         'android phone in hand',
                         'person wearing earbuds',
                         'bluetooth pairing phone screen',
                         'listening music earbuds'],
     'format': 'before_you_buy',
     'graphics': [{'at': 'music',
                   'left': ['Works', 'music + calls'],
                   'reveal_at': ['music', 'missing'],
                   'right': ['Missing', 'auto-switch, Siri'],
                   'type': 'versus'},
                  {'at': 'Samsung',
                   'items': ['Samsung', 'Google', 'Sony'],
                   'reveal_at': ['Samsung', 'Google', 'Sony'],
                   'title': 'Android-friendly',
                   'type': 'checklist'}],
     'hashtags': ['airpods', 'android', 'techgifts'],
     'hook_emph': 'Android',
     'hook_pattern': 'dont_until',
     'hook_text': 'AirPods on Android?',
     'question': 'iPhone or Android in your house?',
     'script': 'AirPods will pair with an Android phone, but they lose most of what makes them AirPods. They connect like '
               'any Bluetooth earbuds, so music and calls work fine. What goes missing is the Apple layer: instant '
               'pairing, automatic switching between devices, Siri, and easy battery checks and settings, which need an '
               'Apple device or a third-party app. Noise cancelling still toggles from the stem. So for an Android user, '
               'earbuds from Samsung, Google or Sony bring that same convenience to their side. Check which phone they '
               'carry, because',
     'series': 'Before you buy',
     'slug': 'airpods_android_gift_check',
     'tags': ['airpods with android', 'earbuds gift', 'best earbuds for android', 'airpods gift'],
     'title': "Don't gift AirPods to an Android user until you check this"},
]
