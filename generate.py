# =================================================================
# GENERATE.PY  —  Run ONCE in the terminal:  python3 generate.py
#
# Writes each product's instructions ONCE in English, auto-translates
# into 40 languages, makes an audio file for each, and saves
# content.json that the app reads.
#
# SAFE TO RE-RUN: it skips audio files that already exist, so if the
# run is interrupted, just run it again and it continues.
#
# To add a product later: add it to PRODUCTS in English, run again.
# =================================================================

import os
import json
from gtts import gTTS
from deep_translator import GoogleTranslator

# ---------------- 20 PRODUCTS (English only) ----------------
PRODUCTS = {
    "Tangram (toy)":
        "Tangram is a puzzle made of seven flat shapes. Arrange all seven pieces "
        "to form a shape without overlapping them. Start with the two large "
        "triangles, then fit the smaller pieces around them.",
    "Judo (toy)":
        "This Judo toy teaches balance and grip. Stand the two figures facing each "
        "other. Press the levers to make them grip, and tip your opponent off "
        "balance to win the round.",
    "Building Blocks (toy)":
        "Connect the blocks by pressing them firmly together. Build towers, houses "
        "or any shape you like. To take apart, gently twist and pull the blocks.",
    "Spinning Top (toy)":
        "Wind the string tightly around the top. Hold the string end and throw the "
        "top down with a quick pull. Practice on a smooth, flat surface.",
    "Power Bank":
        "Charge the power bank fully before first use. Connect your phone using the "
        "cable. The lights show the remaining battery. Keep it away from heat and "
        "water.",
    "Electric Kettle":
        "Fill the kettle with water between the minimum and maximum marks. Place it "
        "on the base and switch it on. It turns off automatically when the water "
        "boils. Never switch it on when empty.",
    "Table Fan":
        "Attach the blade and front guard, then tighten the cap. Place the fan on a "
        "flat surface. Use the buttons to set the speed. Keep fingers away from the "
        "moving blades.",
    "Bluetooth Speaker":
        "Charge the speaker before use. Turn it on and enable Bluetooth on your "
        "phone. Select the speaker from the list to connect. Play your music once "
        "paired.",
    "LED Desk Lamp":
        "Plug in the lamp or charge it if it has a battery. Press the button to turn "
        "it on. Hold the button to change brightness. Adjust the arm to direct the "
        "light.",
    "Hair Dryer":
        "Plug in the dryer and select the heat and speed setting. Hold it a short "
        "distance from your hair. Use the cool setting to finish. Switch off and "
        "unplug after use.",
    "Mixer Grinder":
        "Add ingredients to the jar and close the lid tightly. Fix the jar onto the "
        "base. Select a speed and run in short bursts. Switch off before opening the "
        "lid.",
    "Pressure Cooker":
        "Add food and water, then close the lid firmly until it locks. Place the "
        "weight on top and heat on medium. Count the whistles as per your recipe. "
        "Let the pressure release fully before opening.",
    "Gas Lighter":
        "Hold the lighter near the burner. Press the trigger to create a spark and "
        "light the gas. Keep it away from children and store it dry.",
    "Foldable Study Table":
        "Open the table and push the legs outward until they lock. Make sure both "
        "legs click firmly before placing anything on top. To fold, release the "
        "locks and press the legs inward.",
    "Wall Shelf":
        "Mark the drill points using the holes in the bracket. Drill the holes, "
        "insert the plugs, and fix the brackets with screws. Place the shelf on the "
        "brackets and tighten.",
    "Plastic Storage Rack":
        "Push each shelf onto the side poles until it clicks. Build it on a flat "
        "floor. Make sure all corners are level before loading items. Do not "
        "overload the top shelf.",
    "Office Chair":
        "Attach the wheels to the base until they click. Fix the gas lift, then place "
        "the seat on top. Use the lever to adjust the height. Sit gently to test it.",
    "Wall Clock":
        "Insert the battery in the correct direction. Set the time using the knob at "
        "the back. Hang it on a nail through the back hole. Check that it is "
        "straight.",
    "Water Bottle (insulated)":
        "Wash before first use. Fill with hot or cold liquid below the rim. Close the "
        "lid tightly to avoid leaks. Do not microwave the bottle.",
    "Umbrella (foldable)":
        "Slide the runner up to open the umbrella fully until it locks. Press the "
        "button or release the catch to close. Fold the ribs neatly and secure the "
        "strap.",
}

# ---------------- 40 LANGUAGES (name -> code) ----------------
# Indian languages
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Urdu": "ur",
    "Odia": "or",
    "Assamese": "as",
    "Nepali": "ne",
    "Sanskrit": "sa",
    "Sindhi": "sd",
    # Foreign / world languages
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Indonesian": "id",
    "Vietnamese": "vi",
    "Thai": "th",
    "Turkish": "tr",
    "Dutch": "nl",
    "Polish": "pl",
    "Ukrainian": "uk",
    "Greek": "el",
    "Hebrew": "iw",
    "Swahili": "sw",
    "Filipino": "tl",
    "Persian": "fa",
    "Malay": "ms",
    "Romanian": "ro",
}

# gTTS uses slightly different codes for a few languages than the translator.
# Map: translator_code -> gtts_code  (only where they differ)
GTTS_FIX = {
    "zh-CN": "zh-CN",
    "iw": "iw",      # Hebrew
    "tl": "tl",      # Filipino
}

os.makedirs("audio", exist_ok=True)
data = {}

total = len(PRODUCTS) * len(LANGUAGES)
count = 0

for product, english_text in PRODUCTS.items():
    data[product] = {}
    safe_product = product.split(" (")[0].strip().replace(" ", "_").lower()

    for lang_name, lang_code in LANGUAGES.items():
        count += 1
        try:
            # 1. translate (English stays as-is)
            if lang_code == "en":
                text = english_text
            else:
                text = GoogleTranslator(source="en", target=lang_code).translate(english_text)

            # 2. audio file path
            audio_file = f"audio/{safe_product}_{lang_code}.mp3"
            gtts_code = GTTS_FIX.get(lang_code, lang_code)

            # skip if audio already made (resume support)
            if not os.path.exists(audio_file):
                gTTS(text=text, lang=gtts_code).save(audio_file)

            data[product][lang_name] = {"text": text, "audio": audio_file}
            print(f"[{count}/{total}] {product} / {lang_name}")

        except Exception as e:
            # if one language fails, skip it but keep going
            print(f"  SKIPPED {product} / {lang_name}: {e}")

# save the data file the app reads
with open("content.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\nALL DONE — content.json and audio files created.")
