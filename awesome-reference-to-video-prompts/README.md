# Awesome Reference-to-Video Prompts

71 tested prompts for AI videos that keep **the same character, pet or product in every shot**, by RefVid. Reference-to-video means you give the model a few photos of your subject and it keeps that face, coat or product the same across the whole clip; `[1]`, `[2]` stand for the first and second set of reference photos, and the prompt carries what happens.

This file is the index: pick an entry below and look up its full prompt and photo advice in `prompts.json` in this folder by slug. Before applying any of it for this user, read `SKILL.md` in this folder — it holds the local rules (answer in Chinese, default 9:16, adapt to the built-in video model rather than Kling/Seedance/即梦, no paid generation calls without the user's explicit confirmation and a quote first).

## The library

- Tested on Kling 3.0 Omni (59 entries) and Kling 4 (12). Upstream says the prompts also work with Seedance, Wan, Vidu and other reference-to-video models, but no entry here was tested on those.
- Lengths: 5s (54), 6s (3), 10s (13), 15s (1, Rap Duo). Ratios: 9:16 (40), 16:9 (22), 1:1 (9). Sound in 35, silent in 36. Prompts run 1–3 shots.
- 63 clips were generated with the exact prompt in `prompts.json`; 8 used an earlier wording of it (Food Commercial, Jewelry Sparkle, Pet Comes to Life, Pet Costume — the earlier wording asked for a bark — Flat Lay, UGC Ad, Ingredient Splash, Skincare Texture). Each entry's `caption` in `prompts.json` says which, and names the AI-made subject and reference-photo count used.
- The people, pets and products in the reference photos are AI-made; none is a real person or a client's product.
- Every entry is also a ready template at `https://refvid.com/<slug>` — add your own photos and generate. All clips play in the gallery at https://refvid.com/templates (GitHub shows stills only). Upstream repo: https://github.com/refvid/awesome-reference-to-video-prompts — the example poster/reference images (`media/…`, paths kept in `prompts.json`) are not installed in this folder, so view originals there or on RefVid.

## How to write your own

1. **Name the subject by its photos, not by a description.** Write `[1]` where the subject appears and let the reference photos carry the face, coat or product; re-describing it in words fights the photos. Describe clothes or setting only when they should change.
2. **One action per shot.** Two or three shots for a little story, one for a single moment (32 of the 71 entries are single-shot). Say where the camera is (wide, close-up, tracking, from behind, slow push-in) and one thing that happens, written as `Shot 1: …`.
3. **Photos decide consistency.** Use 3–4 sharp photos per subject from different angles, one subject per set, plain background for products. Each entry's `photoTip` in `prompts.json` says which angles its shots need.
4. **End on a still frame worth keeping.** The last shot is the one people screenshot and share; for products, end on a hero shot with the label sharp and centred.

More: https://refvid.com/tutorials

## Index

One line per entry: name (slug for `prompts.json` and for `https://refvid.com/<slug>`), tested model, length, ratio, sound, subject slots.

### Products (26) — ads and showcases from photos of one product

- Cinematic Drive (`car-cinematic-drive`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your car
- Food Commercial (`food-pour-steam`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your product
- Handbag Street (`handbag-street-style`) — Kling 4, 5s, 9:16, sound; [1] your bag
- Iced Drink (`iced-drink-frost`) — Kling 4, 5s, 9:16, sound; [1] your drink
- Jewelry on Hand (`jewelry-on-hand`) — Kling 4, 5s, 1:1, sound; [1] your jewelry
- Jewelry Sparkle (`jewelry-sparkle`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your piece
- Lipstick Swatch (`lipstick-swatch`) — Kling 4, 5s, 9:16, sound; [1] your lipstick
- Perfume Reveal (`perfume-reveal`) — Kling 4, 5s, 9:16, sound; [1] your perfume
- Product 360 (`product-360-turntable`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your product
- 3D Billboard (`product-3d-billboard`) — Kling 4, 5s, 9:16, sound; [1] your product
- Black Friday (`product-black-friday`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your product
- Bullet Time (`product-bullet-time`) — Kling 4, 5s, 9:16, sound; [1] your product
- Christmas Gift (`product-christmas-gift`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your product
- Flat Lay (`product-flat-lay`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your product
- Floating Product (`product-floating`) — Kling 4, 5s, 9:16, sound; [1] your product
- Product Reveal (`product-hero-reveal`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your product
- UGC Ad (`product-in-hand-ugc`) — Kling 3.0 Omni, 10s, 9:16, sound; [1] the presenter, [2] your product
- Ingredient Splash (`product-ingredient-splash`) — Kling 4, 5s, 9:16, sound; [1] your product
- Lifestyle at Home (`product-lifestyle-home`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your product
- Petal Fall (`product-petal-fall`) — Kling 4, 5s, 9:16, sound; [1] your product
- Unboxing (`product-unboxing`) — Kling 3.0 Omni, 10s, 9:16, sound; [1] your product
- Water Splash (`product-water-splash`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your product
- Skincare Texture (`skincare-texture-macro`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your product
- Sneaker Ad (`sneaker-street-walk`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your shoes
- Tech Reveal (`tech-gadget-reveal`) — Kling 4, 5s, 16:9, sound; [1] your device
- Watch Macro (`watch-macro`) — Kling 4, 5s, 1:1, sound; [1] your watch

### People (24) — you, a friend or a couple, from a few photos of each face

- Road Trip (`best-friends-road-trip`) — Kling 3.0 Omni, 10s, 16:9, sound; [1] you, [2] your friend
- Birthday Greeting (`birthday-greeting`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] you
- Cooking Show (`chef-cooking-show`) — Kling 3.0 Omni, 10s, 16:9, sound; [1] you
- Christmas Market (`christmas-market-couple`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] you, [2] your partner
- Christmas Greeting (`christmas-sweater-greeting`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] you
- Beach Sunset (`couple-beach-sunset`) — Kling 3.0 Omni, 10s, 16:9, silent; [1] you, [2] your partner
- Fashion Lookbook (`fashion-lookbook-walk`) — Kling 3.0 Omni, 10s, 9:16, silent; [1] you
- Fitness Coach (`fitness-coach-demo`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] you
- Bedsheet Ghost (`halloween-bedsheet-ghost`) — Kling 3.0 Omni, 6s, 9:16, silent; [1] you
- Costume Try-On (`halloween-costume-try-on`) — Kling 3.0 Omni, 10s, 9:16, silent; [1] you
- Pumpkin Head (`halloween-pumpkin-head`) — Kling 3.0 Omni, 6s, 9:16, silent; [1] you
- Y2K Flash (`halloween-y2k-flash`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] you
- Zombie Walk (`halloween-zombie-walk`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] you
- Video Intro (`linkedin-intro`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] you
- Mini Drama (`mini-drama-scene`) — Kling 3.0 Omni, 10s, 9:16, sound; [1] the first lead, [2] the second lead
- Morning Routine (`morning-routine`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] you
- New Year Countdown (`new-year-countdown`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] you
- Podcast Host (`podcast-host`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] you
- Rap Duo (`rap-duo-booth`) — Kling 3.0 Omni, 15s, 9:16, sound; [1] you, [2] your rap partner
- Superhero Landing (`superhero-landing`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] you
- Talking Head Ad (`talking-head-ad`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] the presenter
- Thanksgiving Toast (`thanksgiving-table`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] you
- Travel Vlog (`travel-vlog-walk`) — Kling 3.0 Omni, 10s, 9:16, sound; [1] you
- Save the Date (`wedding-save-the-date`) — Kling 3.0 Omni, 10s, 16:9, silent; [1] you, [2] your partner

### Pets (14) — your own dog or cat, the same pet in every shot

- Dog Rap (`dog-rap-video`) — Kling 3.0 Omni, 10s, 9:16, sound; [1] you, [2] your dog
- Pet Sunset Walk (`pet-and-owner-sunset`) — Kling 3.0 Omni, 10s, 16:9, silent; [1] your pet, [2] you
- Pet Astronaut (`pet-astronaut`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your pet
- Pet Birthday (`pet-birthday-party`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] your pet
- Pet Chef (`pet-chef`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] your pet
- Pet Christmas (`pet-christmas-morning`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your pet
- Pet Comes to Life (`pet-comes-to-life`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your pet
- Pet Family Portrait (`pet-family-portrait`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your first pet, [2] your second pet
- Pet Costume (`pet-halloween-costume`) — Kling 3.0 Omni, 6s, 9:16, sound; [1] your pet
- Pet Memorial (`pet-memorial`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your pet
- Pet News Anchor (`pet-news-anchor`) — Kling 3.0 Omni, 5s, 16:9, sound; [1] your pet
- Pet Ring Bearer (`pet-ring-bearer`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your pet
- Pet Runway (`pet-runway-walk`) — Kling 3.0 Omni, 5s, 9:16, sound; [1] your pet
- Pet Underwater (`pet-underwater-swim`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your pet

### Things & characters (7) — a toy, figure, car or drawn character kept the same

- Claymation (`clay-figure-stopmotion`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your clay character
- Crochet Showcase (`crochet-showcase`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your piece
- Miniature Diorama (`diorama-miniature`) — Kling 3.0 Omni, 5s, 16:9, silent; [1] your figure
- Figure 360 (`figure-turntable-showcase`) — Kling 3.0 Omni, 5s, 1:1, silent; [1] your figure
- Mascot Hello (`mascot-wave-hello`) — Kling 3.0 Omni, 5s, 1:1, sound; [1] your mascot
- Plush Adventure (`plush-adventure`) — Kling 3.0 Omni, 10s, 9:16, silent; [1] your plushie
- Toy Comes Alive (`toy-comes-alive`) — Kling 3.0 Omni, 5s, 9:16, silent; [1] your figure

## License

Prompts, text, reference photos and clips: CC BY 4.0 (full text in `LICENSE` in this folder) — use them for anything, credit "RefVid (refvid.com)". Contributions upstream: open an issue on the GitHub repo with a prompt, the model you used and the result.

## Detail Files

- `~/workspace/custom-skills/awesome-reference-to-video-prompts/prompts.json` — all 71 entries in full: slug, name, category, subjects, shots, prompt, model, seconds, ratio, sound, photoTip, still description, caption, RefVid url, poster and reference-photo paths. Search it by slug for the entry you picked rather than reading it whole; never reconstruct a prompt or photo tip from the index above.
- `~/workspace/custom-skills/awesome-reference-to-video-prompts/SKILL.md` — the local skill entry and use rules for this user, including that lip-sync goes to D-ID, not this library. Open with `muse.read` before using this library in a session.
- `~/workspace/custom-skills/awesome-reference-to-video-prompts/skill.yaml` — skill registration metadata (name, title, description, category). Open with `muse.read` only when changing how the skill is registered or described.
- `~/workspace/custom-skills/awesome-reference-to-video-prompts/LICENSE` — CC BY 4.0 legal text. Open with `muse.read` only when the exact license terms matter.
