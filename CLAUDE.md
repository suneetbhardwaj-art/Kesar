# Legitray: Kesar "Luxuria" demo website

Read this whole file before you change anything. It is the full context from an earlier chat with Claude.

## Who I am and what I'm building
- I'm Suneet, a college student in Delhi. I'm the co-founder and director of **Legitray Private Limited**, a new real estate marketing agency for Delhi NCR. The logo is "LR". My co-director is a lawyer.
- Budget is almost zero. I use a Vivo Y28s phone and the GitHub Student Pack. I'm a beginner and a bit shy, so please explain things simply and **reply to me in simple Hindi / Hinglish**.
- Business plan: I start properly around 1 Jan 2027. First area is **Greater Faridabad (Sectors 85–89)**. I begin with property **dealers**, because they lead me to builders.
- Pricing idea for dealers:
  - ₹5,000–8,000 per month fee.
  - Ad budget of ₹300–500 per day, paid by the client **directly to Meta from their own ad account**. I never hold the client's ad money.
  - 10-day free trial.
  - Website is a separate one-time fee.
- I promise **leads, not likes**, and I never promise a fixed number.

## First prospect: Kesar Properties
- A dealer and builder. Shop 33 & 44, Sector 14 market, Faridabad. Owner: Tushar Kesar. In business since 2010. Public business number: 97735 17555. Instagram: @kesarproperties.
- They also build and sell their own builder floors, roughly ₹1.85–3.5 Cr (Housing.com lists Sectors 9, 14, 15, 16).
- On 28 Dec 2026 they started 4 boosted Instagram posts ("DECK", "Luxuria", "Rent", "Shop"). All use "Visit profile", with no lead form and no WhatsApp button, and get small reach. My pitch: switch to WhatsApp / lead-form campaigns.
- The listing we are demoing is **"Luxuria"**:
  - 300 sq yd, 4 BHK builder floor, Sector 89, Greater Faridabad.
  - Ready to move.
  - 4 bathrooms, servant room, wardrobes in all rooms.
  - Stilt parking for 2 cars.
  - "Starting @2.5 Cr".
- RERA: Kesar's other small floors show "RERA Not Applicable" on Housing.com. **Confirm this floor with Kesar** before any public ad.
- Approximate distances (sector-level, still to be verified on Google Maps):
  - Nearest metro (Old Faridabad / Badkal Mor): ~5–6 km
  - K.R. Mangalam World School: ~1 km
  - Amrita Hospital (Sec 88): nearby
  - Old Faridabad railway station: ~7 km
  - IGI Airport: ~38 km

## The file you are improving: `Kesar_Sector89_Demo.html`
This is a scroll-driven "3D film" sales page for the Luxuria floor. I want to show it to Kesar as a pitch. It's self-contained, about 2 MB, with images embedded as base64. The UI is black, which I prefer.

**Edit the source, not the big HTML:**
- `film_template.html` holds the real code: HTML, CSS and Three.js r128 from cdnjs.
- `build_film.py` embeds the images from `photo/` into the template and writes `Kesar_Sector89_Demo.html`. Run `python3 build_film.py` after every change.
- `photo/*_web.jpg` are the interior photos, already cleaned with AI (logo and text removed). They were taken from Kesar's own Reel.
- `photo/facade_web.jpg` is the front of the building, perspective-corrected. `photo/thumb_web.jpg` is a small thumbnail.

**How the page works now:**
- **Scene A:**
  - Starts in the sky, with a sky-dome shader and an environment map built from a gradient (PMREM).
  - The camera flies down over a procedural neighbourhood. It uses InstancedMesh, with one mesh per colour, because instanceColor broke in testing.
  - It then orbits the hero building, which is a box whose front face is the real facade photo.
  - Finally it enters through a window. Camera keyframes use smootherstep easing.
- **Scene B:** the interior photos sit on planes that the camera "dollies" through one after another, with a caption for each room. The order is: living, feature wall, dining, lounge, bedroom, balcony.
- **Overlays:**
  - Title card.
  - Pin "Sector 89, Greater Faridabad".
  - Home card with the real photo thumbnail.
  - End card with a facts list, a WhatsApp link (wa.me/919773517555 with a prefilled message), a tel: link, and a note: "illustrative 3D, interiors from the walkthrough video, sample page prepared by Legitray as a demo, not published".
- **Controls:** "Play film" (about 52 s autoplay) and "Skip". Scroll progress is smoothed.

## What I want from you
Make this the **best possible version** for a pitch to Kesar:
1. Make it feel premium and realistic: smoother camera, better lighting and colours, nicer transitions between rooms, better typography.
2. It must work well **on a phone in portrait**, because Kesar will open it on his phone. Keep it fast to load.
3. Ideas I've liked, if you can do them well:
   - A small location section with the distances above, marked "approx.".
   - A simple enquiry form that opens WhatsApp.
   - A Hindi/English toggle.
   - Optional soft music (original or royalty-free only).
   - A room menu.
4. Explain to me in simple Hindi what you changed. Then tell me how to open the file and check it on my phone.

## Rules: please follow them
- **Don't publish or host this page anywhere public**, and don't post Kesar's photos, without Kesar's written permission. It's a private demo.
- Show the location only at **sector level**. Don't show the exact plot address or map pin unless Kesar allows it.
- **No fake claims**:
  - No invented prices, reviews, "sold out", guaranteed returns or "price will surely rise".
  - Keep "approx." on distances.
  - Keep the "illustrative 3D" note.
- Don't use other people's YouTube videos, music or copyrighted images.
- If anything shows an AI-generated person, label it "AI" wherever it's shared publicly.
- Never ask me for passwords. Don't put any API keys in the file.

## Other work from the earlier chat (for context only)
- A 40-second presenter Reel for this listing. It uses an AI presenter made in Google Flow, placed in front of Kesar's footage, with cards for metro, school and price, and a WhatsApp end card. The last clip is being re-made so that "आज ही WhatsApp कीजिए" ends with a falling tone and a finger pointing up to the button.
- Next on my list: a cash-flow plan for Legitray (AI tools, travel and other monthly costs versus client fees).
