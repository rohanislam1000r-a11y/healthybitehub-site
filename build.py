#!/usr/bin/env python3
"""HealthyBiteHub final static site generator (Netlify-ready)."""
import os, re, shutil, json, html, urllib.parse
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
IMG_SRC = os.path.expanduser("~/workspace/imagine_media")
BASE = "https://healthybitehub.pages.dev"  # Cloudflare Pages (migrated 2026-12-06; was netlify.app)
AMAZON_TAG = "healthybitehu-20"  # user's Amazon Associate Store ID, provided by user 2026-12-04

def amz(q):
    link = "https://www.amazon.com/s?k=" + q.replace(" ", "+")
    if AMAZON_TAG:
        link += "&tag=" + AMAZON_TAG
    return link

RECIPES = [
 dict(slug="15-minute-high-protein-chicken-bowl", title="15 Minute High Protein Chicken Bowl for Gym Guys",
      cat="15 Min", board="15 Minute Easy Protein Recipes", img="HealthyBiteHub-pin-15min-chicken-bowl.jpg",
      prep=5, cook=10, servings=1, protein=52, cal=540, carbs=38, fat=18,
      desc="15-minute high protein chicken bowl with grilled chicken, quinoa, egg and avocado — 52g protein, perfect post-workout meal for muscle gain.",
      hero="grilled chicken, fluffy quinoa, a jammy egg and creamy avocado",
      main="chicken breast", base="quinoa",
      ingredients=["200g chicken breast, sliced","1 cup cooked quinoa","1 boiled egg, halved","1/2 avocado, sliced","1 cup baby spinach","1/2 cup cherry tomatoes, halved","1 tsp olive oil","1/2 tsp smoked paprika","1/2 tsp garlic powder","Salt and black pepper to taste","1 tsp lemon juice","1 tsp sesame seeds"],
      steps=["Pat the chicken dry and season it with paprika, garlic powder, salt and pepper. Dry chicken browns better and tastes far better than wet chicken.","Heat the olive oil in a non-stick pan over medium-high heat. Cook the chicken for 4 to 5 minutes per side until golden and cooked through, then rest it for 2 minutes.","While the chicken cooks, warm the quinoa and season it lightly with salt and a squeeze of lemon juice.","Slice the rested chicken against the grain so every bite stays tender.","Build the bowl: spinach first, then quinoa, then arrange the chicken, egg, avocado and tomatoes in sections.","Finish with sesame seeds, another squeeze of lemon and a pinch of salt on the avocado. Serve right away."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="30-minute-salmon-protein-bowl", title="30 Minute Salmon Protein Bowl for Muscle Gain",
      cat="30 Min", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-30min-salmon-bowl.jpg",
      prep=10, cook=20, servings=1, protein=46, cal=610, carbs=42, fat=26,
      desc="30-minute salmon protein bowl with crispy salmon, sweet potato, kale and pumpkin seeds — 46g protein, high protein, easy and filling for muscle gain.",
      hero="crispy salmon, roasted sweet potato, massaged kale and crunchy pumpkin seeds",
      main="salmon fillet", base="sweet potato",
      ingredients=["180g salmon fillet, skin on","1 medium sweet potato, cubed","2 cups kale, stems removed","1 tbsp pumpkin seeds","1 tsp olive oil, plus 1 tsp for the kale","1/2 tsp smoked paprika","1/2 tsp garlic powder","Salt and black pepper","1 tsp lemon juice","1 tsp honey (optional glaze)","1/2 tsp chilli flakes"],
      steps=["Heat the oven to 200°C (400°F). Toss the sweet potato cubes with half the oil, salt and paprika, then roast for 18 to 20 minutes until crisp at the edges.","Pat the salmon very dry and season the flesh side. Place it skin-side down in a cold non-stick pan, turn the heat to medium and press gently for 10 seconds.","Cook the salmon mostly on the skin side for 6 to 7 minutes until the skin is crisp, then flip for 30 seconds only. Rest it skin-side up.","Massage the kale with the remaining oil, lemon juice and a pinch of salt for 30 seconds until it turns dark and soft.","Build the bowl with kale and sweet potato, lay the salmon on top and finish with pumpkin seeds, chilli flakes and the honey if you use it."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Baking Sheet Tray","oven baking sheet tray"),("Fish Spatula","fish turner spatula")]),
 dict(slug="45-minute-meal-prep-for-muscle-gain", title="45 Minute Meal Prep for Muscle Gain",
      cat="45 Min", board="45 Minute Meal Prep Recipes", img="HealthyBiteHub-pin-45min-meal-prep.jpg",
      prep=10, cook=35, servings=4, protein=48, cal=580, carbs=45, fat=16,
      desc="Make 4 high protein meal prep boxes in 45 minutes — chicken, rice, broccoli and eggs, 48g protein each. Easy weekly gym meal prep for busy guys.",
      hero="four identical boxes of sliced chicken, rice, broccoli and eggs, ready for the week",
      main="chicken breast", base="rice",
      ingredients=["800g chicken breast","2 cups uncooked rice (about 4 cups cooked)","600g broccoli florets","4 eggs","2 tbsp olive oil","2 tsp smoked paprika","2 tsp garlic powder","1 tsp onion powder","Salt and black pepper","1 lemon, cut into wedges","Chilli flakes to serve"],
      steps=["Start the rice first, because it cooks while you do everything else. Rinse it, cook it, then leave it covered off the heat to steam.","Boil the eggs for 9 minutes, cool them in cold water and peel. Firm yolks keep best over four days.","Season all the chicken with paprika, garlic powder, onion powder, salt and pepper. Sear in a hot pan with olive oil, 6 to 7 minutes per side, and rest before slicing.","In the same pan, char the broccoli with a splash of water and a lid for 3 to 4 minutes so it stays green and slightly crisp.","Slice the chicken. Divide rice, chicken, broccoli and one egg between four containers.","Add a lemon wedge to each box. Cool fully before sealing, then refrigerate for up to 4 days."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Rice Cooker","electric rice cooker"),("Large Non-Stick Pan","large non stick frying pan")]),
 dict(slug="15-minute-egg-breakfast", title="15 Minute Egg Breakfast - High Protein 32g",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-egg-breakfast.jpg",
      prep=5, cook=10, servings=1, protein=32, cal=430, carbs=12, fat=28,
      desc="15-minute high protein egg breakfast bowl with eggs, chicken, avocado and greens — 32g protein to start your day full and ready to train.",
      hero="grilled eggs with golden yolks, sliced chicken, avocado, spinach and cherry tomatoes",
      main="eggs and chicken", base="leafy greens and oats",
      ingredients=["2 eggs","100g cooked chicken breast, sliced","1/2 avocado, sliced","2 cups baby spinach","1/2 cup cherry tomatoes, halved","2 tbsp rolled oats or cooked grains","1 tsp olive oil or butter","Salt, black pepper and chilli flakes","1 tsp sesame and pumpkin seeds mixed"],
      steps=["Boil the eggs for 6 and a half minutes for jammy yolks, or 9 minutes if you prefer them firm. Cool in cold water and peel carefully.","Warm the sliced chicken in a small pan with the oil until the edges turn golden. Push it to one side of the pan.","Wilt the spinach in the same pan for 30 seconds with a pinch of salt. It looks like a lot and cooks down to almost nothing.","Halve the eggs and season the yolks with salt, pepper and chilli flakes.","Build the bowl on the spinach: chicken, eggs, avocado, tomatoes and the oats or grains.","Scatter the seeds over the top and eat it warm, ideally within a few minutes of building it."],
      products=[("Egg Cooker","electric egg cooker"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Meal Prep Bowls","ceramic meal prep bowls")]),
 dict(slug="post-workout-protein-meal", title="Post-Workout Protein Meal - 30 Min, 45g Protein",
      cat="Post-Workout", board="Post Workout Meals", img="HealthyBiteHub-pin-postworkout-meal.jpg",
      prep=8, cook=22, servings=1, protein=45, cal=620, carbs=55, fat=18,
      desc="Post-workout protein meal in 30 minutes — grilled chicken, rice, broccoli, sweet potato and egg with 45g protein to refuel after training.",
      hero="a chicken and rice bowl with broccoli, sweet potato, a boiled egg and a chocolate protein shake",
      main="chicken breast", base="rice",
      ingredients=["200g chicken breast","1 cup cooked rice","1 cup broccoli florets","1/2 medium sweet potato, roasted or microwaved","1 boiled egg","1 tsp olive oil","1 tsp soy sauce or coconut aminos","1/2 tsp garlic powder","Salt and black pepper","For the shake: 1 scoop chocolate protein powder, 250ml milk, ice"],
      steps=["Cook the sweet potato first: microwave it whole for 6 to 8 minutes, turning once, until soft. This saves 20 minutes versus the oven.","Season and sear the chicken in olive oil, 5 to 6 minutes per side. Add the soy sauce in the last minute so it glazes instead of burning.","Steam or pan-char the broccoli for 3 to 4 minutes. Keep it bright green; grey broccoli has lost the texture battle.","Slice the chicken and build the bowl over warm rice with broccoli, sweet potato and the halved egg.","Blend the shake while the bowl rests: protein powder, cold milk and a handful of ice, 30 seconds.","Eat within an hour or so of training, and drink the shake alongside rather than instead of the meal."],
      products=[("Blender for Shakes","personal blender for protein shakes"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="protein-smoothie-and-snacks", title="Protein Smoothie & Snacks - 10 Minute High Protein",
      cat="Smoothies & Snacks", board="Protein Snacks & Smoothies", img="HealthyBiteHub-pin-protein-smoothie-snacks.jpg",
      prep=10, cook=0, servings=1, protein=35, cal=480, carbs=42, fat=20,
      desc="10-minute banana protein smoothie with oats, peanut butter, almonds and protein powder — 35g protein. An easy high protein snack for gym guys.",
      hero="a thick banana and oat smoothie with peanut butter, almonds and a scoop of protein powder",
      main="protein powder and banana", base="oats and milk",
      ingredients=["1 ripe banana","1 scoop vanilla or unflavoured protein powder (about 30g)","250ml milk or Greek yogurt drink","3 tbsp rolled oats","1 tbsp peanut butter","6 to 8 almonds","1/2 tsp cinnamon","A handful of ice","1 tsp honey (optional)"],
      steps=["Add the milk to the blender first, then the protein powder. Liquid first stops the powder sticking to the bottom.","Add the banana in chunks, the oats, peanut butter, cinnamon and honey if you use it.","Blend for 45 to 60 seconds, longer than feels necessary. Oats need the extra time to go completely smooth.","Add the ice and blend for 15 more seconds for a thick, cold finish.","Pour, top with the chopped almonds and drink it fresh. Smoothies with oats thicken as they sit."],
      products=[("Personal Blender","personal blender for protein shakes"),("Whey Protein Powder","whey protein powder"),("Glass Straws Set","reusable glass straws set")]),
 dict(slug="chicken-bowl-variation-sweet-potato-avocado", title="30 Minute Chicken Protein Bowl with Sweet Potato & Avocado",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-chicken-bowl-variation.jpg",
      prep=10, cook=20, servings=1, protein=50, cal=590, carbs=40, fat=22,
      desc="30-minute chicken protein bowl with grilled chicken, sweet potato, avocado and greens — 50g protein. A fresh take on the classic gym chicken bowl.",
      hero="grilled chicken over greens with roasted sweet potato wedges and sliced avocado",
      main="chicken breast", base="sweet potato",
      ingredients=["200g chicken breast","1 medium sweet potato, cut into wedges","1/2 avocado, sliced","2 cups mixed greens","1 tsp olive oil","1 tsp smoked paprika","1/2 tsp cumin","Salt and black pepper","1 tbsp Greek yogurt","1 tsp lime juice","1 tsp hot sauce (optional)"],
      steps=["Roast the sweet potato wedges at 200°C (400°F) with half the oil, salt and cumin for 18 to 20 minutes.","Season the chicken with paprika, salt and pepper and sear it 5 to 6 minutes per side. Rest, then slice.","Stir the yogurt with lime juice, a pinch of salt and hot sauce for a quick sauce that takes 20 seconds.","Build the bowl on the greens: wedges first, then chicken and avocado.","Spoon the sauce over the chicken rather than the whole bowl, so the greens stay crisp."],
      products=[("Air Fryer","air fryer large"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="vegetarian-protein-bowl", title="30 Minute Vegetarian Protein Bowl for Muscle Gain",
      cat="30 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-vegetarian-protein.jpg",
      prep=10, cook=20, servings=1, protein=38, cal=560, carbs=52, fat=20,
      desc="No meat, no problem — tofu, chickpeas, quinoa and broccoli in one high protein vegetarian bowl with 38g protein, ready in 30 minutes.",
      hero="crispy tofu, roasted chickpeas, quinoa and charred broccoli in one deep bowl",
      main="tofu and chickpeas", base="quinoa",
      ingredients=["150g firm tofu, pressed and cubed","1 cup cooked chickpeas, drained","3/4 cup cooked quinoa","1 cup broccoli florets","1 tbsp olive oil","1 tsp smoked paprika","1/2 tsp turmeric","1 tbsp soy sauce","1 tbsp tahini","1 tsp lemon juice","Salt and black pepper"],
      steps=["Press the tofu between paper towels for 5 minutes. This one step is the difference between soggy and crispy tofu.","Toss tofu and chickpeas with oil, paprika, turmeric, salt and half the soy sauce. Roast or air-fry at 200°C (400°F) for 15 to 18 minutes.","Char the broccoli in a dry hot pan for 4 minutes, then add a splash of water and the rest of the soy sauce.","Whisk tahini, lemon juice and 2 tablespoons of warm water into a pourable sauce.","Build the bowl on quinoa, top with tofu, chickpeas and broccoli, and pour the sauce over everything."],
      products=[("Air Fryer","air fryer large"),("Tofu Press","tofu press"),("Cast Iron Skillet","cast iron skillet")]),
 dict(slug="budget-gym-food", title="Budget Gym Food - 20 Minute High Protein, Low Cost",
      cat="20 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-budget-gym-food.jpg",
      prep=5, cook=15, servings=2, protein=42, cal=520, carbs=48, fat=15,
      desc="Budget gym food that still hits your target — eggs, beans, rice and chicken with 42g protein in 20 minutes. Cheap, filling and student friendly.",
      hero="a big pan of rice, beans, shredded chicken and eggs that costs very little per portion",
      main="chicken, eggs and beans", base="rice",
      ingredients=["300g chicken breast or thigh","1 cup uncooked rice (about 2 cups cooked)","1 can (400g) beans, drained (kidney or black beans)","3 eggs","1 onion, chopped","2 cloves garlic, minced","1 tbsp oil","1 tsp paprika","1 tsp cumin","Salt and black pepper","Frozen peas, a handful (optional)"],
      steps=["Cook the rice and keep it warm. Day-old rice works even better here if you have it.","Sear the chicken with oil, salt, paprika and cumin, 6 to 7 minutes per side. Rest it, then shred or slice it.","In the same pan, soften the onion and garlic for 2 minutes. Add the beans and peas and warm them through.","Push everything to one side, scramble the eggs in the empty space, then fold them through the rice and beans.","Return the chicken on top, taste for salt, and serve straight from the pan. Two generous portions, done."],
      products=[("Rice Cooker","electric rice cooker"),("Large Non-Stick Pan","large non stick frying pan"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="high-protein-overnight-oats-with-chia", title="High-Protein Overnight Oats with Chia - 48g Protein, 10 Min Prep",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-overnight-oats-chia.jpg",
      prep=10, cook=0, servings=1, protein=48, cal=580, carbs=72, fat=11,
      desc="High-protein overnight oats with chia, Greek yogurt and protein powder — 48g protein, 10 minutes prep, no cooking. The easiest gym breakfast ever.",
      hero="creamy overnight oats with chia seeds, Greek yogurt, blueberries and banana",
      main="Greek yogurt and protein powder", base="rolled oats",
      ingredients=["1/2 cup rolled oats","1 tbsp chia seeds","1 scoop vanilla protein powder (about 30g)","150g Greek yogurt","1/2 cup milk","1/2 banana, sliced","1/2 cup blueberries","1 tsp honey (optional)","1/2 tsp vanilla extract","A pinch of salt"],
      steps=["Add the oats, chia seeds and protein powder to a jar or a bowl with a lid. Stir the dry ingredients together first so the protein powder does not clump when the liquid goes in.","Add the Greek yogurt, milk, vanilla and salt. Stir hard for 30 seconds until everything is combined and no dry powder is left.","Top with the banana slices and blueberries, then drizzle the honey over the top if you use it.","Seal the jar and refrigerate for at least 4 hours, ideally overnight. The oats and chia soak up the liquid and turn thick and creamy.","Eat it cold straight from the fridge, or warm it in the microwave for 60 seconds and stir. Make two or three jars on Sunday and breakfast is sorted until Wednesday."],
      products=[("Whey Protein Powder","whey protein powder"),("Meal Prep Bowls","ceramic meal prep bowls"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="marry-me-chicken-with-white-beans", title="Marry Me Chicken with White Beans - 55g Protein, 35 Minutes",
      cat="Dinner", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-marry-me-chicken.jpg",
      prep=10, cook=25, servings=2, protein=55, cal=540, carbs=30, fat=22,
      desc="Creamy Marry Me chicken with white beans in a sun-dried tomato spinach sauce — 55g protein per serving, ready in 35 minutes, no heavy cream.",
      hero="sliced golden chicken in a creamy sun-dried tomato sauce with white beans, spinach and parmesan",
      main="chicken breast", base="white beans",
      ingredients=["400g chicken breast","1 can (400g) cannellini beans, drained and rinsed","150g cottage cheese, blended smooth","1/2 cup sun-dried tomatoes in oil, drained and chopped","2 cups baby spinach","3 cloves garlic, minced","1 tsp Italian seasoning","1/2 tsp smoked paprika","1/2 tsp chilli flakes","1 tbsp olive oil","30g parmesan, shaved","Salt and black pepper"],
      steps=["Season the chicken with Italian seasoning, paprika, salt and pepper. Sear it in olive oil over medium-high heat for 5 to 6 minutes per side until golden, then set it aside to rest.","In the same pan, soften the garlic for 30 seconds, then add the sun-dried tomatoes and chilli flakes and cook for 1 minute.","Pour in the blended cottage cheese and stir until the sauce turns smooth and creamy. It thickens fast, so keep the heat low.","Add the white beans and spinach and simmer for 3 to 4 minutes until the spinach wilts and the beans are hot through.","Slice the rested chicken and return it to the pan, spooning the sauce over the top. Finish with shaved parmesan and serve over rice or with crusty bread."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="whipped-cottage-cheese-sweet-potato-protein-bowl", title="Whipped Cottage Cheese & Sweet Potato Protein Bowl - 45g Protein, 15 Minutes",
      cat="15 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-cottage-cheese-bowl.jpg",
      prep=5, cook=10, servings=1, protein=45, cal=650, carbs=42, fat=26,
      desc="Viral hot honey cottage cheese bowl — whipped cottage cheese, sweet potato, taco chicken and avocado. 45g protein in 15 minutes, no oven needed.",
      hero="whipped cottage cheese with roasted sweet potato, taco-seasoned chicken, avocado and a hot honey drizzle",
      main="cottage cheese and chicken", base="sweet potato",
      ingredients=["150g cottage cheese","120g ground chicken","1 medium sweet potato, cubed","1/2 avocado, sliced","1 tbsp pumpkin seeds","2 tsp hot honey (honey with a pinch of chilli flakes)","1 tsp olive oil","1 tsp taco seasoning (chilli powder, cumin, paprika, garlic powder)","2 spring onions, chopped","1 tsp lime juice","Salt and black pepper"],
      steps=["Microwave the sweet potato first: put the cubes in a bowl with a splash of water, cover, and microwave for 6 to 7 minutes until soft. This is the whole speed trick — the oven version takes 25 minutes.","While the potato cooks, heat the olive oil in a pan over medium-high heat. Add the ground chicken and the taco seasoning, breaking it into small crumbles, and cook for 5 to 6 minutes until browned.","Whip the cottage cheese: blitz it in a blender or food processor for 30 seconds until completely smooth and creamy. No blender? Mash it hard with a fork — it stays a little textured and still tastes great.","Build the bowl: spread the whipped cottage cheese as the base, then arrange the hot sweet potato, the seasoned chicken and the avocado slices in sections on top.","Drizzle the hot honey over everything, scatter the pumpkin seeds and spring onions, and finish with lime juice, salt and pepper. Eat it right away, while the potato is still warm against the cool cottage cheese."],
      products=[("Personal Blender","personal blender for protein shakes"),("Digital Kitchen Scale","digital kitchen food scale"),("Non-Stick Frying Pan","non stick frying pan 28cm")]),
 dict(slug="smash-burger-tacos-high-protein", title="Smash Burger Tacos - High Protein, 40g Protein, 20 Minutes",
      cat="20 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-smash-burger-tacos.jpg",
      prep=5, cook=15, servings=2, protein=40, cal=560, carbs=32, fat=28,
      desc="Smash burger tacos with crispy beef, melted cheddar, pickles and burger sauce — 40g protein in 20 minutes. Viral taco night, gym style.",
      hero="two smash burger tacos with crispy beef, melted cheddar, pickles, red onion, lettuce and burger sauce",
      main="lean ground beef", base="flour tortillas",
      ingredients=["350g lean ground beef","4 small flour tortillas","2 slices cheddar cheese","8 small pickles (dill), diced","1/2 red onion, finely diced","1 cup shredded lettuce","3 tbsp Greek yogurt","1 tbsp mayonnaise","1 tbsp ketchup","1 tsp mustard","1 tsp pickle juice","1 tsp olive oil","1 tsp smoked paprika","1/2 tsp garlic powder","Salt and black pepper"],
      steps=["Mix the burger sauce first: stir the Greek yogurt, mayonnaise, ketchup, mustard and pickle juice together with a pinch of salt. Set it aside — it gets better while the beef cooks.","Divide the beef into 4 equal balls. Season with paprika, garlic powder, salt and pepper. Press each ball flat onto a tortilla, spreading the meat right to the edges in a thin, even layer.","Heat the olive oil in a large pan over high heat until it just starts to smoke. Place a tortilla meat-side down and press hard with a spatula for 10 seconds. Cook for 2 to 3 minutes until the beef is deeply browned and crispy at the edges.","Flip, lay a half slice of cheddar on the beef, and cook for 1 more minute until the cheese melts and the tortilla crisps. Repeat with the rest.","Top each taco with lettuce, pickles and red onion, drizzle generously with the burger sauce, and eat right away while the beef is still crispy."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="hot-honey-salmon-rice-bowl", title="Hot Honey Salmon Rice Bowl - 46g Protein, 25 Minutes",
      cat="30 Min", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-hot-honey-salmon.jpg",
      prep=10, cook=15, servings=1, protein=46, cal=640, carbs=55, fat=26,
      desc="Hot honey salmon rice bowl with sweet-spicy glazed salmon, jasmine rice, avocado and edamame — 46g protein in 25 minutes, restaurant flavour.",
      hero="glossy hot-honey glazed salmon over jasmine rice with avocado, edamame, cucumber and shredded carrots",
      main="salmon fillet", base="jasmine rice",
      ingredients=["180g salmon fillet, skin on","1 cup cooked jasmine rice","1/2 avocado, sliced","1/2 cup shelled edamame","1/2 cucumber, sliced","1/2 cup shredded carrots","2 tsp honey","1 tsp hot sauce","1 tsp soy sauce","1/2 tsp rice vinegar","1 tsp olive oil","1 tsp sesame seeds","2 spring onions, chopped","Salt and black pepper"],
      steps=["Whisk the glaze first: honey, hot sauce, soy sauce and rice vinegar in a small bowl. Sweet, spicy, salty and sharp - that balance is the whole dish, so taste it and adjust the hot sauce to your heat level.","Pat the salmon very dry and season with salt and pepper. Heat the olive oil in a pan over medium-high heat and cook the salmon skin-side down for 5 to 6 minutes without moving it, until the skin is crisp and the flesh is almost cooked through.","Flip the salmon, pour the glaze over it and let it bubble for 60 to 90 seconds, spooning it over the fish until it turns glossy and sticky. Take the pan off the heat before the honey can burn.","Warm the rice and edamame together - 90 seconds in the microwave does it - and season the rice with a pinch of salt.","Build the bowl: rice first, then the glazed salmon, avocado, edamame, cucumber and carrots in sections. Spoon any glaze left in the pan over the salmon, scatter sesame seeds and spring onions, and eat it while the salmon is still warm against the cool cucumber."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Fish Spatula","fish turner spatula"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="cottage-cheese-alfredo-pasta-with-chicken", title="Cottage Cheese Alfredo Pasta with Chicken - 58g Protein, 30 Minutes",
      cat="30 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-cottage-cheese-alfredo.jpg",
      prep=10, cook=20, servings=2, protein=58, cal=620, carbs=62, fat=18,
      desc="Cottage cheese Alfredo pasta with chicken — silky blended cottage cheese sauce, fettuccine and spinach. 58g protein in 30 minutes.",
      hero="fettuccine in a silky cottage cheese Alfredo sauce with sliced grilled chicken, spinach and shaved parmesan",
      main="chicken breast and cottage cheese", base="fettuccine pasta",
      ingredients=["240g chicken breast","160g fettuccine pasta (dry weight)","180g cottage cheese","20g parmesan, shaved, plus extra to serve","2 cups baby spinach","2 cloves garlic, minced","1 tsp butter","1 tsp olive oil","1 tsp lemon juice","1/2 tsp Italian seasoning","Salt and plenty of black pepper"],
      steps=["Cook the fettuccine in well-salted water until just al dente. Before draining, save a full cup of the starchy pasta water - it is the secret to a silky sauce, so do not skip this.","While the pasta cooks, season the chicken with Italian seasoning, salt and pepper and sear it in olive oil for 5 to 6 minutes per side until golden. Rest it, then slice it.","Blend the cottage cheese with the lemon juice until completely smooth, with no curds left. Thirty seconds in a blender and it looks exactly like cream.","In the pasta pan, melt the butter, soften the garlic for 30 seconds, then add the drained pasta with half a cup of pasta water. Take the pan OFF the heat and stir in the blended cottage cheese - off the heat is what keeps it silky instead of grainy.","Fold in the spinach until it just wilts, add the parmesan and lots of black pepper, and loosen with more pasta water until every strand shines. Serve in bowls with the sliced chicken on top and extra parmesan."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),

dict(slug="greek-yogurt-butter-chicken", title="Greek Yogurt Butter Chicken - 58g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-greek-yogurt-butter-chicken.jpg",
      prep=10, cook=20, servings=2, protein=58, cal=640, carbs=48, fat=20,
      desc="Greek yogurt butter chicken in a creamy tomato sauce over basmati rice — 58g protein in 30 minutes. Butter chicken flavour, gym friendly.",
      hero="sliced chicken in a creamy orange tomato sauce with a Greek yogurt swirl over basmati rice and coriander",
      main="chicken breast", base="basmati rice",
      ingredients=["350g chicken breast","150g Greek yogurt, plus extra to swirl on top","1 tbsp butter","1 cup tomato passata","1 onion, finely chopped","3 cloves garlic, minced","1 tsp grated ginger","2 tsp garam masala","1 tsp smoked paprika","1/2 tsp turmeric","1 tsp honey","2 cups cooked basmati rice","Fresh coriander leaves","Salt and black pepper","1 tsp lemon juice"],
      steps=["Stir half the Greek yogurt with the garam masala, paprika, turmeric, lemon juice, salt and pepper. Coat the chicken in this marinade while you chop the onion - even 10 minutes makes the chicken noticeably more tender.","Melt the butter in a large pan over medium heat and soften the onion for 4 to 5 minutes until sweet and golden at the edges. Add the garlic and ginger for the last 30 seconds.","Lift the chicken out of the marinade and sear it in the pan for 5 to 6 minutes per side until golden. Set it aside to rest - it finishes in the sauce, so do not cook it to death here.","Pour the tomato passata into the same pan with the honey and a splash of water. Simmer for 5 minutes until it darkens slightly and tastes rich, not raw.","Take the pan off the heat and stir in the remaining Greek yogurt a spoon at a time. Off the heat is the whole trick - it keeps the sauce silky instead of splitting.","Slice the rested chicken, return it to the sauce and warm through for 2 minutes. Serve over basmati rice with a yogurt swirl and plenty of coriander."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),

dict(slug="high-protein-chicken-ramen", title="High-Protein Chicken Ramen - 52g Protein, 20 Minutes",
      cat="20 Min", board="Post Workout Meals", img="HealthyBiteHub-pin-protein-chicken-ramen.jpg",
      prep=5, cook=15, servings=1, protein=52, cal=580, carbs=55, fat=16,
      desc="High-protein chicken ramen with grilled chicken, jammy egg, edamame and chili crisp — 52g protein in 20 minutes. Comfort food, on target.",
      hero="ramen noodles in rich broth with sliced grilled chicken, a halved jammy egg, edamame, sweet corn, spring onions and chili crisp",
      main="chicken breast", base="ramen noodles",
      ingredients=["140g chicken breast","70g ramen noodles (dry)","1 egg","500ml chicken broth","1/2 cup edamame","1/4 cup sweet corn","1 tsp soy sauce","1 tsp miso paste","1 tsp chili crisp, plus extra to serve","2 spring onions, chopped","1 tsp olive oil","1/2 tsp garlic powder","Salt and black pepper"],
      steps=["Boil the egg first: 6 and a half minutes in boiling water, then straight into cold water. That timing gives you the jammy orange yolk in the photo - one minute more and it turns chalky.","Season the chicken with garlic powder, salt and pepper and sear it in olive oil for 5 to 6 minutes per side until golden. Rest it while the broth comes together, then slice it.","Bring the chicken broth to a simmer and stir in the soy sauce and miso paste until dissolved. Taste it now - this is your one chance to fix the salt before the noodles go in.","Cook the ramen noodles in the broth for 3 to 4 minutes, adding the edamame and sweet corn for the last minute so they stay bright and snappy.","Pour everything into a deep bowl, lay the sliced chicken on top and add the halved egg. Finish with spring onions and a spoon of chili crisp, and eat it hot and fast."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Egg Cooker","electric egg cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="high-protein-taco-salad-bowl", title="High-Protein Taco Salad Bowl - 50g Protein, 20 Minutes",
      cat="20 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-taco-salad-bowl.jpg",
      prep=8, cook=12, servings=1, protein=50, cal=600, carbs=40, fat=22,
      desc="High-protein taco salad bowl with seasoned chicken, black beans, corn, avocado and yogurt-lime drizzle — 50g protein in 20 minutes.",
      hero="seasoned diced chicken, black beans, sweet corn, avocado, cherry tomatoes and a yogurt drizzle over crisp romaine",
      main="chicken breast", base="black beans and romaine",
      ingredients=["120g chicken breast, diced","1 tsp taco seasoning","1/2 cup black beans, drained and rinsed","1/4 cup sweet corn","1 cup romaine lettuce, chopped","1/2 cup cherry tomatoes, halved","1/4 avocado, sliced","20g shredded cheddar","3 tbsp Greek yogurt","1 tsp lime juice","1 small handful tortilla chips, lightly crushed","1 tsp olive oil","Salt and black pepper"],
      steps=["Season the diced chicken with taco seasoning, salt and pepper. Small pieces cook fast and pick up more seasoning than one big piece.","Heat the olive oil in a non-stick pan over medium-high heat and cook the chicken for 5 to 6 minutes, stirring once or twice, until golden at the edges and cooked through.","While the chicken cooks, stir the Greek yogurt with lime juice and a pinch of salt. This takes 20 seconds and replaces sour cream and ranch in one move.","Build the bowl on the chopped romaine: black beans, sweet corn, tomatoes, avocado and the shredded cheddar in sections, so every spoonful gets a bit of everything.","Top with the hot chicken, drizzle the yogurt-lime sauce over it and finish with the crushed tortilla chips. Eat it right away, while the chips are still crisp."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="miso-salmon-rice-bowl", title="Miso Salmon Rice Bowl - 46g Protein, 25 Minutes",
      cat="30 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-miso-salmon-bowl.jpg",
      prep=10, cook=15, servings=1, protein=46, cal=700, carbs=58, fat=30,
      desc="Miso salmon rice bowl with jammy egg, edamame and spring onions — sweet-savoury miso glaze, 46g protein, ready in 25 minutes.",
      hero="miso-glazed salmon over rice with a halved jammy egg, edamame, spring onions and sesame seeds",
      main="salmon fillet", base="rice",
      ingredients=["160g salmon fillet","2 tbsp white miso paste","1 tsp honey","1 tsp soy sauce","1 tsp rice vinegar","1 tsp sesame oil","1 cup cooked rice","1 egg","1/2 cup edamame","2 spring onions, chopped","1 tsp sesame seeds","Pickled ginger, to serve (optional)"],
      steps=["Whisk the miso paste, honey, soy sauce, rice vinegar and sesame oil into a thick glaze. It should coat a spoon - if it is too thick, add a teaspoon of warm water.","Boil the egg for 6 and a half minutes, then straight into cold water. That timing gives you the jammy orange yolk in the photo - one minute more and it turns chalky.","Brush half the glaze over the salmon and cook it skin-side down in a dry non-stick pan over medium heat for 4 to 5 minutes, then flip for 1 minute. Brush the rest of the glaze on top while it rests.","Warm the rice and the edamame together - the edamame only needs the last minute in the pan or microwave, so it stays bright green.","Build the bowl on the rice: salmon, the halved egg, edamame, spring onions and sesame seeds, with pickled ginger on the side. Eat it while the salmon is still warm."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="teriyaki-chicken-rice-bowl", title="Teriyaki Chicken Rice Bowl - 48g Protein, 25 Minutes",
      cat="30 Min", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-teriyaki-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=48, cal=620, carbs=58, fat=16,
      desc="Teriyaki chicken rice bowl with glossy homemade glaze, jasmine rice, broccoli and carrots — 48g protein in 25 minutes, no bottled sauce.",
      hero="glossy sliced teriyaki chicken over jasmine rice with broccoli, shredded carrots, sesame seeds and spring onions",
      main="chicken breast", base="jasmine rice",
      ingredients=["180g chicken breast","1 cup cooked jasmine rice","1 cup broccoli florets","1/2 cup shredded carrots","2 tbsp low-sodium soy sauce","1 tbsp honey","1 tsp rice vinegar","1 clove garlic, grated","1/2 tsp grated ginger","1 tsp cornstarch mixed with 1 tbsp cold water","1 tsp olive oil","1 tsp sesame seeds","2 spring onions, chopped","Salt and black pepper"],
      steps=["Whisk the teriyaki glaze first: soy sauce, honey, rice vinegar, garlic and ginger in a small bowl. Homemade takes one minute and you control the sugar - bottled teriyaki can hide more sugar than a soda.","Pat the chicken dry, season with salt and pepper, and sear it in olive oil over medium-high heat for 5 to 6 minutes per side until golden. Rest it for 3 minutes so the juices stay in the meat, not on the board.","While the chicken rests, steam or pan-char the broccoli for 3 to 4 minutes until bright green and just tender. Grey, soft broccoli is where good bowls go to die.","Pour the glaze into the same hot pan and let it bubble for 30 seconds, scraping up the browned bits. Stir in the cornstarch slurry and cook for 1 more minute until the sauce turns glossy and coats a spoon.","Slice the chicken, lay it over warm jasmine rice with the broccoli and shredded carrots, and spoon the glaze generously over the chicken. Finish with sesame seeds and spring onions, and eat it while the glaze is still shiny."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="high-protein-breakfast-burrito", title="High-Protein Breakfast Burrito - 50g Protein, 20 Minutes",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-breakfast-burrito.jpg",
      prep=8, cook=12, servings=1, protein=50, cal=640, carbs=42, fat=28,
      desc="High-protein breakfast burrito with eggs, chicken, black beans, cheddar and spinach — 50g protein in 20 minutes, full until lunch.",
      hero="a toasted breakfast burrito cut in half showing scrambled eggs, chicken, black beans, melted cheddar, red pepper and spinach",
      main="eggs and chicken", base="flour tortilla",
      ingredients=["1 large flour tortilla","3 eggs","80g cooked chicken breast, diced","1/4 cup black beans, drained and rinsed","30g cheddar cheese, grated","1/2 red bell pepper, diced","1 cup baby spinach","2 tbsp Greek yogurt","1 tsp hot sauce","1 tsp olive oil or butter","1/2 tsp smoked paprika","Salt and black pepper"],
      steps=["Warm the diced chicken and black beans in a pan with the olive oil and paprika for 2 to 3 minutes. Cold filling is the number one reason homemade burritos taste flat - everything goes in hot.","Add the red pepper and cook for 2 minutes, then throw in the spinach and stir until it just wilts, about 30 seconds. Push everything to one side of the pan.","Whisk the eggs with salt and pepper, pour them into the empty side and scramble slowly over medium-low heat for 2 to 3 minutes. Take them off while they still look slightly soft - they finish cooking inside the burrito.","Warm the tortilla in a dry pan for 20 seconds per side so it folds without cracking. Lay the cheddar down the middle first, then the eggs, then the chicken and bean mixture, so the cheese melts against the hot filling.","Stir the Greek yogurt with the hot sauce and spoon it over the filling. Fold the sides in, roll it up tight, then toast the burrito seam-side down in the pan for 1 minute per side until golden and crisp. Cut it in half and eat it hot."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="korean-ground-beef-rice-bowl", title="Korean Ground Beef Rice Bowl - 50g Protein, 20 Minutes",
      cat="20 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-korean-beef-bowl.jpg",
      prep=8, cook=12, servings=1, protein=50, cal=640, carbs=56, fat=24,
      desc="Korean ground beef rice bowl with gochujang glaze, jasmine rice, fried egg and kimchi — 50g protein in 20 minutes. Bibimbap energy, fast.",
      hero="caramelised Korean ground beef over jasmine rice with a fried egg, kimchi, shredded carrots, cucumber, sesame seeds and spring onions",
      main="lean ground beef", base="jasmine rice",
      ingredients=["160g lean ground beef","1 cup cooked jasmine rice","1 egg","1/3 cup kimchi","1/2 cup shredded carrots","1/2 cucumber, sliced","2 tbsp low-sodium soy sauce","1 tbsp honey","1 tsp gochujang","1 tsp rice vinegar","1 tsp sesame oil","2 cloves garlic, minced","1/2 tsp grated ginger","1 tsp olive oil","1 tsp sesame seeds","2 spring onions, chopped","Salt and black pepper"],
      steps=["Whisk the sauce first: soy sauce, honey, gochujang, rice vinegar, sesame oil, garlic and ginger. It takes one minute and it is the whole personality of this bowl - sweet, salty, a little heat at the end.","Get a pan properly hot, add the olive oil and spread the ground beef out in one layer. Leave it alone for 3 to 4 minutes. That untouched time is where the crispy caramelised edges come from - stir too early and the beef steams grey instead.","Break the beef into crumbles and cook for 3 more minutes until browned all over. Pour in the sauce and let it bubble and thicken for 1 to 2 minutes, coating every crumble until it looks glossy.","While the sauce thickens, fry the egg in a small pan until the white is set and the yolk is still runny. A runny yolk is not decoration here - it becomes part of the sauce when you break it over the rice.","Build the bowl over warm jasmine rice: beef in the middle, then kimchi, carrots and cucumber in sections, and the fried egg on top. Finish with sesame seeds and spring onions, break the yolk, and mix everything together before the first bite."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="sesame-chicken-rice-bowl", title="Sesame Chicken Rice Bowl - 50g Protein, 25 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-sesame-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=50, cal=610, carbs=54, fat=18,
      desc="Sesame chicken rice bowl with crispy chicken bites in glossy sesame glaze, rice, broccoli and carrots — 50g protein in 25 minutes.",
      hero="crispy sesame chicken bites in a glossy glaze with sesame seeds over jasmine rice with broccoli, shredded carrots and spring onions",
      main="chicken breast", base="jasmine rice",
      ingredients=["170g chicken breast, cut into bite-size pieces","1 cup cooked jasmine rice","1 cup broccoli florets","1/2 cup shredded carrots","2 tbsp cornstarch","2 tbsp low-sodium soy sauce","1 tbsp honey","1 tsp rice vinegar","1 tsp sesame oil","1 clove garlic, grated","1 tsp cornstarch mixed with 1 tbsp cold water","1 tbsp olive oil","1 tbsp sesame seeds","2 spring onions, chopped","Salt and black pepper"],
      steps=["Toss the chicken pieces with the cornstarch, salt and pepper until every piece is lightly coated. This thin coating is the trick - it fries up crisp and gives the glaze something to cling to, so the sauce stays on the chicken instead of pooling in the bowl.","Heat the olive oil in a pan over medium-high heat and cook the chicken in one layer for 4 to 5 minutes, turning once, until golden and crisp at the edges. Do not crowd the pan or the coating goes soft.","While the chicken cooks, whisk the glaze: soy sauce, honey, rice vinegar, sesame oil and garlic. Steam or pan-char the broccoli for 3 to 4 minutes until bright green.","Pour the glaze over the chicken and let it bubble for 30 seconds. Stir in the cornstarch slurry and cook for 1 more minute, tossing constantly, until the sauce turns thick, glossy and sticky.","Serve over warm jasmine rice with the broccoli and shredded carrots. Shower the sesame seeds over the chicken while the glaze is still wet so they stick, finish with spring onions, and eat it hot - sesame chicken waits for nobody."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="chipotle-chicken-rice-bowl", title="Chipotle Chicken Rice Bowl - 52g Protein, 30 Minutes",
      cat="30 Min", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-chipotle-chicken-bowl.jpg",
      prep=10, cook=20, servings=1, protein=52, cal=640, carbs=58, fat=20,
      desc="Chipotle chicken rice bowl with smoky chicken, cilantro-lime rice, black beans, corn and avocado — 52g protein in 30 minutes.",
      hero="sliced chipotle chicken over cilantro-lime rice with black beans, sweet corn, avocado slices, cherry tomatoes, shredded lettuce and a Greek yogurt drizzle",
      main="chicken breast", base="cilantro-lime rice",
      ingredients=["190g chicken breast","1 cup cooked jasmine rice","1/2 cup black beans, drained and rinsed","1/4 cup sweet corn","1/2 avocado, sliced","1/2 cup cherry tomatoes, halved","1 cup shredded romaine lettuce","2 tbsp Greek yogurt","1 tsp lime juice, plus lime zest","1 tbsp chopped fresh coriander","1 chipotle pepper in adobo, finely chopped, plus 1 tsp adobo sauce","1 tsp olive oil","1/2 tsp smoked paprika","1/2 tsp cumin","1/2 tsp garlic powder","Salt and black pepper"],
      steps=["Marinate the chicken first: rub it with the chopped chipotle, adobo sauce, paprika, cumin, garlic powder, salt and pepper. Even 10 minutes while you prep everything else gives the chicken that smoky, deep-red chipotle flavour instead of plain grilled chicken with sauce on top.","Heat the olive oil in a pan over medium-high heat and cook the chicken for 5 to 6 minutes per side until charred at the edges and cooked through. Rest it for 3 minutes before slicing - cutting too early spills the juices onto the board instead of keeping them in the meat.","While the chicken rests, stir the lime juice, lime zest and coriander through the warm rice. Warm the black beans and corn in the same pan for 2 minutes, scraping up the chipotle bits left behind - that pan residue is free flavour.","Stir the Greek yogurt with a pinch of salt and a squeeze of lime to make the drizzle. It gives you the cool, creamy finish a burrito bowl needs, with real protein instead of sour cream.","Build the bowl: cilantro-lime rice first, then the sliced chicken, black beans, corn, avocado, tomatoes and lettuce in sections. Finish with the yogurt drizzle and extra coriander, then mix it all together so every bite gets smoky, fresh and creamy at once."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="cottage-cheese-pancakes-high-protein", title="Cottage Cheese Pancakes - 42g Protein, 15 Minutes",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-cottage-cheese-pancakes.jpg",
      prep=5, cook=10, servings=1, protein=42, cal=520, carbs=48, fat=16,
      desc="Cottage cheese pancakes with eggs and oats, blueberries, banana and honey — 42g protein in 15 minutes. Fluffy pancakes, gym breakfast.",
      hero="a stack of golden cottage cheese pancakes topped with blueberries, banana slices and a honey drizzle",
      main="cottage cheese and eggs", base="rolled oats",
      ingredients=["200g cottage cheese","2 eggs","50g rolled oats","1/2 banana, plus extra slices to serve","1/2 tsp baking powder","1/2 tsp vanilla extract","1/2 tsp cinnamon","1 tsp honey, plus extra to serve","1/2 cup blueberries","1 tsp butter or coconut oil for the pan","A pinch of salt"],
      steps=["Blend the cottage cheese, eggs, oats, half banana, baking powder, vanilla, cinnamon, honey and salt until the batter is smooth and pourable. Blending is the whole trick - it turns cottage cheese into a silky batter, so the pancakes taste like pancakes, not like cheese.","Rest the batter for 3 minutes while the pan heats. The oats drink up moisture in that short rest, which makes the pancakes thicker and stops them spreading into thin crepes.","Heat a non-stick pan over medium-low heat and melt a little butter. Pour in small ladles of batter - about 3 pancakes - and cook for 2 to 3 minutes until bubbles appear on the surface and the edges look set.","Flip once and cook for 1 to 2 more minutes until golden on both sides. Keep the heat gentle: cottage cheese batter browns faster than regular batter, and low heat keeps the middle fluffy instead of burnt outside and raw inside.","Stack the pancakes, top with blueberries and banana slices, and finish with a thin honey drizzle. Eat them hot - 42g of protein has never tasted this much like a weekend."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="chicken-gyros-bowl-high-protein", title="Chicken Gyros Bowl - 56g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-chicken-gyros-bowl.jpg",
      prep=10, cook=20, servings=1, protein=56, cal=650, carbs=54, fat=20,
      desc="Chicken gyros bowl with lemon-oregano chicken, rice, cucumber, tomato, feta and tzatziki — 56g protein in 30 minutes, takeaway flavour.",
      hero="sliced lemon-oregano grilled chicken over rice with cucumber, cherry tomatoes, red onion, romaine, crumbled feta and a tzatziki drizzle",
      main="chicken breast", base="rice",
      ingredients=["150g chicken breast","1 cup cooked jasmine rice","100g Greek yogurt, divided","1/2 cucumber, half sliced and half grated for the tzatziki","1/2 cup cherry tomatoes, halved","1/4 red onion, thinly sliced","1 cup shredded romaine lettuce","25g feta cheese, crumbled","1 tbsp lemon juice, plus lemon wedges to serve","2 cloves garlic, minced","1 tsp dried oregano","1/2 tsp smoked paprika","1 tbsp chopped fresh parsley","1 tsp olive oil","Salt and black pepper"],
      steps=["Marinate the chicken first: stir half the Greek yogurt with the lemon juice, half the garlic, oregano, paprika, salt and pepper, and coat the chicken well. Even 10 minutes in this marinade is what gives gyros chicken its tangy, herby flavour instead of plain grilled chicken.","While the chicken marinates, make the tzatziki: squeeze the grated cucumber dry in a clean cloth, then stir it into the remaining yogurt with the rest of the garlic, a pinch of salt and a squeeze of lemon. Squeezing the cucumber is not optional - skip it and the sauce turns watery in minutes.","Heat the olive oil in a pan over medium-high heat, shake the excess marinade off the chicken and cook for 5 to 6 minutes per side until charred at the edges and cooked through. Rest it for 3 minutes, then slice it thick, gyros-shop style.","Warm the rice and season it with salt and a little lemon juice. Gyros bowls live or die on contrast, so keep the cucumber, tomatoes, onion and lettuce cold and crisp while the chicken and rice are hot.","Build the bowl: rice first, then the sliced chicken, cucumber, tomatoes, red onion and romaine in sections. Crumble the feta over the top, spoon the tzatziki generously over the chicken, scatter parsley and serve with lemon wedges."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="creamy-spicy-chicken-pasta-high-protein", title="Creamy Spicy Chicken Pasta - 56g Protein, 25 Minutes",
      cat="30 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-spicy-chicken-pasta.jpg",
      prep=5, cook=20, servings=1, protein=56, cal=640, carbs=58, fat=18,
      desc="Creamy spicy chicken pasta with cottage cheese sauce, spinach and parmesan — 56g protein in 25 minutes. Spicy, silky, gym friendly.",
      hero="penne in a creamy spicy tomato sauce with sliced grilled chicken, wilted spinach, shaved parmesan and chilli flakes",
      main="chicken breast and cottage cheese", base="penne pasta",
      ingredients=["140g chicken breast","80g penne pasta (dry weight)","120g cottage cheese, blended smooth","1/2 cup tomato passata","2 cups baby spinach","15g parmesan, shaved","1/2 onion, finely chopped","2 cloves garlic, minced","1 tsp smoked paprika","1/2 tsp chilli flakes, plus extra to serve","1 tsp olive oil","Salt and black pepper"],
      steps=["Cook the penne in well-salted water until just al dente. Before draining, save a full cup of the starchy pasta water - it is what turns blended cottage cheese into a glossy sauce instead of a thick paste.","While the pasta cooks, season the chicken with paprika, salt and pepper and sear it in olive oil for 5 to 6 minutes per side until golden with charred edges. Rest it, then slice it thick so it stays juicy on top of the pasta.","In the same pan, soften the onion for 3 minutes, then add the garlic and chilli flakes for 30 seconds. Pour in the tomato passata and simmer for 3 to 4 minutes until it darkens and the raw tomato taste cooks out.","Take the pan OFF the heat and stir in the blended cottage cheese with half a cup of pasta water. Off the heat is the whole trick - it keeps the sauce silky and creamy instead of grainy, and the chilli heat blooms through it.","Add the drained penne and spinach and toss for 1 minute until the spinach just wilts and every tube of pasta is coated, loosening with more pasta water if needed. Serve in a deep bowl with the sliced chicken on top, shaved parmesan and extra chilli flakes."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]), dict(slug="hot-honey-ground-turkey-bowl", title="Hot Honey Ground Turkey Bowl - 50g Protein, 25 Minutes",
      cat="Dinner", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-hot-honey-turkey-bowl.jpg",
      prep=5, cook=20, servings=1, protein=50, cal=640, carbs=58, fat=20,
      desc="Hot honey ground turkey bowl with rice, broccoli, carrots and yogurt sauce — 50g protein in 25 minutes. Sweet heat, easy gym dinner.",
      hero="crumbled hot honey ground turkey over jasmine rice with broccoli florets, shredded carrots, spring onions and a yogurt sauce drizzle",
      main="lean ground turkey", base="jasmine rice",
      ingredients=["180g lean ground turkey","1 cup cooked jasmine rice","1 cup broccoli florets","1/2 cup shredded carrots","60g Greek yogurt","1 tbsp honey","1 tsp hot sauce, plus extra to serve","1 tbsp low-sodium soy sauce","2 cloves garlic, minced","1 tsp smoked paprika","1 tsp olive oil","2 spring onions, chopped","1 tsp sesame seeds","Salt and black pepper"],
      steps=["Get the pan properly hot first. Heat the olive oil over medium-high heat, add the ground turkey in one layer and leave it alone for 3 minutes before you touch it. That undisturbed contact is what gives you browned, crispy edges instead of grey steamed mince - it is the whole difference between a boring turkey bowl and a great one.","Break the turkey into chunky crumbles, season with paprika, salt and pepper, and cook for 4 to 5 more minutes until browned all over. Add the garlic for the last 30 seconds so it perfumes the meat without burning.","While the turkey browns, steam or microwave the broccoli until bright green and just tender, about 3 minutes. Keep some bite in it - soft broccoli disappears into the rice, crisp broccoli gives the bowl its contrast.","Now the hot honey glaze: stir the honey, hot sauce and soy sauce together, pour it over the turkey and toss for 60 to 90 seconds until every crumble is glossy and sticky. Take it off the heat as soon as it shines; honey goes from glaze to burnt in seconds if you walk away.","Stir the Greek yogurt with a pinch of salt and a splash of water until it drizzles. Build the bowl with warm rice first, then the glazed turkey, broccoli and carrots in sections. Finish with the yogurt drizzle, spring onions, sesame seeds and extra hot sauce if you like real heat."],
      products=[("Large Non-Stick Pan","large non stick frying pan"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]), dict(slug="cottage-cheese-egg-muffins-high-protein", title="Cottage Cheese Egg Muffins - 38g Protein, 30 Minutes",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-cottage-cheese-egg-muffins.jpg",
      prep=10, cook=20, servings=2, protein=38, cal=420, carbs=12, fat=24,
      desc="Cottage cheese egg muffins with spinach, peppers and cheddar — 38g protein in 30 minutes. Easy high protein breakfast meal prep for busy mornings.",
      hero="golden baked egg muffins with spinach, red pepper pieces and melted cheddar tops on a dark plate",
      main="eggs and cottage cheese", base="spinach and peppers",
      ingredients=["6 large eggs","250g cottage cheese","50g cheddar, grated","2 cups baby spinach, roughly chopped","1/2 red pepper, finely diced","2 spring onions, chopped","1/2 tsp smoked paprika","1/2 tsp garlic powder","Salt and black pepper","A little oil or butter for the muffin tin"],
      steps=["Heat the oven to 180°C (350°F) and grease a 6-cup muffin tin well, including the rims. Egg muffins stick exactly where you forget to grease, and a torn muffin is a sad breakfast.","Whisk the eggs in a big bowl until the yolks and whites are fully combined, then whisk in the cottage cheese, paprika, garlic powder, salt and pepper. The cottage cheese curds can stay visible - they melt into creamy pockets as the muffins bake, which is what keeps them moist instead of rubbery.","Fold in the spinach, red pepper, spring onions and half the cheddar. The mixture will look like too much spinach; it wilts down to almost nothing in the oven and is how three muffins end up feeling like a real meal.","Divide the mixture evenly between the 6 cups, filling each about three-quarters full, and scatter the remaining cheddar over the tops. That cheddar lid is not decoration - it browns, it crisps at the edges, and it is the first thing you taste.","Bake for 18 to 20 minutes until the centres are just set and the tops are golden. Rest them in the tin for 5 minutes before lifting out - they firm up as they cool slightly and come out clean. Three muffins make one serving, at 38g protein."],
      products=[("Egg Cooker","electric egg cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="buffalo-chicken-rice-bowl", title="Buffalo Chicken Rice Bowl - 54g Protein, 25 Minutes",
      cat="Dinner", board="Chicken Protein Recipes", img="HealthyBiteHub-pin-buffalo-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=54, cal=620, carbs=52, fat=22,
      desc="Buffalo chicken rice bowl with Greek yogurt ranch, romaine and cheddar — 54g protein in 25 minutes. Spicy, crunchy, easy gym dinner.",
      hero="sliced buffalo chicken over jasmine rice with romaine, cherry tomatoes, shredded carrots, cheddar and a Greek yogurt ranch drizzle",
      main="chicken breast", base="jasmine rice",
      ingredients=["150g chicken breast","1 cup cooked jasmine rice","1 1/2 cups chopped romaine lettuce","1/2 cup cherry tomatoes, halved","1/2 cup shredded carrots","15g cheddar, grated","60g Greek yogurt","2 tbsp hot sauce","10g butter, melted","1/2 tsp garlic powder","1/2 tsp smoked paprika","1 tsp olive oil","1 tsp lemon juice","2 spring onions, chopped","Salt and black pepper"],
      steps=["Season the chicken with paprika, half the garlic powder, salt and pepper. Heat the olive oil in a pan over medium-high heat and cook the chicken for 5 to 6 minutes per side until golden with charred edges and cooked through. Rest it for 3 minutes - slicing too early is how juicy chicken turns dry.","While the chicken rests, stir the melted butter with the hot sauce and a pinch of salt. That is your buffalo sauce: two ingredients, no bottle of sugary wing sauce needed. Slice the rested chicken thick, put it back in the warm pan off the heat, pour the buffalo sauce over and toss until every slice is glossy orange.","Make the ranch drizzle: whisk the Greek yogurt with the remaining garlic powder, lemon juice, salt and a splash of water until it pours like a dressing. This is the cooling half of the bowl, and the yogurt quietly adds protein instead of the empty calories of bottled ranch.","Build the bowl in sections: warm rice on one side, chopped romaine on the other, then the buffalo chicken across the middle. Add the cherry tomatoes and shredded carrots in their own piles so the bowl stays crunchy instead of turning into a mixed salad.","Finish with the grated cheddar, a generous zigzag of yogurt ranch and the spring onions. Eat it while the chicken is hot and the romaine is cold - that hot, spicy, crunchy, cool contrast is exactly why buffalo chicken bowls are all over Pinterest right now."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="garlic-butter-shrimp-bowl", title="Garlic Butter Shrimp Bowl - 48g Protein, 20 Minutes",
      cat="Dinner", board="30-Minute Protein Bowls for Muscle Gain", img="HealthyBiteHub-pin-garlic-butter-shrimp-bowl.jpg",
      prep=8, cook=12, servings=1, protein=48, cal=560, carbs=54, fat=18,
      desc="Garlic butter shrimp bowl with jasmine rice, edamame and cucumber — 48g protein in 20 minutes. Fast, fresh high protein gym dinner.",
      hero="garlic butter shrimp over jasmine rice with edamame, cucumber slices, shredded carrots, spring onions and a lemon wedge",
      main="shrimp", base="jasmine rice",
      ingredients=["180g raw peeled shrimp","1 cup cooked jasmine rice","1/2 cup shelled edamame","1/2 cucumber, sliced","1/2 cup shredded carrots","15g butter","3 cloves garlic, minced","1/2 tsp smoked paprika","1/4 tsp chilli flakes","1 tsp olive oil","1 lemon wedge, plus a squeeze of juice","2 spring onions, chopped","Salt and black pepper"],
      steps=["Pat the shrimp completely dry with kitchen paper and season with paprika, salt and pepper. Dry shrimp sear; wet shrimp steam and turn rubbery. This one minute of drying is the whole recipe, honestly.","Heat the olive oil in a wide pan over high heat until it shimmers. Lay the shrimp in one layer, not touching, and leave them alone for 90 seconds until the undersides turn pink-gold. Flip and cook 60 seconds more. Shrimp are done the moment they curl into a loose C - a tight O means overcooked.","Turn the heat down, add the butter and garlic, and toss for 30 seconds until the garlic smells sweet and the butter foams around the shrimp. Add the chilli flakes and a squeeze of lemon, then take the pan off the heat immediately so the garlic never browns and turns bitter.","While the shrimp cook, warm the edamame in the microwave or a small pan with a pinch of salt, about 2 minutes. Warm jasmine rice goes into the bowl first, seasoned with a tiny pinch of salt so the base is not bland under all that garlic butter.","Arrange the shrimp over the rice and spoon every drop of the garlic butter from the pan over the top - that butter is the sauce. Add the edamame, cucumber and carrots in sections, finish with spring onions and the lemon wedge, and eat it straight away while the shrimp are still juicy."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="creamy-tuscan-chicken-orzo", title="Creamy Tuscan Chicken Orzo - 58g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-creamy-tuscan-chicken-orzo.jpg",
      prep=10, cook=20, servings=2, protein=58, cal=650, carbs=58, fat=20,
      desc="Creamy Tuscan chicken orzo with spinach and sun-dried tomatoes in a cottage cheese sauce — 58g protein in 30 minutes, one pan.",
      hero="creamy orzo pasta with golden diced chicken, wilted spinach, sun-dried tomatoes and shaved parmesan",
      main="chicken breast and cottage cheese", base="orzo pasta",
      ingredients=["260g chicken breast, cut into bite-size pieces","160g orzo pasta (dry weight)","180g cottage cheese, blended smooth","400ml chicken broth","1/2 cup sun-dried tomatoes in oil, drained and chopped","2 cups baby spinach","20g parmesan, shaved, plus extra to serve","3 cloves garlic, minced","1 tsp Italian seasoning","1/2 tsp smoked paprika","1/4 tsp chilli flakes","1 tsp olive oil","1 tsp lemon juice","Salt and black pepper"],
      steps=["Season the chicken pieces with Italian seasoning, paprika, salt and pepper. Heat the olive oil in a deep pan over medium-high heat and sear the chicken for 4 to 5 minutes until golden at the edges. It does not need to be cooked through yet - it finishes in the orzo, and that is how it stays juicy instead of drying out.","Add the garlic and sun-dried tomatoes to the same pan and cook for 1 minute, scraping up the browned chicken bits. Those bits are free flavour, and the tomato oil left behind colours the whole sauce.","Pour in the chicken broth and stir in the dry orzo. Simmer for 9 to 11 minutes, stirring every couple of minutes so the orzo does not stick, until the pasta is tender and most of the broth has been absorbed into a starchy, glossy base. This one-pan method is why Tuscan chicken orzo is all over Pinterest right now - the pasta cooks in the sauce instead of plain water.","Take the pan OFF the heat and stir in the blended cottage cheese and lemon juice. Off the heat is the whole trick: it keeps the sauce silky and creamy instead of grainy, with no heavy cream anywhere near it. If it looks thick, splash in a little hot water until it coats every piece of orzo.","Fold in the spinach until it just wilts, about 1 minute in the residual heat, then shower the parmesan and chilli flakes over the top. Serve in deep bowls straight from the pan - 58g of protein, one pan to wash, and it tastes like the creamy Tuscan chicken from a restaurant menu."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="high-protein-big-mac-bowl", title="High-Protein Big Mac Bowl - 52g Protein, 20 Minutes",
      cat="20 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-high-protein-big-mac-bowl.jpg",
      prep=8, cook=12, servings=1, protein=52, cal=640, carbs=52, fat=24,
      desc="High-protein Big Mac bowl with seasoned beef, rice, pickles, cheddar and cottage cheese burger sauce — 52g protein in 20 minutes.",
      hero="seasoned ground beef, jasmine rice, shredded romaine, pickles, red onion, cheddar and burger sauce drizzle in sections",
      main="lean ground beef", base="jasmine rice",
      ingredients=["150g lean ground beef","1 cup cooked jasmine rice","1 1/2 cups shredded romaine lettuce","8 small pickles (dill), diced","1/4 red onion, finely diced","15g cheddar, grated","80g cottage cheese, blended smooth","1 tbsp ketchup","1 tsp mustard","1 tsp pickle juice","1/2 tsp smoked paprika","1/2 tsp garlic powder","1/2 tsp onion powder","1 tsp olive oil","1 tsp sesame seeds","Salt and black pepper"],
      steps=["Make the burger sauce first: whisk the blended cottage cheese with the ketchup, mustard, pickle juice, half the paprika and a pinch of salt until it looks like the pale orange sauce from the drive-through. Cottage cheese is the quiet swap here - same tangy, creamy drizzle, but it adds real protein instead of just calories. Set it aside so the flavours marry while the beef cooks.","Get a pan properly hot, add the olive oil and spread the ground beef out in one layer. Leave it alone for 3 to 4 minutes. That untouched contact is where the crispy, caramelised burger edges come from - stir too early and the beef steams grey instead of tasting like a smashed patty.","Break the beef into chunky crumbles, season with the remaining paprika, garlic powder, onion powder, salt and pepper, and cook for 3 to 4 more minutes until deeply browned. This seasoning trio is what makes plain ground beef taste like a burger instead of taco meat.","Build the bowl in sections, Big Mac style: warm jasmine rice on one side, shredded romaine on the other, then the hot beef across the middle. Add the grated cheddar straight onto the hot beef so it melts, then the diced pickles and red onion in their own piles so every bite stays crunchy.","Drizzle the burger sauce generously over everything in a zigzag, scatter the sesame seeds on top like the bun you skipped, and eat it while the beef is hot and the lettuce is cold. That hot, salty, tangy, crunchy contrast at 52g protein in 20 minutes is exactly why Big Mac bowls are trending everywhere right now."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="bang-bang-chicken-bowl", title="Bang Bang Chicken Bowl - 58g Protein, 25 Minutes",
      cat="Dinner", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-bang-bang-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=58, cal=640, carbs=58, fat=17,
      desc="Bang bang chicken bowl with crispy chicken, jasmine rice, cabbage slaw and creamy spicy yogurt sauce — 58g protein in 25 minutes.",
      hero="crispy golden chicken pieces coated in creamy orange bang bang sauce over jasmine rice with shredded cabbage, carrots, cucumber and spring onions",
      main="chicken breast and Greek yogurt", base="jasmine rice",
      ingredients=["160g chicken breast, cut into bite-size pieces","1 cup cooked jasmine rice","1 1/2 cups shredded white cabbage","1/2 cup shredded carrots","1/2 cucumber, sliced into half-moons","2 tbsp cornstarch","60g Greek yogurt","1 tbsp sweet chilli sauce","1 tsp sriracha, plus extra to serve","1 tsp honey","1 tsp lime juice","1/2 tsp smoked paprika","1/2 tsp garlic powder","1 tbsp olive oil","2 spring onions, chopped","1 tsp sesame seeds","Salt and black pepper"],
      steps=["Whisk the bang bang sauce first: Greek yogurt, sweet chilli sauce, sriracha, honey and lime juice until it turns pale orange and glossy. The yogurt swap is the whole gym trick here - the classic sauce is mostly mayonnaise, but this version keeps the sweet heat and creaminess while adding protein instead of empty fat. Taste it now; it should be sweet first, then warm.","Toss the chicken pieces with the cornstarch, paprika, garlic powder, salt and pepper until every piece has a dry, dusty coating. That thin cornstarch shell is what crisps in the pan and later grabs the sauce, so do not skip it or swap it for flour, which goes gummy.","Heat the olive oil in a wide pan over medium-high heat and add the chicken in one layer with space between the pieces. Leave it untouched for 3 to 4 minutes until the underside is deep golden, then turn and cook 3 to 4 minutes more. Crowding the pan is the one way to ruin this - the chicken steams pale instead of crisping.","Take the pan off the heat, pour over two-thirds of the sauce and toss for 30 seconds until every crispy piece is lacquered orange. Off the heat matters: boiling yogurt sauce splits and turns thin, but the residual pan heat warms it into a glossy coating that clings.","Build the bowl with warm jasmine rice on one side and the cabbage, carrots and cucumber on the other, then pile the sauced chicken across the middle. Drizzle the remaining sauce over the slaw, scatter spring onions and sesame seeds, and add an extra squeeze of sriracha if you like real heat. Hot crispy chicken, cold crunchy slaw, sweet-spicy sauce - 58g protein in 25 minutes is exactly why bang bang bowls are all over Pinterest right now."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="breakfast-egg-sandwich-high-protein", title="Breakfast Egg Sandwich - 46g Protein, 15 Minutes",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-breakfast-egg-sandwich.jpg",
      prep=5, cook=10, servings=1, protein=46, cal=490, carbs=38, fat=18,
      desc="High-protein breakfast egg sandwich with eggs, chicken, cheddar, spinach and tomato in a toasted muffin — 46g protein in 15 minutes.",
      hero="toasted English muffin sandwich with folded eggs, sliced chicken, melted cheddar, baby spinach and tomato",
      main="eggs, egg whites and chicken breast", base="wholemeal English muffin",
      ingredients=["1 wholemeal English muffin, split","2 large eggs","80g liquid egg whites","50g cooked chicken breast, sliced","15g cheddar, sliced","1 cup baby spinach","2 thick tomato slices","1 tsp butter or olive oil","1/2 tsp smoked paprika","1 tsp hot sauce (optional)","Salt and black pepper"],
      steps=["Whisk the eggs and egg whites with the paprika, salt and pepper until fully combined and slightly frothy. The extra egg whites are the quiet protein upgrade: they lift this sandwich to 46g without adding a third yolk or making the filling heavy before training.","Toast the split English muffin until the cut sides are properly golden and crisp at the edges. A well-toasted muffin is structural, not cosmetic - it holds the juicy eggs and tomato without going soggy halfway through eating.","Melt the butter in a non-stick pan over medium-low heat, pour in the eggs and let them set for 30 seconds. Then push the edges gently toward the centre a few times so soft folds form, and shape the eggs into a rough square about the size of the muffin. Low heat keeps them tender; high heat makes rubber.","Lay the sliced chicken and cheddar over the eggs, cover the pan for 1 minute so the cheese melts down over everything, then fold the egg square in half. Wilt the spinach in the same hot pan for 20 seconds using the leftover heat.","Stack it in this order: muffin base, wilted spinach, folded cheesy eggs with chicken, tomato slices, hot sauce if using, then the muffin top. Press gently, wrap in foil for 2 minutes if you are taking it to work, or eat it straight away while the cheese is still pulling - 46g protein in 15 minutes, no drive-through needed."],
      products=[("Non-Stick Frying Pan","non stick frying pan 24cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="street-corn-chicken-bowl", title="Street Corn Chicken Bowl - 56g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-street-corn-chicken-bowl.jpg",
      prep=10, cook=20, servings=1, protein=56, cal=650, carbs=60, fat=19,
      desc="Street corn chicken bowl with charred corn, feta, lime yogurt sauce and cilantro rice — 56g protein in 30 minutes for gym nights.",
      hero="sliced grilled chicken over cilantro rice with charred sweet corn, black beans, crumbled feta, red onion, cherry tomatoes, jalapeno and lime yogurt drizzle",
      main="chicken breast and Greek yogurt", base="cilantro jasmine rice",
      ingredients=["170g chicken breast","1 cup cooked jasmine rice","1 cup sweet corn kernels","1/2 cup black beans, drained and rinsed","60g Greek yogurt","30g feta, crumbled","1/2 red onion, finely diced","1/2 cup cherry tomatoes, halved","1 jalapeno, sliced","1 tbsp chopped fresh coriander, plus extra to serve","1 lime, half juiced and half cut into wedges","1 tsp olive oil","1 tsp smoked paprika","1/2 tsp chilli powder","1/2 tsp garlic powder","1/2 tsp cumin","Salt and black pepper"],
      steps=["Stir the lime yogurt sauce first: Greek yogurt, lime juice, half the coriander, a pinch of chilli powder and salt. Mexican street corn is usually coated in mayonnaise and crema; this yogurt version keeps the tangy creaminess and adds protein instead of just fat. It should be pourable but thick - loosen with a teaspoon of water if needed.","Season the chicken with the paprika, cumin, garlic powder, salt and pepper. Heat the olive oil in a wide pan over medium-high heat and cook the chicken 6 to 7 minutes per side until deeply golden at the edges and cooked through. Rest it for 5 minutes before slicing - cutting straight away spills the juices onto the board instead of keeping them in the meat.","In the same hot pan, add the corn in one layer and leave it alone for 3 to 4 minutes until some kernels char dark at the edges, then stir once and char 2 minutes more. Those blackened spots are the whole street corn flavour, so resist stirring early. Warm the black beans through in the pan for the last minute with a pinch of salt.","Stir the remaining coriander and a squeeze of lime through the warm rice. Build the bowl with cilantro rice as the base, then the charred corn and black beans, cherry tomatoes and red onion in sections, and the sliced chicken across the middle.","Drizzle the lime yogurt sauce over everything, crumble the feta on top, and finish with jalapeno slices, extra coriander and a lime wedge. Smoky chicken, sweet charred corn, salty feta and tangy sauce - 56g protein in 30 minutes, and it tastes like the street food stall version that gym food usually misses."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
 dict(slug="high-protein-chicken-enchiladas", title="Chicken Enchiladas - 54g Protein, 40 Minutes",
      cat="Dinner", board="45 Minute Meal Prep Recipes", img="HealthyBiteHub-pin-chicken-enchiladas.jpg",
      prep=15, cook=25, servings=2, protein=54, cal=620, carbs=48, fat=20,
      desc="High-protein chicken enchiladas in creamy white yogurt sauce with black beans and cheese — 54g protein in 40 minutes, meal prep friendly.",
      hero="baked chicken enchiladas in a round dish covered with creamy white sauce, melted golden cheese, chopped coriander and red onion",
      main="chicken breast, cottage cheese and Greek yogurt", base="flour tortillas",
      ingredients=["350g chicken breast","4 large flour tortillas","1 cup black beans, drained and rinsed","150g cottage cheese","100g Greek yogurt","60g grated mozzarella","200ml milk","1 tbsp olive oil","1 tbsp plain flour","1 small onion, finely diced","2 garlic cloves, minced","1 jalapeno, finely chopped","2 tbsp chopped fresh coriander, plus extra to serve","1/4 red onion, finely diced, to serve","1 tsp ground cumin","1 tsp smoked paprika","1/2 tsp chilli powder","1 lime, juiced","Salt and black pepper"],
      steps=["Poach the chicken first: cover it with salted water, bring to a gentle simmer and cook 12 to 14 minutes until cooked through, then shred it with two forks while warm. Warm chicken shreds into long strands that hold the sauce; cold chicken crumbles. Toss the shreds with the cumin, paprika, chilli powder, lime juice, salt and pepper.","Make the creamy white sauce: soften the onion and jalapeno in the olive oil for 3 minutes, add the garlic for 30 seconds, then stir in the flour and cook 1 minute. Whisk in the milk slowly until smooth and simmer 2 to 3 minutes until it coats a spoon. Take it off the heat and blend in the cottage cheese and Greek yogurt - off the heat is what keeps the sauce silky instead of split, and it is where the extra protein hides.","Stir the black beans, coriander and a third of the white sauce through the shredded chicken. The sauce inside the filling is the difference between juicy enchiladas and dry ones, so do not skip it. Warm the tortillas for 20 seconds so they roll without cracking.","Spread a thin layer of sauce in a baking dish. Fill each tortilla with a quarter of the chicken mixture, roll it snugly and place it seam-side down in the dish. Pour the remaining sauce over the top so every edge is covered - exposed tortilla edges bake hard and chewy - then scatter the mozzarella over everything.","Bake at 200C for 15 to 18 minutes until the sauce bubbles at the edges and the cheese has golden spots. Rest 5 minutes so the filling sets, then finish with extra coriander and the diced red onion. Creamy, cheesy, properly filling - 54g protein per serving in 40 minutes, and the second portion is tomorrow's lunch already made."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale"),("Non-Stick Frying Pan","non stick frying pan 28cm")]), dict(slug="thai-peanut-chicken-bowl", title="Thai Peanut Chicken Bowl - 56g Protein, 25 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-thai-peanut-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=56, cal=640, carbs=58, fat=22,
      desc="Thai peanut chicken bowl with creamy peanut yogurt sauce, edamame and crunchy vegetables over rice — 56g protein in 25 minutes.",
      hero="sliced grilled chicken over jasmine rice with edamame, julienned carrot, cucumber, red pepper, crushed peanuts and creamy peanut sauce drizzle",
      main="chicken breast, edamame and Greek yogurt", base="jasmine rice",
      ingredients=["160g chicken breast","1 cup cooked jasmine rice","1/2 cup shelled edamame","1 carrot, julienned","1/2 cucumber, cut into ribbons","1/2 red pepper, thinly sliced","2 tbsp peanut butter","60g Greek yogurt","1 tbsp soy sauce","1 tsp honey","1 lime, half juiced and half cut into wedges","1 garlic clove, grated","1 tsp grated fresh ginger","1 tbsp crushed roasted peanuts","2 tbsp chopped fresh coriander","1 tsp olive oil","1/2 tsp chilli flakes","Salt and black pepper"],
      steps=["Whisk the peanut sauce first so the flavours can sit together: peanut butter, Greek yogurt, soy sauce, honey, lime juice, grated garlic and ginger, chilli flakes and 2 to 3 tablespoons of warm water until it pours like thick cream. A classic Thai peanut sauce is mostly peanut butter and coconut milk; swapping half of it for Greek yogurt keeps it creamy and tangy while adding protein instead of just fat.","Season the chicken with salt, pepper and a pinch of chilli flakes. Heat the olive oil in a wide pan over medium-high heat and cook the chicken 6 to 7 minutes per side until golden at the edges and cooked through. Rest it for 5 minutes before slicing - the juices stay in the meat instead of running onto the board.","While the chicken rests, drop the edamame into boiling salted water for 3 minutes, then drain. Warm the jasmine rice and stir through a squeeze of lime and a pinch of salt so the base is seasoned, not just filler under the toppings.","Build the bowl with rice as the base, then arrange the edamame, carrot, cucumber ribbons and red pepper in sections and lay the sliced chicken across the middle. Keeping the crunchy vegetables raw is the point - that fresh crunch against warm chicken and rice is what makes this bowl taste like takeout.","Drizzle the peanut sauce generously over everything, scatter the crushed peanuts and coriander on top, and finish with a lime wedge and extra chilli flakes if you like heat. Creamy, crunchy, sweet and salty in every bite - 56g protein in 25 minutes, and the sauce alone is worth saving this for."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="high-protein-pasta-salad", title="High Protein Pasta Salad - 50g Protein, 20 Minutes",
      cat="30 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-high-protein-pasta-salad.jpg",
      prep=10, cook=10, servings=2, protein=50, cal=590, carbs=52, fat=18,
      desc="High protein pasta salad with chicken, cottage cheese dressing, sweetcorn and tomatoes — 50g protein per serving in 20 minutes.",
      hero="pasta salad bowl with spiral pasta, diced grilled chicken, cherry tomatoes, cucumber, sweetcorn, red onion, baby spinach and creamy herb dressing",
      main="chicken breast, cottage cheese and protein pasta", base="spiral protein pasta",
      ingredients=["160g dry protein pasta spirals","300g chicken breast","150g cottage cheese","100g Greek yogurt","1 cup cherry tomatoes, halved","1/2 cucumber, diced","1/2 red onion, finely diced","1/2 cup sweetcorn kernels","2 cups baby spinach","40g feta, crumbled","1 lemon, juiced","1 tbsp olive oil","1 tsp Italian herb mix","1/2 tsp garlic powder","1/2 tsp smoked paprika","Salt and black pepper"],
      steps=["Cook the pasta in well-salted boiling water until just al dente, then drain and rinse briefly under cold water. Rinsing stops the cooking and washes off surface starch so the spirals stay separate in the salad instead of clumping into one block. Protein pasta softens fast, so start tasting a minute before the packet time.","While the pasta cooks, season the chicken with the smoked paprika, garlic powder, salt and pepper. Cook it in the olive oil over medium-high heat for 6 to 7 minutes per side until golden and cooked through, then rest for 5 minutes and dice it into bite-size pieces.","Blend the dressing: cottage cheese, Greek yogurt, lemon juice, Italian herbs, salt, pepper and a splash of water until completely smooth and pourable. This is the whole trick of the recipe - a creamy ranch-style dressing that adds protein instead of the mayonnaise a normal pasta salad drowns in.","Tip the cooled pasta into a big bowl with the diced chicken, cherry tomatoes, cucumber, red onion, sweetcorn and baby spinach. Pour over two thirds of the dressing and toss until every spiral is coated; the spirals trap dressing in their twists, which is why this shape beats penne here.","Fold through the crumbled feta, taste for salt and lemon, and add the rest of the dressing if it looks dry. Eat it straight away or chill it for 30 minutes so the flavours settle - either way it is 50g protein per serving in 20 minutes, and the second portion is lunch already handled."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale"),("Non-Stick Frying Pan","non stick frying pan 28cm")]),
 dict(slug="chicken-burrito-bowl-high-protein", title="Chicken Burrito Bowl - 58g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-chicken-burrito-bowl.jpg",
      prep=10, cook=20, servings=1, protein=58, cal=660, carbs=62, fat=22,
      desc="Chicken burrito bowl with cilantro lime rice, black beans, avocado and Greek yogurt crema — 58g protein in 30 minutes, easy gym dinner.",
      hero="sliced grilled chicken over cilantro lime rice with black beans, sweetcorn, avocado slices, cherry tomatoes, romaine, red onion, cheddar and Greek yogurt crema drizzle",
      main="chicken breast, black beans and Greek yogurt", base="cilantro lime rice",
      ingredients=["150g chicken breast","1 cup cooked jasmine rice","1/2 cup canned black beans, drained and rinsed","1/2 cup sweetcorn kernels","1/2 avocado, sliced","1/2 cup cherry tomatoes, halved","1 cup chopped romaine lettuce","1/4 red onion, finely diced","15g cheddar, grated","60g Greek yogurt","1 lime, half juiced and half cut into wedges","2 tbsp chopped fresh coriander","1 tsp smoked paprika","1/2 tsp ground cumin","1/2 tsp garlic powder","1 tsp olive oil","Salt and black pepper"],
      steps=["Season the chicken with the smoked paprika, cumin, garlic powder, salt and pepper. Heat the olive oil in a wide pan over medium-high heat and cook the chicken 6 to 7 minutes per side until golden at the edges and cooked through, then rest it for 5 minutes. That spice mix is the whole burrito-shop flavour, so coat every side properly instead of sprinkling it on in the pan.","While the chicken rests, stir the warm rice with the lime juice, chopped coriander and a pinch of salt. Cilantro lime rice is not a garnish detail - it is the base flavour of the whole bowl, and plain rice under these toppings tastes like something is missing.","Warm the black beans and sweetcorn together in a small pan with a pinch of cumin and salt for 3 to 4 minutes. Warm beans against cold romaine and avocado is the temperature contrast that makes a burrito bowl taste like takeout instead of a salad.","Whisk the Greek yogurt with a squeeze of lime juice, a pinch of salt and a splash of water until it drizzles like crema. Sour cream is the usual topping, but the yogurt version is tangier, pours better and adds protein instead of just fat.","Build the bowl in sections: cilantro lime rice first, then black beans, sweetcorn, romaine, cherry tomatoes, red onion and avocado, with the sliced chicken across the middle. Scatter the cheddar over the warm chicken and rice so it melts slightly, drizzle the yogurt crema over everything and finish with a lime wedge - 58g protein in 30 minutes, no tortilla needed."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="ground-turkey-sweet-potato-skillet", title="Turkey Sweet Potato Skillet - 54g Protein, 30 Minutes",
      cat="30 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-turkey-sweet-potato-skillet.jpg",
      prep=10, cook=20, servings=2, protein=54, cal=640, carbs=55, fat=20,
      desc="Turkey sweet potato skillet with ground turkey, black beans, spinach and cheddar — 54g protein per serving in 30 minutes, easy meal prep.",
      hero="ground turkey and sweet potato skillet with black beans, wilted spinach, red pepper, melted cheddar and a dollop of Greek yogurt",
      main="lean ground turkey and black beans", base="sweet potato",
      ingredients=["300g lean ground turkey","2 medium sweet potatoes, cut into small cubes","1 cup canned black beans, drained and rinsed","2 cups baby spinach","1 red pepper, diced","1 small onion, finely diced","2 garlic cloves, minced","30g cheddar, grated","100g Greek yogurt","1 tbsp olive oil","1 tsp smoked paprika","1 tsp ground cumin","1/2 tsp chilli flakes","Salt and black pepper"],
      steps=["Heat the olive oil in a large deep pan over medium-high heat. Add the sweet potato cubes with salt, pepper and half the smoked paprika, spread them in one layer and cook for 10 to 12 minutes, turning every few minutes, until golden at the edges and tender in the middle. Small cubes are the trick - big chunks take forever and the turkey would be waiting on them.","Push the sweet potato to the edges of the pan, add the ground turkey in the middle and leave it alone for 3 to 4 minutes. That undisturbed contact is what browns turkey properly; stir it too early and it steams grey in its own juice. Break it into crumbles once a crust forms.","Add the onion, red pepper, garlic, cumin, chilli flakes and the rest of the paprika. Cook for 4 to 5 minutes until the pepper softens and the spices coat everything - the pan should smell smoky and warm, not raw.","Stir in the black beans and cook for 2 minutes to heat them through, then fold in the baby spinach a handful at a time until it just wilts. The beans are doing quiet protein work here, and the spinach cooks in the residual heat so it stays green instead of turning to mush.","Take the pan off the heat, scatter the cheddar over the top and cover for 2 minutes so it melts into the turkey and sweet potato. Serve with a big dollop of Greek yogurt on each portion - cool and tangy against the smoky skillet - for 54g protein per serving in 30 minutes, with the second portion already handled."],
      products=[("Large Non-Stick Pan","large non stick frying pan"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="ground-beef-taco-bowl-high-protein", title="Ground Beef Taco Bowl - 54g Protein, 25 Minutes",
      cat="30 Min", board="High Protein Meals for Gym Guys", img="HealthyBiteHub-pin-ground-beef-taco-bowl.jpg",
      prep=10, cook=15, servings=1, protein=54, cal=680, carbs=58, fat=26,
      desc="Ground beef taco bowl with seasoned lean beef, rice, black beans, corn and avocado — 54g protein in 25 minutes, easy gym dinner.",
      hero="seasoned ground beef in the centre of a bowl with white rice, sweetcorn, diced tomato salsa, black beans, avocado and Greek yogurt",
      main="lean ground beef and black beans", base="rice",
      ingredients=["180g lean ground beef (90% lean)","1 cup cooked white rice","1/2 cup canned black beans, drained and rinsed","1/2 cup sweetcorn kernels","1/2 avocado, sliced","1 tomato, finely diced","1/4 red onion, finely diced","60g Greek yogurt","15g cheddar, grated","1 cup chopped romaine lettuce","1 lime, half juiced and half cut into wedges","2 tbsp chopped fresh coriander","1 tsp smoked paprika","1 tsp ground cumin","1/2 tsp garlic powder","1/2 tsp chilli powder","1 tsp olive oil","Salt and black pepper"],
      steps=["Heat the olive oil in a wide pan over high heat and add the ground beef in one flat layer. Leave it completely alone for 3 to 4 minutes so a dark, crispy crust forms on the underside. That crust is the difference between taco-shop beef and grey steamed mince, and it carries the whole bowl.","Break the beef into crumbles and season with the smoked paprika, cumin, garlic powder, chilli powder, salt and pepper. Cook for 3 to 4 more minutes until browned all over, then squeeze over the lime juice. Seasoning after the crust forms keeps the spices from burning on the hot pan.","While the beef cooks, warm the black beans and sweetcorn together in a small pan with a pinch of cumin and salt for 3 minutes. Stir the diced tomato and red onion with a pinch of salt and chopped coriander for a quick fresh salsa - two minutes of chopping that makes the bowl taste like takeout.","Whisk the Greek yogurt with a squeeze of lime juice, a pinch of salt and a splash of water until it drizzles like crema. It gives you the cool, tangy taco topping with protein instead of the sour cream most taco bowls hide under.","Build the bowl in sections: rice first, then the crispy beef in the centre, black beans, sweetcorn, romaine, tomato salsa and avocado around it. Scatter the cheddar over the warm beef so it melts slightly, drizzle the yogurt crema over everything and finish with coriander and a lime wedge - 54g protein in 25 minutes, all the taco flavour, no shell required."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="buffalo-chicken-mac-and-cheese", title="Buffalo Chicken Mac & Cheese - 58g Protein, 30 Minutes",
      cat="30 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-buffalo-chicken-mac-and-cheese.jpg",
      prep=10, cook=20, servings=2, protein=58, cal=640, carbs=52, fat=22,
      desc="Buffalo chicken mac and cheese with cottage cheese sauce, cheddar and celery crunch — 58g protein in 30 minutes, creamy gym dinner.",
      hero="creamy elbow macaroni cheese topped with buffalo-sauced chicken strips, crispy turkey bacon bits and chopped parsley in a skillet",
      main="chicken breast and cottage cheese", base="elbow macaroni",
      ingredients=["300g chicken breast, cut into thick strips","160g elbow macaroni (dry weight)","150g cottage cheese","60g Greek yogurt","40ml hot sauce (buffalo style), plus extra to serve","15g butter","40g cheddar, grated","30g turkey bacon, diced","2 celery sticks, finely diced","2 spring onions, sliced","2 tbsp chopped fresh parsley","1 tsp smoked paprika","1/2 tsp garlic powder","1 tsp olive oil","Salt and black pepper"],
      steps=["Cook the macaroni in well-salted water until just al dente, then save a mug of the pasta water before draining. That starchy water is what turns the cottage cheese blend into a glossy cheese sauce that coats every elbow instead of pooling at the bottom of the skillet.","Crisp the turkey bacon in a dry pan for 3 to 4 minutes and set it aside. Season the chicken strips with the smoked paprika, garlic powder, salt and pepper, then sear them in the olive oil over medium-high heat for 4 to 5 minutes per side until golden and cooked through. Rest them while you make the sauce.","Blend the cottage cheese and Greek yogurt until completely smooth. This is the high-protein mac and cheese trick: blended cottage cheese gives the sauce its creamy, tangy body with far more protein than a butter-and-cream base, and once the cheddar and hot sauce go in, nobody tastes cottage cheese.","Melt the butter in the pasta pan over low heat, stir in half the hot sauce, then take the pan off the heat and whisk in the cottage cheese blend, the grated cheddar and a splash of pasta water until the sauce turns silky and orange. Boiling it hard will split the sauce, so gentle heat only from here.","Fold the macaroni through the cheese sauce until every piece is coated, loosening with pasta water a spoon at a time. Toss the chicken strips in the remaining hot sauce with a knob of the butter from the pan, lay them over the mac and cheese, and finish with the crispy turkey bacon bits, celery, spring onions and parsley - 58g protein per serving in 30 minutes, with the second portion already handled."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Personal Blender","personal blender for protein shakes"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
 dict(slug="sheet-pan-chicken-fajitas", title="Sheet Pan Chicken Fajitas - 54g Protein, 30 Minutes",
      cat="30 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-sheet-pan-chicken-fajitas.jpg",
      prep=10, cook=20, servings=2, protein=54, cal=620, carbs=54, fat=20,
      desc="Sheet pan chicken fajitas with peppers, onion, black beans and Greek yogurt — 54g protein in 30 minutes, easy high-protein gym dinner.",
      hero="sliced grilled chicken breast over roasted red and green peppers and onion on a dark sheet pan",
      main="chicken breast and black beans", base="warm flour tortillas",
      ingredients=["340g chicken breast","2 bell peppers (1 red, 1 green), sliced into strips","1 large onion, sliced into wedges","1 cup canned black beans, drained and rinsed","4 small flour tortillas","100g Greek yogurt","1 lime, half juiced and half cut into wedges","2 tbsp chopped fresh coriander","1 tbsp olive oil","2 tsp smoked paprika","1 tsp ground cumin","1 tsp garlic powder","1/2 tsp chilli powder","1/2 tsp dried oregano","Salt and black pepper"],
      steps=["Heat the oven to 220C (200C fan) and line a large sheet pan. Toss the pepper strips and onion wedges with half the olive oil, half the spices, salt and pepper, then spread them in one layer with space between the pieces. Crowding is the enemy here: vegetables packed tight steam in their own juice instead of charring at the edges, and those charred edges are the fajita flavour.","Rub the chicken breasts with the remaining olive oil and spices until every side is coated. Lay them on top of the vegetables and roast for 18 to 20 minutes, until the chicken is cooked through and the peppers have blistered, blackened tips. One pan, no flipping, no standing over a stove - that is why sheet pan fajitas are all over Pinterest right now.","While the pan roasts, warm the black beans in a small pan with a pinch of cumin and salt for 3 minutes, and whisk the Greek yogurt with the lime juice and a pinch of salt until it drizzles. The beans quietly add protein and fibre to every tortilla, and the yogurt gives you the cool, tangy topping sour cream usually provides, with protein instead of just fat.","Rest the chicken for 5 minutes on a board, then slice it thickly against the grain. Resting keeps the juices in the meat, and slicing after resting means the strips stay juicy instead of leaking onto the pan. Tip any board juices back over the peppers - that is free flavour.","Warm the tortillas in a dry pan for 20 seconds per side, then build: black beans first, then peppers and onion, then the sliced chicken, a drizzle of lime yogurt and fresh coriander. Two tortillas per serving gives you 54g protein in 30 minutes, with the second portion already handled for tomorrow."],
      products=[("Baking Sheet Tray","rimmed baking sheet tray"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="garlic-butter-chicken-bites-bowl", title="Garlic Butter Chicken Bites - 54g Protein, 20 Minutes",
      cat="20 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-garlic-butter-chicken-bites.jpg",
      prep=8, cook=12, servings=1, protein=54, cal=640, carbs=58, fat=20,
      desc="Garlic butter chicken bites bowl with jasmine rice and broccoli — 54g protein in 20 minutes, easy high-protein gym dinner for busy nights.",
      hero="garlic butter chicken bites beside white jasmine rice and broccoli florets on a grey plate",
      main="chicken breast", base="jasmine rice",
      ingredients=["170g chicken breast, cut into bite-size cubes","1 cup cooked jasmine rice","1 1/2 cups broccoli florets","15g butter","4 garlic cloves, finely minced","1 tbsp soy sauce","1 tsp honey","1/2 tsp smoked paprika","1/2 tsp garlic powder","1 tsp olive oil","2 spring onions, sliced","1 tsp sesame seeds","Salt and black pepper"],
      steps=["Pat the chicken cubes dry with kitchen paper and season with the smoked paprika, garlic powder, salt and pepper. Dry chicken is the whole secret to garlic butter chicken bites: wet chicken steams in the pan and never gets the golden crust that holds the sauce.","Heat the olive oil in a wide pan over medium-high heat and add the chicken in one layer. Leave it completely alone for 3 to 4 minutes until the underside is deep golden, then turn and cook for 3 to 4 more minutes until cooked through. Bite-size pieces mean more crust per bite, which is why this format beats a plain chicken breast every time.","While the chicken sears, steam or microwave the broccoli for 3 minutes until bright green and just tender. Broccoli that still has bite is what makes this bowl feel fresh next to the rich garlic butter, so stop before it goes soft and dull.","Turn the heat down to low, push the chicken to one side and melt the butter in the empty space. Add the minced garlic and cook for 30 seconds until fragrant but not brown - burnt garlic turns bitter and ruins the sauce. Stir in the soy sauce and honey, then toss everything together for 1 minute until the bites look glossy and coated.","Serve the garlic butter chicken bites over the jasmine rice with the broccoli alongside, spooning every drop of pan sauce over the rice. Finish with spring onions and sesame seeds - 54g protein in 20 minutes, with a sauce you will want to put on everything."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="leftover-turkey-fried-rice", title="Leftover Turkey Fried Rice - 50g Protein, 15 Minutes",
      cat="15 Min", board="15 Minute Easy Protein Recipes", img="HealthyBiteHub-pin-leftover-turkey-fried-rice.jpg",
      prep=5, cook=10, servings=1, protein=50, cal=570, carbs=52, fat=16,
      desc="Leftover turkey fried rice with egg, peas and spring onion — 50g protein in 15 minutes, easy high-protein gym dinner from Christmas leftovers.",
      hero="golden fried rice with turkey pieces, scrambled egg, peas and spring onion in a bowl",
      main="leftover turkey and egg", base="cooked rice",
      ingredients=["120g leftover cooked turkey, shredded or diced","1 cup cold cooked rice","1 large egg, beaten","80g frozen peas","1/2 red bell pepper, sliced","1/2 yellow bell pepper, sliced","2 spring onions, sliced","2 garlic cloves, finely minced","1 tsp fresh ginger, grated (optional)","1 tbsp soy sauce","1 tsp sesame oil","1 tsp olive oil","Chilli sauce, to serve (optional)","Black pepper"],
      steps=["Break up the cold cooked rice with wet fingers so there are no hard clumps. Cold, day-old rice is the whole secret of leftover turkey fried rice: fresh warm rice steams and turns sticky in the pan, while cold grains stay separate and fry properly, which is exactly why Christmas leftovers make better fried rice than rice cooked today.","Heat the olive oil in a wide pan or wok over medium-high heat. Pour in the beaten egg, let it set for 20 seconds, then scramble it into soft ribbons and push it to one side. Cooking the egg first keeps it fluffy instead of coating every grain of rice in a thin, rubbery layer.","Add the garlic, ginger and the white parts of the spring onions to the empty side of the pan and cook for 30 seconds until fragrant. Add the shredded turkey and frozen peas and stir-fry for 2 to 3 minutes, just until the turkey is hot through and starting to catch golden edges - leftover turkey is already cooked, so you are crisping it, not cooking it again.","Tip in the rice and spread it across the pan in one layer. Leave it completely alone for 2 minutes so the bottom grains toast, then toss everything together with the egg. That quiet 2 minutes is where fried rice gets its flavour, and stirring too early is why homemade versions taste steamed instead of fried.","Pour the soy sauce around the hot edge of the pan, not over the rice, so it sizzles and seasons evenly. Toss for 1 more minute, turn off the heat, then stir in the sesame oil, spring onion greens, black pepper, with chilli sauce on the side. Sesame oil goes in off the heat because its flavour burns away in a hot pan. Serve straight away - 50g protein in 15 minutes from food that was already in your fridge."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="mediterranean-chicken-rice-bowl", title="Mediterranean Chicken Bowl - 55g Protein, 30 Minutes",
      cat="30 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-mediterranean-chicken-bowl.jpg",
      prep=10, cook=20, servings=1, protein=55, cal=680, carbs=62, fat=20,
      desc="Mediterranean chicken rice bowl with shawarma spices, potato wedges and garlic yogurt — 55g protein in 30 minutes, easy high-protein gym dinner.",
      hero="shawarma-spiced chicken over yellow turmeric rice with potato wedges, cucumber tomato salad, garlic yogurt sauce and lemon",
      main="chicken breast", base="turmeric rice",
      ingredients=["170g chicken breast, cut into strips","1 cup cooked turmeric rice","150g potato, cut into wedges","100g Greek yogurt","1 garlic clove, finely grated","1/2 lemon, juiced, plus a wedge to serve","1/2 cucumber, diced","1 tomato, diced","1/4 red onion, thinly sliced","2 tsp shawarma spice mix (or paprika, cumin, turmeric and cinnamon)","1 tsp olive oil","2 tbsp chopped fresh parsley","Salt and black pepper"],
      steps=["Toss the potato wedges with half the olive oil, salt, pepper and a pinch of the shawarma spice, then air-fry or roast at 220C (200C fan) for 18 to 20 minutes until crisp at the edges. Mediterranean chicken rice bowls are one of the most saved meal prep ideas on Pinterest right now, and the crispy potato wedges are what make this version feel like a proper plate instead of plain chicken and rice.","While the potatoes cook, rub the chicken strips with the remaining olive oil and shawarma spice until every piece is coated. The spice mix does the heavy lifting here: paprika and turmeric give the colour, cumin gives the warmth, and a little cinnamon is the background note that makes shawarma taste like shawarma instead of generic spiced chicken.","Sear the chicken in a hot pan for 4 to 5 minutes per side until deeply golden with charred edges and cooked through. Do not move the strips for the first few minutes - that contact with the hot pan is where the flavour crust forms. Rest the chicken for 3 minutes, then slice it thickly so the juices stay in the meat.","Whisk the Greek yogurt with the grated garlic, lemon juice and a pinch of salt until it drizzles. This garlic yogurt sauce replaces the usual mayo-based white sauce and quietly adds about 10g protein to the bowl. Toss the cucumber, tomato and red onion with a squeeze of lemon and a pinch of salt - that sharp, crunchy salad is what cuts through the warm spices.","Build the bowl with turmeric rice first, then the sliced shawarma chicken, potato wedges and cucumber tomato salad in sections. Drizzle the garlic yogurt over everything, finish with parsley and a lemon wedge, and eat it while the potatoes are still crisp - 55g protein in 30 minutes, with every part of the bowl tasting different."],
      products=[("Air Fryer","air fryer"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="honey-garlic-chicken-bowl", title="Honey Garlic Chicken Bowl - 56g Protein, 25 Minutes",
      cat="25 Min", board="Post Workout Meals", img="HealthyBiteHub-pin-honey-garlic-chicken-bowl.jpg",
      prep=10, cook=15, servings=1, protein=56, cal=640, carbs=66, fat=16,
      desc="Honey garlic chicken bowl with jasmine rice, parsley and black sesame — 56g protein in 25 minutes, easy high-protein gym dinner.",
      hero="glossy honey garlic chicken pieces beside jasmine rice with parsley and black sesame seeds on a white plate",
      main="chicken breast", base="jasmine rice",
      ingredients=["170g chicken breast, cut into bite-size pieces","1 cup cooked jasmine rice","1/2 tsp chilli flakes (optional)","3 garlic cloves, finely minced","2 tbsp honey","2 tbsp soy sauce","1 tbsp rice vinegar or lemon juice","1 tsp cornflour mixed with 2 tbsp cold water","1 tsp olive oil","1 tsp black sesame seeds","2 tbsp chopped fresh parsley","1/2 tsp smoked paprika","Salt and black pepper"],
      steps=["Pat the chicken pieces dry with kitchen paper and season with the smoked paprika, salt and pepper. Honey garlic chicken bowls are one of the most saved high-protein dinners on Pinterest right now, and the reason they work is contrast: sticky, sweet-salty chicken beside plain rice with fresh parsley. Dry chicken is where it starts, because wet chicken steams in the pan and the glaze slides straight off instead of clinging to a golden crust.",
             "Heat the olive oil in a wide pan over medium-high heat and add the chicken in one layer with space between the pieces. Leave it alone for 4 minutes until the underside is deep golden, then turn and cook for 3 to 4 more minutes until cooked through. Bite-size pieces give you more crust per bite than a whole breast, and that crust is what the honey garlic sauce grabs onto.",
             "While the chicken sears, fluff the jasmine rice and press it into a small bowl, then turn it out as a neat dome. It sounds like a small thing, but that dome is what makes a honey garlic chicken bowl look like the saved Pinterest version instead of a plain plate of chicken and rice. Sprinkle the black sesame over the rice now, while it is warm, so the seeds stick instead of rolling off.",
             "Turn the heat down to low and add the minced garlic to the pan for 30 seconds until fragrant but not brown. Pour in the honey, soy sauce and rice vinegar and let it bubble for 1 minute, then stir in the cornflour slurry. The sauce will turn glossy and thick enough to coat the back of a spoon almost immediately - that shine is the whole look of a honey garlic chicken bowl, and it comes from the cornflour, not from extra honey.",
             "Toss the chicken through the glaze for 1 minute until every piece looks lacquered, then serve it beside the jasmine rice dome. Spoon any extra sauce over the chicken, finish with fresh parsley and the chilli flakes if you like heat, and eat it while the glaze is still sticky - 56g protein in 25 minutes, sweet, salty and garlicky in every bite."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="creamy-cajun-chicken-pasta", title="Creamy Cajun Chicken Pasta - 62g Protein, 30 Minutes",
      cat="30 Min", board="45 Minute Meal Prep Recipes", img="HealthyBiteHub-pin-creamy-cajun-chicken-pasta.jpg",
      prep=10, cook=20, servings=2, protein=62, cal=690, carbs=64, fat=20,
      desc="Creamy Cajun chicken pasta with peppers and cottage cheese sauce — 62g protein in 30 minutes, easy high-protein meal prep dinner.",
      hero="creamy Cajun penne pasta topped with sliced spiced chicken, paprika and parsley in a bowl",
      main="chicken breast and cottage cheese", base="penne pasta",
      ingredients=["300g chicken breast, cut into bite-size pieces","140g penne pasta (dry weight)","150g cottage cheese","60g Greek yogurt","1 red bell pepper, sliced","1 green bell pepper, sliced","1 small onion, finely diced","3 garlic cloves, minced","2 tsp Cajun seasoning, divided","30g parmesan, finely grated","1 tsp olive oil","2 tbsp chopped fresh parsley","Salt and black pepper"],
      steps=["Cook the penne in well-salted water until just al dente, then save a mug of the pasta water before draining. Creamy Cajun chicken pasta is one of the most saved meal prep bowls on Pinterest right now because it eats like restaurant pasta but portions like gym food. That starchy pasta water is the quiet ingredient: it turns the blended cottage cheese into a sauce that clings to every tube instead of sitting thin at the bottom of the pan.",
             "Toss the chicken pieces with half the Cajun seasoning, salt and pepper. Sear them in the olive oil over medium-high heat for 4 to 5 minutes until deeply golden with darkened spice edges, then set them aside. Cajun seasoning needs direct contact with a hot pan to bloom - the paprika and herbs toast in the oil and that toasted crust is where the smoky flavour of the whole dish comes from.",
             "In the same pan, cook the onion and bell peppers for 4 minutes until softened with charred edges, then add the garlic and the remaining Cajun seasoning for 30 seconds. The peppers are the classic Cajun trinity partner here: sweet, soft and colourful against the creamy sauce, and cooking them in the chicken pan picks up every browned spice bit left behind.",
             "Blend the cottage cheese and Greek yogurt until completely smooth. Take the pan off the heat, pour the blend over the peppers with a splash of hot pasta water, and stir until it turns into a glossy, pale-orange sauce. This is the high-protein trick: blended cottage cheese gives you a creamy pasta sauce with far more protein than double cream, and the Cajun spices mean nobody tastes cottage cheese at all. Keep it off a hard boil or the sauce can split.",
             "Fold the penne and chicken through the sauce, loosening with pasta water a spoon at a time until every piece shines. Stir in half the parmesan, then serve with the rest on top and plenty of fresh parsley - 62g protein per serving in 30 minutes, spicy and creamy, with the second portion already boxed for tomorrow."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Personal Blender","personal blender for protein shakes"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="coconut-chicken-rice-bowl", title="Coconut Chicken Rice Bowl - 54g Protein, 30 Minutes",
      cat="30 Min", board="Chicken Protein Bowls & Gym Meals", img="HealthyBiteHub-pin-coconut-chicken-rice-bowl.jpg",
      prep=12, cook=18, servings=1, protein=54, cal=680, carbs=68, fat=22,
      desc="Coconut chicken rice bowl with crispy chicken, carrot, potato and spring onion — 54g protein in 30 minutes, a creamy high-protein gym dinner.",
      hero="crispy sliced chicken over jasmine rice with golden coconut curry sauce, carrot, potato, sesame seeds and spring onion in a green bowl",
      main="chicken breast", base="jasmine rice",
      ingredients=["170g chicken breast, butterflied and flattened","1 cup cooked jasmine rice","120ml light coconut milk","1 small carrot, cut into chunks","1 small potato, cut into chunks","1/2 yellow bell pepper, cut into chunks","1/2 small onion, finely diced","2 garlic cloves, minced","1 tsp curry powder","1/2 tsp turmeric","30g panko breadcrumbs","1 egg, beaten","2 tbsp plain flour","1 tsp olive oil, plus spray oil for the crumb","1 tsp black and white sesame seeds","1 spring onion, finely sliced","Salt and black pepper"],
      steps=["Flatten the chicken breast to an even thickness, season it, then coat it in flour, beaten egg and panko, pressing the crumbs on firmly. Coconut chicken rice bowls are all over the high-protein dinner search right now, and this version keeps the part people actually crave: a crispy chicken cutlet sliced over rice, with a golden coconut curry sauce pooling beside it instead of soaking the crumb soft. An even thickness means the chicken cooks in minutes and stays juicy inside the crust.",
             "Cook the crumbed chicken in a hot non-stick pan with the olive oil and a light spray of oil for 4 to 5 minutes per side until deep golden and crisp. Rest it on a rack or kitchen paper while you make the sauce. Resting matters here: slice too soon and the juices run into the crumb, and the whole point of a coconut chicken rice bowl like this is crisp chicken against a creamy sauce.",
             "In the same pan, soften the onion, carrot, potato and yellow pepper for 5 minutes, then add the garlic, curry powder and turmeric for 30 seconds until fragrant. Those chunky vegetables are what make the sauce look and eat like a proper curry rather than a thin flavoured milk, and the turmeric is where the deep golden colour comes from.",
             "Pour in the light coconut milk with a splash of water, season well, and simmer for 6 to 8 minutes until the potato and carrot are tender and the sauce thickens enough to coat a spoon. Light coconut milk keeps this gym-friendly: you still get the creamy coconut flavour, but the protein stays the headline at 54g instead of the fat quietly taking over the bowl.",
             "Spoon the jasmine rice into one side of a wide bowl and the coconut curry sauce and vegetables into the other. Slice the crispy chicken into strips and lay it across the middle, then finish with black and white sesame seeds and sliced spring onion. Serve it straight away while the crumb is still crunchy - 54g protein in 30 minutes, creamy, golden and properly satisfying after training."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="garlic-parmesan-chicken-pasta", title="Garlic Parmesan Chicken Pasta - 60g Protein, 30 Minutes",
      cat="30 Min", board="High Protein Meals for Gym Guys", img="HealthyBiteHub-pin-garlic-parmesan-chicken-pasta.jpg",
      prep=10, cook=20, servings=2, protein=60, cal=670, carbs=62, fat=19,
      desc="Garlic parmesan chicken pasta with cottage cheese sauce, grilled chicken and chives — 60g protein in 30 minutes, easy meal prep.",
      hero="creamy garlic parmesan pasta in a white bowl topped with grilled chicken, parmesan shavings and chopped chives",
      main="chicken breast and cottage cheese", base="casarecce pasta",
      ingredients=["300g chicken breast","140g casarecce or penne pasta (dry weight)","150g cottage cheese","60g Greek yogurt","4 garlic cloves, finely minced","40g parmesan, finely grated, plus shavings to serve","1 tsp Italian seasoning","1/2 tsp smoked paprika","1 tsp olive oil","2 tbsp chopped fresh chives or parsley","Salt and black pepper"],
      steps=["Cook the pasta in well-salted water until just al dente, then save a mug of the pasta water before draining. Garlic parmesan chicken pasta is sitting near the top of the high-protein meal prep search right now because it eats like a restaurant plate but portions like gym food. That starchy pasta water is the quiet ingredient: it turns blended cottage cheese into a glossy sauce that clings to every twist of pasta instead of pooling at the bottom of the bowl.",
             "Season the chicken breast with the Italian seasoning, smoked paprika, salt and pepper, then sear it in the olive oil over medium-high heat for 5 to 6 minutes per side until golden with clear grill-style marks and cooked through. Rest it for 3 minutes, then slice it thickly. Slicing the chicken and laying it over the pasta, rather than mixing it in, is what makes a garlic parmesan chicken pasta bowl look generous and keeps the chicken juicy.",
             "Blend the cottage cheese and Greek yogurt until completely smooth. In the same pan over low heat, cook the minced garlic for 30 seconds until fragrant but not brown - garlic is the headline flavour here, and browned garlic turns bitter fast. Four cloves sounds like a lot, but parmesan and cottage cheese are rich enough to carry it.",
             "Take the pan off the heat and stir in the blended cottage cheese with a splash of hot pasta water until it turns into a silky, pale sauce. This is the high-protein trick: blended cottage cheese gives you a creamy garlic parmesan sauce with far more protein than double cream, and the garlic and parmesan mean nobody tastes cottage cheese at all. Keep it off a hard boil or the sauce can split.",
             "Fold the pasta through the sauce, loosening with pasta water a spoon at a time until every piece shines, then stir in most of the grated parmesan. Serve in wide bowls with the sliced grilled chicken on top, parmesan shavings and chopped chives - 60g protein per serving in 30 minutes, garlicky and creamy, with the second portion already boxed for tomorrow."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Personal Blender","personal blender for protein shakes"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="chicken-shawarma-bowl", title="Chicken Shawarma Bowl - 56g Protein, 30 Minutes",
      cat="30 Min", board="High Protein Meals for Gym Guys", img="HealthyBiteHub-pin-chicken-shawarma-bowl.jpg",
      prep=12, cook=18, servings=1, protein=56, cal=660, carbs=62, fat=18,
      desc="Chicken shawarma bowl with spiced chicken, turmeric rice, cucumber, tomato and garlic yogurt — 56g protein in 30 minutes, easy gym dinner.",
      hero="sliced spiced chicken shawarma over turmeric rice with flaxseeds, cucumber tomato salad and garlic yogurt sauce beside the bowl",
      main="chicken breast and Greek yogurt", base="turmeric rice",
      ingredients=["170g chicken breast, sliced into strips","1 cup cooked basmati rice","80g Greek yogurt","1/2 cucumber, diced","1 tomato, diced","1/4 red onion, thinly sliced","2 garlic cloves, finely grated","1 tsp ground cumin","1 tsp smoked paprika","1/2 tsp ground turmeric, plus a pinch for the rice","1/2 tsp ground coriander","1/4 tsp ground cinnamon","Juice of 1/2 lemon","1 tsp olive oil","2 tbsp chopped fresh parsley","1 tsp flaxseeds, to finish","Salt and black pepper"],
      steps=["Toss the chicken strips with the cumin, smoked paprika, turmeric, coriander, cinnamon, half the garlic, half the lemon juice, the olive oil, salt and pepper, then leave them while you chop the salad. Chicken shawarma bowls are showing up in both the high-protein dinner and the meal prep search on Pinterest right now, and the spice mix is the whole point: warm, earthy and slightly sweet from the cinnamon, nothing like plain grilled chicken. Even 10 minutes in the spices while you prep everything else makes a real difference.",
             "Stir the Greek yogurt with the remaining garlic, the rest of the lemon juice and a pinch of salt, then loosen it with a teaspoon of water until it drizzles. This garlic yogurt sauce is doing two jobs in a chicken shawarma bowl: it cools the warm spices, and the Greek yogurt quietly adds extra protein on top of the chicken. Keep it cold in the fridge until the moment you serve, because cold sauce over hot chicken is the contrast that makes the bowl.",
             "Cook the chicken strips in a hot non-stick pan in one layer for 4 to 5 minutes, turning once, until the edges char and darken. Do not stir constantly - shawarma chicken needs contact with the hot pan so the spices toast and the edges crisp, the way the meat does on a vertical spit. Thin strips cook fast, so watch the last minute and pull them while they are still juicy inside.",
             "Warm the cooked basmati rice with a pinch of turmeric and a pinch of salt until it turns pale gold. Turmeric rice is the classic shawarma bowl base: the colour makes the whole plate look like the saved Pinterest version, and the mild earthy flavour sits under the spiced chicken without fighting it. Fluff it with a fork so the grains stay separate instead of clumping under the sauce.",
             "Build the bowl in sections: turmeric rice first, then the charred chicken shawarma strips, then piles of diced cucumber, tomato and red onion. Drizzle the cold garlic yogurt generously over the chicken, scatter the parsley and flaxseeds over the sliced chicken, and serve straight away - 56g protein in 30 minutes, warm spices, cold sauce and crunchy salad in every forkful."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="egg-roll-in-a-bowl", title="Egg Roll in a Bowl - 50g Protein, 20 Minutes",
      cat="20 Min", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-egg-roll-in-a-bowl.jpg",
      prep=8, cook=12, servings=2, protein=50, cal=480, carbs=24, fat=19,
      desc="Egg roll in a bowl with lean ground turkey, cabbage, carrot and sesame — 50g protein in 20 minutes, easy high-protein meal prep.",
      hero="ground turkey egg roll in a bowl with shredded cabbage, carrot strips, spring onion and sesame seeds",
      main="lean ground turkey", base="shredded cabbage and carrot",
      ingredients=["500g lean ground turkey","400g shredded green cabbage","2 carrots, cut into thin strips","3 spring onions, sliced","3 garlic cloves, minced","1 tbsp fresh ginger, grated","3 tbsp low-sodium soy sauce","1 tbsp rice vinegar","2 tsp sesame oil","1 tsp olive oil","1 tsp sesame seeds","1/2 tsp chilli flakes (optional)","Salt and black pepper"],
      steps=["Heat the olive oil in a large pan or wok over high heat and add the ground turkey in an even layer. Leave it alone for 3 minutes before you start breaking it up. Egg roll in a bowl is sitting at the top of the high-protein meal prep search right now because it tastes like the inside of a takeaway egg roll with none of the wrapping or frying - and that flavour starts with turkey that actually browns instead of steaming grey in its own juices.",
             "Break the turkey into crumbles and cook for 4 to 5 more minutes until the edges are dark golden and no pink remains. Season with black pepper and the chilli flakes if you like heat. Those browned, slightly crisp crumbles are what make an egg roll bowl eat like a proper filling rather than plain mince, so give them time in the hot pan before anything wet goes in.",
             "Add the garlic and ginger and stir for 30 seconds until the pan smells like a takeaway kitchen. Garlic and ginger are the two flavours your brain reads as egg roll, and cooking them briefly in the turkey fat spreads them through the whole bowl. Do not let them brown - burnt garlic turns bitter and will sit on top of every other flavour.",
             "Add the shredded cabbage and carrot strips with the soy sauce and rice vinegar, then toss over high heat for 3 to 4 minutes. You want the cabbage wilted and glossy but still with bite, and the carrot strips bright orange against the green. Cook it longer and the cabbage goes soft and watery; egg roll filling is supposed to have crunch, and that crunch is what keeps a 50g protein bowl feeling like food, not diet food.",
             "Take the pan off the heat and stir through the sesame oil, then serve in wide bowls topped with sliced spring onion and sesame seeds. The sesame oil goes in last so its nutty flavour stays on top instead of cooking off - 50g protein per serving in 20 minutes, savoury, gingery and crunchy, with the second portion already boxed for tomorrow."],
      products=[("Large Non-Stick Pan","large non stick frying pan"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="crispy-chicken-sweet-potato-bowl", title="Crispy Chicken Sweet Potato - 54g Protein, 30 Minutes",
      cat="30 Min", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-crispy-chicken-sweet-potato-bowl.jpg",
      prep=12, cook=18, servings=1, protein=54, cal=640, carbs=58, fat=19,
      desc="Crispy chicken sweet potato bowl with panko chicken, roasted sweet potato and greens — 54g protein in 30 minutes, easy gym dinner.",
      hero="crispy panko chicken strips over roasted sweet potato chunks with leafy greens and cherry tomatoes on a plate",
      main="chicken breast", base="roasted sweet potato",
      ingredients=["170g chicken breast, cut into thick strips","35g panko breadcrumbs","1 egg, beaten","250g sweet potato, cut into chunks","60g mixed leafy greens","6 cherry tomatoes, halved","1 tsp smoked paprika","1 tsp garlic powder","1/2 tsp dried oregano","2 tsp olive oil, divided","Juice of 1/2 lemon","2 tbsp beetroot relish, to serve","Salt and black pepper"],
      steps=["Heat the oven to 220C and toss the sweet potato chunks with half the olive oil, half the smoked paprika, salt and pepper on a baking tray. Crispy chicken sweet potato bowls are showing up in the protein bowl search on Pinterest right now because they give you crunch, sweetness and a proper 54g of protein in one plate. Roast the sweet potato for 18 minutes, turning once, until the edges caramelise and darken - those sticky edges are the flavour, so do not pull them early.",
             "While the sweet potato roasts, season the chicken strips with the garlic powder, oregano, the rest of the paprika, salt and pepper. Dip each strip in the beaten egg, then press it firmly into the panko so the crumbs coat every side. Pressing, not just rolling, is what keeps the crust on the chicken instead of in the pan, and thick strips stay juicy inside while the outside turns crisp.",
             "Heat the remaining olive oil in a non-stick pan over medium-high heat and cook the crumbed chicken strips for 3 to 4 minutes per side until deep golden and cooked through. Leave them alone for the first 2 minutes on each side - moving crispy chicken too early tears the crust off. You are looking for an even, crunchy shell you can hear when the tongs tap it.",
             "Put the leafy greens and halved cherry tomatoes in a wide bowl and squeeze the lemon juice over them with a pinch of salt. The sharp lemon and fresh greens are not decoration in a crispy chicken sweet potato bowl: they cut through the rich crust and the sweet roasted potato so the last bite tastes as good as the first. Toss them just before serving so the leaves stay crisp.",
             "Pile the roasted sweet potato over the greens, lay the crispy chicken strips on top and scatter the cherry tomatoes around and spoon the beetroot relish in small piles at the edges. Serve straight away while the crust is still crunchy against the soft sweet potato - 54g protein in 30 minutes, crispy, sweet, fresh and filling enough that nobody misses a takeaway."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="steak-fajita-rice-bowl", title="Steak Fajita Rice Bowl - 56g Protein, 30 Minutes",
      cat="30 Min", board="High Protein Meals for Gym Guys", img="HealthyBiteHub-pin-steak-fajita-rice-bowl.jpg",
      prep=12, cook=18, servings=2, protein=56, cal=680, carbs=64, fat=21,
      desc="Steak fajita rice bowl with seared beef strips, peppers, onion and rice — 56g protein in 30 minutes, easy meal prep for gym guys.",
      hero="sliced steak fajita strips with red and orange peppers and onion beside white rice with sesame seeds in a bowl",
      main="lean beef steak", base="white rice",
      ingredients=["400g lean beef steak (sirloin or flank), cut into strips","2 bell peppers (red and orange), sliced","1 onion, sliced","300g cooked white rice","2 garlic cloves, minced","1 tsp smoked paprika","1 tsp ground cumin","1/2 tsp chilli powder","Juice of 1 lime","2 tsp olive oil, divided","2 tbsp chopped fresh coriander or parsley","1 tsp black sesame seeds","Salt and black pepper"],
      steps=["Toss the beef strips with the smoked paprika, cumin, chilli powder, half the lime juice, salt and pepper, then leave them while you slice the peppers and onion. Steak fajita bowls are ranking in the protein bowl search on Pinterest right now because they eat like a restaurant fajita platter but portion like meal prep. Even 10 minutes in the spices while you prep makes the beef taste seasoned all the way through, not just on the surface.",
             "Heat half the olive oil in a large pan over high heat until it shimmers, then add the beef strips in one layer. Leave them completely alone for 2 minutes so a dark crust forms, then toss and cook for 2 to 3 more minutes until browned at the edges and still juicy inside. Crowding the pan or stirring constantly steams the steak grey, and grey steak is where fajita bowls go wrong.",
             "Lift the beef out to a plate and add the remaining olive oil, peppers and onion to the same hot pan. Cook for 5 to 6 minutes, stirring now and then, until the peppers soften with charred edges and the onion turns sweet and golden in the beef juices left behind. Those browned pan juices are free flavour - scrape them up as the vegetables cook.",
             "Add the garlic for the last 30 seconds, then return the beef and any resting juices to the pan with the rest of the lime juice. Toss everything together for 1 minute so the lime lifts the spices and the beef warms back through without overcooking. Steak fajita strips should still be tender when you bite them, so this final toss is a warm-through, not a second cook.",
             "Divide the warm white rice between two bowls, pile the steak, peppers and onion beside it, and finish with chopped coriander or parsley and black sesame seeds over the rice. Serve straight away - 56g protein per serving in 30 minutes, smoky, limey and charred at the edges, with the second bowl already boxed for tomorrow."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="marry-me-salmon", title="Creamy Marry Me Salmon - 46g Protein, 25 Minutes",
      cat="30 Min", board="Healthy Food Bowls for Muscle Gain", img="HealthyBiteHub-pin-marry-me-salmon.jpg",
      prep=10, cook=15, servings=2, protein=46, cal=620, carbs=18, fat=38,
      desc="Marry me salmon in creamy sun-dried tomato sauce with spinach — 46g protein in 25 minutes, an easy high-protein dinner that tastes fancy.",
      hero="seared salmon fillet in creamy sun-dried tomato sauce with fresh spinach leaves and onion in a bowl",
      main="salmon fillets", base="creamy sun-dried tomato sauce",
      ingredients=["2 salmon fillets, about 180g each, skin removed","1 small onion, thinly sliced","3 garlic cloves, minced","60g sun-dried tomatoes in oil, drained and chopped","120ml double cream","100ml chicken or vegetable stock","40g Parmesan, finely grated","80g baby spinach leaves","1 tsp Italian seasoning","1/2 tsp chilli flakes","1 tsp olive oil (or oil from the sun-dried tomato jar)","Salt and black pepper"],
      steps=["Pat the salmon fillets dry and season them well with salt, black pepper and half the Italian seasoning. Marry me salmon is showing up in the high-protein dinner search on Pinterest right now because it takes the viral creamy sun-dried tomato sauce and puts it over salmon instead of chicken - richer, faster, and still 46g protein. Dry fish is the whole secret to the golden crust in the photo, so do not skip the paper towel.",
             "Heat the olive oil in a large non-stick pan over medium-high heat and sear the salmon for 3 minutes on the first side without moving it, then 1 minute on the second side. Lift the fillets onto a plate while they are still slightly soft in the centre. They will finish cooking gently in the sauce, and that two-stage cooking is what keeps marry me salmon flaky instead of dry.",
             "Turn the heat down and cook the sliced onion in the same pan for 3 to 4 minutes until soft and sweet, scraping up the browned salmon bits as it cooks. Add the garlic, chopped sun-dried tomatoes, chilli flakes and the rest of the Italian seasoning for 30 seconds. This is where the sauce gets its colour and its sweet, concentrated tomato flavour.",
             "Pour in the stock and cream, stir in the Parmesan, and simmer for 2 to 3 minutes until the sauce thickens enough to coat the back of a spoon. Taste it before you add more salt - the sun-dried tomatoes and Parmesan are already salty. The sauce should be pale gold and glossy, exactly the kind you want to spoon over every bite of fish.",
             "Return the salmon to the pan and spoon the creamy sun-dried tomato sauce over the fillets. Simmer gently for 2 minutes, then pile the baby spinach leaves over the top, put a lid on for 30 seconds so they just soften, and serve straight away in wide bowls with plenty of sauce - 46g protein in 25 minutes, creamy, garlicky and rich enough to feel like a restaurant dinner."],
      products=[("Non-Stick Frying Pan","non stick frying pan 28cm"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="ground-turkey-teriyaki-bowl", title="Ground Turkey Teriyaki Bowl - 52g Protein, 25 Minutes",
      cat="30 Min", board="45 Minute Meal Prep Recipes", img="HealthyBiteHub-pin-ground-turkey-teriyaki-bowl.jpg",
      prep=10, cook=15, servings=2, protein=52, cal=650, carbs=62, fat=18,
      desc="Ground turkey teriyaki bowl with grated carrot, spring onion and rice — 52g protein in 25 minutes, easy high-protein meal prep for gym guys.",
      hero="ground turkey teriyaki crumbles with grated carrot and sliced spring onion over white rice in a white bowl",
      main="lean ground turkey", base="white rice",
      ingredients=["480g lean ground turkey","300g cooked white rice","1 large carrot, grated","3 spring onions, sliced","3 garlic cloves, minced","1 tbsp fresh ginger, grated","4 tbsp low-sodium soy sauce","2 tbsp honey","1 tbsp rice vinegar","1 tsp sesame oil","1 tsp cornflour mixed with 2 tbsp water","1 tsp olive oil","Salt and black pepper"],
      steps=["Whisk the soy sauce, honey, rice vinegar, sesame oil, garlic and ginger together in a small bowl. Ground turkey teriyaki bowls are at the top of the high-protein meal prep search on Pinterest right now because they taste like takeaway, portion like meal prep, and hit 52g protein without any complicated cooking. Making the teriyaki sauce yourself takes one minute and keeps the sweetness under your control.",
             "Heat the olive oil in a large pan over high heat and add the ground turkey in one even layer. Leave it alone for 3 minutes before breaking it up, so the underside browns properly. Lean turkey turns grey and watery if you stir it constantly; those dark, caramelised crumbles are what make a teriyaki bowl taste like the saved photo instead of plain mince.",
             "Break the turkey into crumbles and cook for 4 to 5 more minutes until browned at the edges and cooked through, seasoning with black pepper. If the pan has a lot of liquid, let it cook off before the sauce goes in - teriyaki sauce poured into a watery pan will never turn glossy, and glossy is the whole point of this bowl.",
             "Stir the grated carrot through the turkey for 1 minute so the orange shreds soften slightly but stay visible. Pour over the teriyaki sauce and the cornflour mixture and toss for 1 to 2 minutes until the sauce thickens, darkens and clings to every crumble and carrot shred. The carrot adds sweetness that balances the salty sauce, so do not cook it until it disappears.",
             "Divide the warm white rice between two bowls, pile the glossy ground turkey teriyaki and carrot over the top so it covers the rice, and finish with a pile of sliced spring onion in the centre. Serve straight away - 52g protein per serving in 25 minutes, sweet, savoury and glossy, with the second bowl already boxed for tomorrow's lunch."],
      products=[("Large Non-Stick Pan","large non stick frying pan"),("Rice Cooker","electric rice cooker"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
dict(slug="greek-yogurt-protein-bowl", title="Greek Yogurt Protein Bowl - 43g Protein, 10 Minutes",
      cat="Smoothies & Snacks", board="Protein Snacks & Smoothies", img="HealthyBiteHub-pin-greek-yogurt-protein-bowl.jpg",
      prep=10, cook=0, servings=1, protein=43, cal=520, carbs=58, fat=9,
      desc="Greek yogurt protein bowl with strawberries, blackberries and granola — 43g protein in 10 minutes, a sweet no-cook high-protein breakfast.",
      hero="thick Greek yogurt bowl topped with sliced strawberries, blackberries, blueberries, golden granola clusters and mint leaves",
      main="0% Greek yogurt", base="mixed berries and granola",
      ingredients=["400g 0% Greek yogurt","80g strawberries, sliced","70g blackberries","40g blueberries","40g crunchy granola","1 tsp honey","Fresh mint leaves, to garnish","1 tsp chia seeds (optional)"],
      steps=["Spoon the Greek yogurt into a wide, shallow bowl and swirl the back of the spoon through it so the surface is thick and rippled, not flat. Greek yogurt protein bowls are all over the protein bowl search on Pinterest right now because they hit like dessert but eat like a proper high-protein breakfast - and with 400g of 0% Greek yogurt this one reaches 43g protein in 10 minutes with zero cooking. Cold yogurt straight from the fridge holds the toppings best.",
             "Slice the strawberries and pile them in a loose cluster on one side of the yogurt, then scatter the blackberries and blueberries around them so the red and dark berries mix together. Berries are not just colour here: their juice bleeds into the yogurt in purple streaks and sweetens every spoonful, which is why this bowl needs only a teaspoon of honey instead of a heavy syrup drizzle.",
             "Sprinkle the granola over the berries in small clusters rather than one solid layer, keeping some yogurt visible between the clusters. Granola is the crunch that stops a yogurt bowl feeling like baby food, but it also softens fast, so it goes on last and the bowl gets eaten straight away. If you meal prep this, keep the granola in a separate small pot until serving.",
             "Drizzle the honey in a thin zigzag over the top and finish with a few fresh mint leaves torn over the berries. The mint sounds like a garnish for photos, but it genuinely lifts the whole bowl - cool against the sweet berries and tangy yogurt. A teaspoon of chia seeds over the top adds fibre if you want it to keep you full even longer.",
             "Eat it immediately with a big spoon, digging down so every bite gets yogurt, berries and granola together - 43g protein in 10 minutes, sweet, creamy and crunchy, with no pan to wash. It works as breakfast before training, a post-workout snack, or the dessert that stops you raiding the fridge at night."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale"),("Meal Prep Bowls","meal prep bowls with lids")]),
dict(slug="white-chicken-chili", title="Creamy White Chicken Chili - 54g Protein, 40 Minutes",
      cat="45 Min", board="45 Minute Meal Prep Recipes", img="HealthyBiteHub-pin-white-chicken-chili.jpg",
      prep=15, cook=25, servings=4, protein=54, cal=580, carbs=46, fat=14,
      desc="Creamy white chicken chili with white beans, potato and corn — 54g protein in 40 minutes, easy high-protein meal prep for cold nights.",
      hero="bowl of creamy white chicken chili with white beans, potato chunks and corn, topped with avocado slices, jalapeno, lime and cilantro",
      main="chicken breast", base="white beans and potato",
      ingredients=["600g chicken breast, cut into bite-size chunks","2 cans white beans (cannellini or Great Northern), drained and rinsed","2 medium potatoes, peeled and diced","150g sweetcorn kernels","1 onion, finely diced","3 garlic cloves, minced","1 jalapeno or 1 small can diced green chiles","750ml chicken stock","100g light cream cheese or 150g Greek yogurt","2 tsp ground cumin","1 tsp dried oregano","1 tsp olive oil","1 avocado, sliced, to serve","Lime wedges and fresh cilantro, to serve","Salt and black pepper"],
      steps=["Heat the olive oil in a large pot over medium heat and cook the diced onion for 4 minutes until soft, then add the garlic, diced jalapeno, cumin and oregano for 30 seconds until the pot smells warm and earthy. White chicken chili is the crockpot-style dinner filling the high-protein dinner and meal prep searches on Pinterest right now - creamy, bean-loaded and built for cold nights. This stovetop version keeps the same comfort in 40 minutes, and the slow-cooker option is in the tips below.",
             "Add the chicken chunks, diced potato and chicken stock, bring everything to a gentle boil, then turn the heat down and simmer for 12 minutes. The potato is doing two jobs here: it makes the chili a complete meal with no rice needed, and as its edges soften it thickens the broth naturally. Keep the simmer gentle - a hard boil toughens chicken breast and breaks the potato into mush.",
             "Stir in the white beans and sweetcorn and simmer for 8 more minutes until the chicken is cooked through and the potato is tender. Mash a ladleful of beans against the side of the pot and stir them back in; that simple trick is what turns a thin soup into a creamy white chicken chili without a drop of heavy cream. The beans also push the protein up, which is how this bowl reaches 54g per serving.",
             "Turn the heat to its lowest setting and stir in the light cream cheese (or Greek yogurt) until it melts into a pale, glossy broth. Never boil the chili after this point or the dairy can split. Taste and add salt, black pepper and a squeeze of lime juice - white chili tastes flat without acid, and the lime is what makes the cumin and green chile flavours wake up.",
             "Ladle the creamy white chicken chili into wide bowls and top each one with avocado slices, a lime wedge, fresh cilantro and a few jalapeno rings, exactly like the photo. Serve straight away - 54g protein per serving in 40 minutes, creamy and gently spicy, with three more bowls already portioned for the week's meal prep."],
      products=[("Meal Prep Bowls","meal prep bowls with lids"),("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="high-protein-breakfast-casserole", title="High-Protein Breakfast Casserole - 47g, 45 Minutes",
      cat="Breakfast", board="High Protein Breakfast & Egg Recipes", img="HealthyBiteHub-pin-breakfast-casserole.jpg",
      prep=15, cook=30, servings=4, protein=47, cal=490, carbs=28, fat=18,
      desc="High protein breakfast casserole with eggs, cottage cheese and chicken — 47g protein in 45 minutes, easy meal prep breakfast for gym guys.",
      hero="golden baked breakfast casserole in a dish with eggs, melted cheese, chicken, potato and vegetables",
      main="eggs, cottage cheese and chicken", base="potato",
      ingredients=["8 large eggs","250g liquid egg whites","250g low-fat cottage cheese","300g chicken breast, cooked and diced","500g potatoes, diced small","1 red bell pepper, diced","1 small onion, finely diced","100g baby spinach","60g grated cheddar cheese","2 garlic cloves, minced","1 tsp smoked paprika","1 tsp olive oil","Salt and black pepper","Chopped chives or spring onions, to serve"],
      steps=["Heat the oven to 190C (375F) and lightly oil a medium baking dish. Toss the diced potato with the olive oil, smoked paprika, salt and pepper, spread it in the dish and bake for 12 minutes while you mix the eggs. High protein breakfast casserole is the one growing search in Pinterest Trends right now, and this version is built for meal prep: one dish, four big slices, 47g protein each in 45 minutes total.",
             "Whisk the eggs and egg whites in a large bowl until no streaks remain, then stir in the cottage cheese. Cottage cheese is the quiet protein booster here - it melts into the eggs as they bake, keeps every slice moist instead of rubbery, and adds far more protein than milk or cream ever could. Season well with salt, black pepper and the minced garlic.",
             "Scatter the diced cooked chicken, bell pepper and onion over the part-baked potato, then lay the spinach on top in an even layer. Pour the egg mixture over everything slowly so it sinks into every corner, and press the spinach down gently with a spoon so no dry leaves sit on the surface and scorch in the oven.",
             "Sprinkle the grated cheddar over the top and bake for 28 to 30 minutes, until the centre is just set and the top is golden at the edges. A knife pushed into the middle should come out clean with no liquid egg on it. Do not overbake it - five extra minutes is the difference between a juicy slice and a dry, spongy one.",
             "Rest the casserole for 5 minutes before cutting it into 4 large slices; it firms up as it stands and slices cleanly instead of crumbling. Finish with chopped chives or spring onions and eat one slice hot - 47g protein, cheesy, filling and properly savoury - then box the other three for the next three mornings."],
      products=[("Glass Meal Prep Containers","glass meal prep containers with lids"),("Digital Kitchen Scale","digital kitchen food scale"),("Cast Iron Skillet","cast iron skillet")]),
dict(slug="honey-garlic-beef-broccoli", title="Honey Garlic Beef & Broccoli - 52g Protein, 25 Minutes",
      cat="Dinner", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-honey-garlic-beef-broccoli.jpg",
      prep=10, cook=15, servings=2, protein=52, cal=560, carbs=52, fat=16,
      desc="Honey garlic beef and broccoli bowl with rice — 52g protein in 25 minutes, an easy high-protein gym dinner that tastes like takeout.",
      hero="glossy honey garlic beef slices and broccoli over white rice in a bowl, sesame seeds on top",
      main="lean beef", base="jasmine rice",
      ingredients=["340g lean beef steak (flank or sirloin), thinly sliced against the grain","2 cups cooked jasmine rice","300g broccoli florets","3 tbsp low-sodium soy sauce","1 1/2 tbsp honey","4 garlic cloves, minced","1 tsp grated fresh ginger","1 tsp cornflour (cornstarch)","1 tsp sesame oil","1 tsp olive oil","2 spring onions, sliced","1 tsp sesame seeds","Black pepper"],
      steps=["Slice the beef thinly against the grain and toss it with the cornflour and a spoonful of the soy sauce, then leave it for 5 minutes while you mix the sauce. Honey garlic beef and broccoli is all over the high protein dinner search on Pinterest right now because it eats like takeout but cooks in one pan - this bowl keeps that glossy sauce and lands at 52g protein in 25 minutes.",
             "Stir the remaining soy sauce with the honey, garlic, ginger, sesame oil and 3 tablespoons of water. This is the whole sauce, so taste it now: it should be salty first, sweet second, with the garlic clearly there. If your honey is very sweet, hold a little back - you can always drizzle more over the finished bowl.",
             "Heat the olive oil in a large pan or wok over high heat until it shimmers. Add the beef in a single layer and leave it alone for 2 minutes so the edges brown and crisp, then stir-fry for 1 more minute until just cooked. Lift the beef out onto a plate - thin beef overcooks in seconds, and it finishes in the sauce later.",
             "In the same pan, add the broccoli with a splash of water, cover and steam for 2 minutes, then uncover and stir-fry for 1 minute so the florets stay bright green with a little char. Return the beef and any juices, pour in the honey garlic sauce and toss for 60 to 90 seconds until every slice is glossy and the sauce clings instead of pooling.",
             "Spoon the warm jasmine rice into two bowls and pile the honey garlic beef and broccoli over the top, spooning the extra sauce over the rice. Finish with spring onions, sesame seeds and black pepper, and eat it straight away - 52g protein per bowl, sweet, garlicky and faster than the takeout run it replaces."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="sticky-chicken-rice-bowl", title="Sticky Chicken Rice Bowl - 54g Protein, 25 Minutes",
      cat="Dinner", board="30 Minute Protein Bowls", img="HealthyBiteHub-pin-sticky-chicken-rice-bowl.jpg",
      prep=10, cook=15, servings=2, protein=54, cal=590, carbs=58, fat=15,
      desc="Sticky chicken rice bowl with glossy honey-soy glaze, sesame and spring onions — 54g protein in 25 minutes, easy high-protein gym dinner.",
      hero="glossy sticky glazed chicken pieces over white rice in a bowl with sesame seeds and spring onions",
      main="chicken breast", base="jasmine rice",
      ingredients=["340g chicken breast, cut into bite-size pieces","2 cups cooked jasmine rice","3 tbsp low-sodium soy sauce","1 1/2 tbsp honey","1 tbsp rice vinegar","4 garlic cloves, minced","1 tsp grated fresh ginger","1 tsp cornflour (cornstarch) mixed with 2 tbsp water","1 tsp sesame oil","1 tsp olive oil","2 spring onions, sliced","1 tsp sesame seeds","Black pepper and chilli flakes, to serve"],
      steps=["Pat the chicken pieces dry with kitchen paper and season with black pepper. Dry chicken is the whole secret of a sticky chicken rice bowl that actually browns instead of steaming - this is the bowl showing up again and again in the high protein dinner and protein bowl searches on Pinterest right now, and this version lands at 54g protein in 25 minutes.",
             "Stir the soy sauce, honey, rice vinegar, garlic, ginger and sesame oil together in a small bowl. Taste it before it goes near the pan: salty first, sweet second, with a sharp vinegar edge at the end. That balance is what makes the glaze taste sticky and savoury instead of like dessert sauce poured over chicken.",
             "Heat the olive oil in a large non-stick pan over medium-high heat until it shimmers. Add the chicken in a single layer with space between the pieces and leave it completely alone for 3 minutes so a golden crust forms, then turn and cook 3 to 4 minutes more until cooked through with browned edges all over.",
             "Pour in the sauce and let it bubble hard for 60 seconds, then stir in the cornflour mixture. Keep tossing the chicken through the sauce for 1 to 2 minutes as it thickens into a glossy glaze that clings to every piece and leaves a clean trail when you drag the spoon across the pan - that trail means the sticky stage is exactly right.",
             "Spoon the warm jasmine rice into two bowls and pile the sticky chicken over the top, scraping every last spoonful of glaze from the pan over the rice. Finish with spring onions, sesame seeds and chilli flakes, and eat it while the glaze is still shining - 54g protein per bowl, sweet, salty and faster than ordering in."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Rice Cooker","electric rice cooker"),("Digital Kitchen Scale","digital kitchen food scale")]),
dict(slug="high-protein-taco-pasta", title="High Protein Taco Pasta - 56g Protein, 30 Minutes",
      cat="Dinner", board="Easy Recipes for Busy Gym Guys", img="HealthyBiteHub-pin-high-protein-taco-pasta.jpg",
      prep=10, cook=20, servings=2, protein=56, cal=680, carbs=64, fat=22,
      desc="High protein taco pasta with lean ground beef, black beans, cheddar and taco spices — 56g protein in 30 minutes, one-pan gym comfort food.",
      hero="penne pasta with seasoned ground beef, melted cheddar, tomato and black beans in a bowl",
      main="lean ground beef", base="penne pasta",
      ingredients=["300g lean ground beef (5% fat)","140g penne pasta (dry weight)","200g canned black beans, drained and rinsed","1 can (400g) chopped tomatoes","1 small onion, finely diced","1 red bell pepper, diced","2 garlic cloves, minced","2 tbsp taco seasoning","40g grated cheddar cheese","2 tbsp Greek yogurt, to serve","1 tsp olive oil","Fresh coriander or spring onions, chopped","Salt and black pepper"],
      steps=["Cook the penne in well-salted boiling water until just al dente, then drain and save a mug of the pasta water. High protein taco pasta is the comfort dish surfacing in the high protein dinner search on Pinterest right now - taco-seasoned beef folded through pasta - and this one-pan version packs 56g protein into a 30-minute bowl.",
             "While the pasta cooks, heat the olive oil in a large deep pan over medium-high heat and brown the ground beef hard for 5 to 6 minutes, breaking it into small crumbles and letting the edges catch and crisp. Those browned bits are where the taco flavour lives, so resist stirring constantly and let the meat actually fry.",
             "Add the onion and bell pepper and cook for 3 minutes until softened, then stir in the garlic and taco seasoning and fry for 60 seconds until the spices smell toasted and coat every crumble of beef. Blooming the seasoning in the beef fat like this is what separates real taco pasta from pasta with powder sprinkled on top.",
             "Pour in the chopped tomatoes and black beans, season with salt and pepper, and simmer for 5 minutes until the sauce thickens enough to coat a spoon. The beans quietly add protein, fibre and body, so the sauce clings to the penne instead of pooling at the bottom of the bowl.",
             "Fold the drained penne through the beef sauce with a splash of pasta water and toss for 1 minute until every tube is glossy. Scatter the cheddar over the top, cover for 1 minute to melt, then serve in two big bowls with a spoonful of Greek yogurt and coriander - 56g protein each, cheesy, smoky and properly filling."],
      products=[("Cast Iron Skillet","cast iron skillet"),("Digital Kitchen Scale","digital kitchen food scale"),("Glass Meal Prep Containers","glass meal prep containers with lids")]),
]

def total(r): return r["prep"] + r["cook"]

JS_CODE = """
(function(){
function calc(){
  var w=parseFloat(document.getElementById('calc-weight').value);
  var goal=document.getElementById('calc-goal').value;
  var out=document.getElementById('calc-result');
  if(!w||w<=0){out.innerHTML='<strong>&mdash; g/day</strong>Enter your weight to see your daily target.';return;}
  var factors={'muscle':1.9,'fit':1.6,'fat':2.0,'health':0.8};
  var target=Math.round(w*(factors[goal]||1.9));
  var p3=Math.round(target/3), p4=Math.round(target/4);
  out.innerHTML='<strong>'+target+' g/day</strong>3 meals: '+p3+' g each &middot; 4 meals: '+p4+' g each';
}
var btn=document.getElementById('calc-btn');
if(btn){btn.addEventListener('click',calc);calc();}
function setupList(list){
  var per=parseInt(list.getAttribute('data-per-page')||'4',10);
  var rows=Array.prototype.slice.call(list.querySelectorAll('.list-row'));
  var col=list.closest('.list-col');
  var nav=col?col.querySelector('.pagination'):null;
  var count=col?col.querySelector('.count'):null;
  var chips=col?col.querySelectorAll('.chip'):null;
  if(!nav||rows.length===0)return;
  var filter='all', pages=1, cur=1;
  function visibleRows(){
    return rows.filter(function(r){return filter==='all'||r.getAttribute('data-cat')===filter;});
  }
  function show(p){
    var vis=visibleRows();
    pages=Math.max(1,Math.ceil(vis.length/per));
    cur=Math.max(1,Math.min(pages,p));
    rows.forEach(function(r){r.style.display='none';});
    vis.forEach(function(r,i){r.style.display=(i>=(cur-1)*per&&i<cur*per)?'':'none';});
    if(count){
      var total=vis.length;
      var from=total===0?0:(cur-1)*per+1;
      var to=Math.min(cur*per,total);
      count.textContent='Showing '+from+'\u2013'+to+' of '+total+' recipes';
    }
    render();
  }
  function scrollToList(){
    window.scrollTo(0,list.getBoundingClientRect().top+window.scrollY-70);
  }
  function render(){
    nav.innerHTML='';
    var prev=document.createElement('button');prev.type='button';prev.className='pg-nav prev';prev.textContent='\u2190 Newer Posts';
    if(cur>1){prev.addEventListener('click',function(){show(cur-1);scrollToList();});}else{prev.style.visibility='hidden';}
    nav.appendChild(prev);
    var nums=document.createElement('div');nums.className='pg-nums';
    var ns=[];
    if(pages<=7){for(var i=1;i<=pages;i++)ns.push(i);}
    else{
      ns.push(1);
      if(cur>3)ns.push('...');
      for(var j=Math.max(2,cur-1);j<=Math.min(pages-1,cur+1);j++)ns.push(j);
      if(cur<pages-2)ns.push('...');
      ns.push(pages);
    }
    ns.forEach(function(n){
      if(n==='...'){var s=document.createElement('span');s.className='pg-ellipsis';s.textContent='...';nums.appendChild(s);}
      else{var b=document.createElement('button');b.type='button';b.textContent=String(n);if(n===cur)b.className='pg-active';b.addEventListener('click',function(){show(n);scrollToList();});nums.appendChild(b);}
    });
    nav.appendChild(nums);
    var next=document.createElement('button');next.type='button';next.className='pg-nav next';next.textContent='Older Posts \u2192';
    if(cur<pages){next.addEventListener('click',function(){show(cur+1);scrollToList();});}else{next.style.visibility='hidden';}
    nav.appendChild(next);
  }
  if(chips){Array.prototype.forEach.call(chips,function(ch){ch.addEventListener('click',function(){
    Array.prototype.forEach.call(chips,function(c){c.classList.remove('active');});
    ch.classList.add('active');
    filter=ch.getAttribute('data-filter');
    show(1);
  });});}
  show(1);
}
document.querySelectorAll('.recipe-list').forEach(setupList);
})();
"""

def sidebar(recipe=None):
    if recipe:
        shopping_card = f"""<div class="side-box">
<h2>Free Shopping List</h2>
<p><strong>{html.escape(recipe['title'])} Shopping List</strong> &mdash; only the ingredients for this recipe, 1 page, A4, with tick boxes. Serves {recipe['servings']} &middot; {recipe['protein']}g protein &middot; {total(recipe)} min.</p>
<a class="btn full" href="/assets/downloads/shopping-list-{recipe['slug']}.pdf" target="_blank" rel="noopener">Download free PDF</a>
<p class="fine">FREE &middot; 1 PAGE &middot; A4 &middot; no email needed</p>
</div>"""
    else:
        shopping_card = """<div class="side-box">
<h2>Free Shopping List</h2>
<p><strong>High-Protein Grocery Shopping List</strong> &mdash; 1 page, A4, with tick boxes. Print it and shop once for the whole week.</p>
<a class="btn full" href="/assets/downloads/high-protein-grocery-shopping-list.pdf" target="_blank" rel="noopener">Download free PDF</a>
<p class="fine">FREE &middot; 1 PAGE &middot; A4 &middot; no email needed</p>
</div>"""
    return f"""<aside class="sidebar">
<div class="side-box calc-box">
<h2>Protein Calculator</h2>
<p>How much protein do you need per day?</p>
<label>Your weight (kg) <input id="calc-weight" type="number" min="30" max="250" value="70" placeholder="e.g. 70"></label>
<label>Your goal <select id="calc-goal"><option value="muscle">Build muscle (1.9 g/kg)</option><option value="fit">Stay fit &amp; active (1.6 g/kg)</option><option value="fat">Lose fat, keep muscle (2.0 g/kg)</option><option value="health">General health (0.8 g/kg)</option></select></label>
<button class="btn full" id="calc-btn" type="button">Calculate protein</button>
<p class="calc-result" id="calc-result">Enter your weight to see your daily target.</p>
<p class="calc-note">Harvard&rsquo;s minimum is 0.8 g/kg per day. These targets are for people who train.</p>
</div>
{shopping_card}
<div class="side-box">
<h2>Useful links</h2>
<ul class="side-links">
<li><a href="/recipes/">All recipes</a></li>
<li><a href="/#shop">Meal plans &amp; shop</a></li>
<li><a href="https://www.pinterest.com/HealthyBiteHub______9468/" target="_blank" rel="noopener">Follow on Pinterest</a></li>
<li><a href="https://www.instagram.com/healthybitehub.recipes/" target="_blank" rel="noopener">Instagram @healthybitehub.recipes</a></li>
<li><a href="https://medium.com/@healthybitehubrecipes" target="_blank" rel="noopener">Medium @healthybitehubrecipes</a></li>
</ul>
</div>
</aside>"""

def meta_tag(r):
    cat = r['cat']
    if cat.lower().startswith(f"{total(r)} min"):
        return f"{cat} &middot; {r['protein']}g protein"
    return f"{cat} &middot; {total(r)} min &middot; {r['protein']}g protein"

def list_rows():
    # newest recipe first (RECIPES is appended chronologically in build.py)
    return "".join(f"""<article class="list-row" data-cat="{html.escape(r['cat'])}"><a class="list-thumb" href="/recipes/{r['slug']}/"><img src="/assets/images/thumb-{r['slug']}.jpg" width="480" height="270" alt="{html.escape(r['title'])} - {r['protein']}g protein" loading="lazy" decoding="async"></a><div><span class="cat-pill">{html.escape(r['cat'].upper())}</span><h2><a href="/recipes/{r['slug']}/">{html.escape(r['title'])}</a></h2><p class="byline"><b>HealthyBiteHub</b> - {r['protein']}g protein &middot; {total(r)} min</p><p class="desc">{html.escape(r['desc'])}</p><a class="readmore" href="/recipes/{r['slug']}/">READ MORE</a></div></article>""" for r in reversed(RECIPES))

CHIP_CATS = ["15 Min", "30 Min", "45 Min", "Breakfast", "Post-Workout", "Smoothies & Snacks", "20 Min", "Dinner"]
def chips_html():
    chips = "".join(f"""<button type="button" class="chip{' active' if c == 'all' else ''}" data-filter="{html.escape(c)}">{html.escape('All' if c == 'all' else c)}</button>""" for c in ["all"] + CHIP_CATS)
    return f"""<div class="chips">{chips}</div><p class="count">Showing 1&ndash;4 of {len(RECIPES)} recipes</p>"""

# clean 16:9 hero photo source per recipe (framed text-free photo when available,
# else the pin poster — cropped below the baked-in headline when the site is built)
HERO_SRC = {
 "15-minute-high-protein-chicken-bowl": "chicken-bowl-photo-framed.jpg",
 "30-minute-salmon-protein-bowl": "HealthyBiteHub-pin-30min-salmon-bowl.jpg",
 "45-minute-meal-prep-for-muscle-gain": "meal-prep-photo-framed.jpg",
 "15-minute-egg-breakfast": "HealthyBiteHub-pin-egg-breakfast.jpg",
 "post-workout-protein-meal": "postworkout-photo-framed.jpg",
 "protein-smoothie-and-snacks": "HealthyBiteHub-pin-protein-smoothie-snacks.jpg",
 "chicken-bowl-variation-sweet-potato-avocado": "HealthyBiteHub-pin-chicken-bowl-variation.jpg",
 "vegetarian-protein-bowl": "veggie-bowl-photo-framed.jpg",
 "budget-gym-food": "HealthyBiteHub-pin-budget-gym-food.jpg",
 "high-protein-overnight-oats-with-chia": "overnight-oats-photo-framed.jpg",
 "marry-me-chicken-with-white-beans": "HealthyBiteHub-pin-marry-me-chicken.jpg",
 "whipped-cottage-cheese-sweet-potato-protein-bowl": "cottage-cheese-bowl-photo-framed.jpg",
 "smash-burger-tacos-high-protein": "smash-burger-tacos-photo-framed.jpg",
 "hot-honey-salmon-rice-bowl": "hot-honey-salmon-photo-framed.jpg",
 "cottage-cheese-alfredo-pasta-with-chicken": "cottage-cheese-alfredo-photo-framed.jpg",
 "greek-yogurt-butter-chicken": "greek-yogurt-butter-chicken-photo-framed.jpg",
 "high-protein-chicken-ramen": "protein-chicken-ramen-photo-framed.jpg",
 "high-protein-taco-salad-bowl": "taco-salad-bowl-photo-framed.jpg",
 "miso-salmon-rice-bowl": "miso-salmon-bowl-photo-framed.jpg",
 "teriyaki-chicken-rice-bowl": "teriyaki-chicken-bowl-photo-framed.jpg",
 "high-protein-breakfast-burrito": "breakfast-burrito-photo-framed.jpg",
 "korean-ground-beef-rice-bowl": "korean-photo-day10-framed.jpg",
 "sesame-chicken-rice-bowl": "sesame-photo-day10-framed.jpg",
 "chipotle-chicken-rice-bowl": "chipotle-photo-day11-framed.jpg",
 "cottage-cheese-pancakes-high-protein": "pancakes-photo-day11-framed.jpg",
 "chicken-gyros-bowl-high-protein": "gyros-photo-day12-framed.jpg",
 "creamy-spicy-chicken-pasta-high-protein": "spicy-pasta-photo-day12-framed.jpg",
 "hot-honey-ground-turkey-bowl": "turkey-photo-day13-framed.jpg",
 "cottage-cheese-egg-muffins-high-protein": "muffins-photo-day13-framed.jpg",
 "buffalo-chicken-rice-bowl": "buffalo-photo-day14-framed.jpg",
 "garlic-butter-shrimp-bowl": "shrimp-photo-day14-framed.jpg",
 "creamy-tuscan-chicken-orzo": "tuscan-photo-day15-framed.jpg",
 "high-protein-big-mac-bowl": "bigmac-photo-day15-framed.jpg",
 "bang-bang-chicken-bowl": "bangbang-photo-day16-framed.jpg",
 "breakfast-egg-sandwich-high-protein": "eggsandwich-photo-day16-framed.jpg",
 "street-corn-chicken-bowl": "streetcorn-photo-day17-framed.jpg",
 "high-protein-chicken-enchiladas": "enchiladas-photo-day17-framed.jpg",
 "thai-peanut-chicken-bowl": "thai-photo-day18-framed.jpg",
 "high-protein-pasta-salad": "pastasalad-photo-day18-framed.jpg",
 "chicken-burrito-bowl-high-protein": "burrito-photo-day19-framed.jpg",
 "ground-turkey-sweet-potato-skillet": "turkeyskillet-photo-day19-framed.jpg",
 "ground-beef-taco-bowl-high-protein": "taco-photo-day20-framed.jpg",
 "buffalo-chicken-mac-and-cheese": "buffalomac-photo-day20-framed.jpg",
 "sheet-pan-chicken-fajitas": "fajitas-photo-day21-framed.jpg",
 "garlic-butter-chicken-bites-bowl": "garlicchicken-photo-day21-framed.jpg",
 "mediterranean-chicken-rice-bowl": "mediterranean-photo-day22-framed.jpg",
 "creamy-cajun-chicken-pasta": "cajun-photo-day23-framed.jpg",
 "honey-garlic-chicken-bowl": "honeygarlic-photo-day23-framed.jpg",
 "leftover-turkey-fried-rice": "turkeyrice-photo-day22-framed.jpg",
 "coconut-chicken-rice-bowl": "coconut-photo-day24-framed.jpg",
 "garlic-parmesan-chicken-pasta": "garlicparm-photo-day24-framed.jpg",
 "chicken-shawarma-bowl": "shawarma-photo-day25-framed.jpg",
 "egg-roll-in-a-bowl": "eggroll-photo-day25-framed.jpg",
 "crispy-chicken-sweet-potato-bowl": "crispy-photo-day26-framed.jpg",
 "steak-fajita-rice-bowl": "steak-photo-day26-framed.jpg",
 "marry-me-salmon": "salmon-photo-day27-framed.jpg",
 "ground-turkey-teriyaki-bowl": "turkey-photo-day27-framed.jpg",
 "greek-yogurt-protein-bowl": "yogurt-photo-day28-framed.jpg",
 "white-chicken-chili": "chili-photo-day28-framed.jpg",
 "high-protein-breakfast-casserole": "casserole-photo-day29-framed.jpg",
 "honey-garlic-beef-broccoli": "beef-photo-day29-framed.jpg",
 "sticky-chicken-rice-bowl": "sticky-photo-day30-framed.jpg",
 "high-protein-taco-pasta": "taco-photo-day30-framed.jpg",
}

# per-recipe food-region overrides (y0, y1 as fractions of height): older pins frame
# the dish higher/lower than the locked template, so one fraction does not fit all.
# Measured from the sources: chicken-variation bowl starts ~26% (headline ends ~18%),
# budget bowl ~23% with the brand line at ~92%, egg brand pill starts ~93.7%,
# overnight-oats jar starts ~34% in its framed photo.
HERO_CROP = {
 "chicken-bowl-variation-sweet-potato-avocado": (0.20, 0.90),
 "budget-gym-food": (0.205, 0.90),
 "15-minute-egg-breakfast": (0.40, 0.92),
 "high-protein-overnight-oats-with-chia": (0.30, 0.90),
 "ground-beef-taco-bowl-high-protein": (0.0, 1.0),
 "buffalo-chicken-mac-and-cheese": (0.0, 1.0),
 "sheet-pan-chicken-fajitas": (0.0, 1.0),
 "garlic-butter-chicken-bites-bowl": (0.0, 1.0),
 "mediterranean-chicken-rice-bowl": (0.0, 1.0),
 "creamy-cajun-chicken-pasta": (0.0, 1.0),
 "honey-garlic-chicken-bowl": (0.0, 1.0),
 "leftover-turkey-fried-rice": (0.0, 1.0),
 "coconut-chicken-rice-bowl": (0.0, 1.0),
 "garlic-parmesan-chicken-pasta": (0.0, 1.0),
 "chicken-shawarma-bowl": (0.0, 1.0),
 "egg-roll-in-a-bowl": (0.0, 1.0),
 "crispy-chicken-sweet-potato-bowl": (0.0, 1.0),
 "steak-fajita-rice-bowl": (0.0, 1.0),
 "marry-me-salmon": (0.0, 1.0),
 "ground-turkey-teriyaki-bowl": (0.0, 1.0),
 "greek-yogurt-protein-bowl": (0.0, 1.0),
 "white-chicken-chili": (0.0, 1.0),
 "high-protein-breakfast-casserole": (0.0, 1.0),
 "honey-garlic-beef-broccoli": (0.0, 1.0),
 "sticky-chicken-rice-bowl": (0.0, 1.0),
 "high-protein-taco-pasta": (0.0, 1.0),
}

# recipe publish dates (from git history) for schema datePublished + sitemap lastmod.
# New recipes: add slug -> date here; missing slugs fall back to the build date.
PUBLISHED = {
 "15-minute-high-protein-chicken-bowl": "2026-12-04", "30-minute-salmon-protein-bowl": "2026-12-04",
 "45-minute-meal-prep-for-muscle-gain": "2026-12-04", "15-minute-egg-breakfast": "2026-12-04",
 "post-workout-protein-meal": "2026-12-04", "protein-smoothie-and-snacks": "2026-12-04",
 "chicken-bowl-variation-sweet-potato-avocado": "2026-12-04", "vegetarian-protein-bowl": "2026-12-04",
 "budget-gym-food": "2026-12-04", "high-protein-overnight-oats-with-chia": "2026-12-07",
 "marry-me-chicken-with-white-beans": "2026-12-07",
 "whipped-cottage-cheese-sweet-potato-protein-bowl": "2026-12-08",
 "smash-burger-tacos-high-protein": "2026-12-08", "hot-honey-salmon-rice-bowl": "2026-12-09",
 "cottage-cheese-alfredo-pasta-with-chicken": "2026-12-09", "greek-yogurt-butter-chicken": "2026-12-10", "high-protein-chicken-ramen": "2026-12-10", "high-protein-taco-salad-bowl": "2026-12-11", "miso-salmon-rice-bowl": "2026-12-11", "teriyaki-chicken-rice-bowl": "2026-12-12", "high-protein-breakfast-burrito": "2026-12-12", "korean-ground-beef-rice-bowl": "2026-12-13", "sesame-chicken-rice-bowl": "2026-12-13", "chipotle-chicken-rice-bowl": "2026-12-14", "cottage-cheese-pancakes-high-protein": "2026-12-14", "chicken-gyros-bowl-high-protein": "2026-12-15", "creamy-spicy-chicken-pasta-high-protein": "2026-12-15", "hot-honey-ground-turkey-bowl": "2026-12-16", "cottage-cheese-egg-muffins-high-protein": "2026-12-16", "buffalo-chicken-rice-bowl": "2026-12-17", "garlic-butter-shrimp-bowl": "2026-12-17", "creamy-tuscan-chicken-orzo": "2026-12-18", "high-protein-big-mac-bowl": "2026-12-18",
 "bang-bang-chicken-bowl": "2026-12-19",
 "breakfast-egg-sandwich-high-protein": "2026-12-19",
 "street-corn-chicken-bowl": "2026-12-20",
 "high-protein-chicken-enchiladas": "2026-12-20",
 "thai-peanut-chicken-bowl": "2026-12-21",
 "high-protein-pasta-salad": "2026-12-21",
 "chicken-burrito-bowl-high-protein": "2026-12-22",
 "ground-turkey-sweet-potato-skillet": "2026-12-22",
 "ground-beef-taco-bowl-high-protein": "2026-12-23",
 "buffalo-chicken-mac-and-cheese": "2026-12-23",
 "sheet-pan-chicken-fajitas": "2026-12-24",
 "garlic-butter-chicken-bites-bowl": "2026-12-24",
 "mediterranean-chicken-rice-bowl": "2026-12-25",
 "creamy-cajun-chicken-pasta": "2026-12-26",
 "honey-garlic-chicken-bowl": "2026-12-26",
 "leftover-turkey-fried-rice": "2026-12-25",
 "coconut-chicken-rice-bowl": "2026-12-27",
 "garlic-parmesan-chicken-pasta": "2026-12-27",
 "chicken-shawarma-bowl": "2026-12-28",
 "egg-roll-in-a-bowl": "2026-12-28",
 "crispy-chicken-sweet-potato-bowl": "2026-12-29",
 "steak-fajita-rice-bowl": "2026-12-29",
 "marry-me-salmon": "2026-12-30",
 "ground-turkey-teriyaki-bowl": "2026-12-30",
 "greek-yogurt-protein-bowl": "2026-12-31",
 "white-chicken-chili": "2026-12-31",
 "high-protein-breakfast-casserole": "2027-01-01",
 "honey-garlic-beef-broccoli": "2027-01-01",
 "sticky-chicken-rice-bowl": "2027-01-02",
 "high-protein-taco-pasta": "2027-01-02",
}
def pub_date(r): return r.get("date") or PUBLISHED.get(r["slug"]) or date.today().isoformat()
SITE_UPDATED = "2026-12-14"  # last site-wide SEO/content update; bump only on a real change
# per-page real content updates after SITE_UPDATED (unique-text batches, title fixes):
# add slug -> date when that page really changes, so lastmod/dateModified stay honest
PAGE_UPDATED = {
 "45-minute-meal-prep-for-muscle-gain": "2026-12-17", "15-minute-egg-breakfast": "2026-12-17",
 "post-workout-protein-meal": "2026-12-17", "protein-smoothie-and-snacks": "2027-01-01",
 "chicken-bowl-variation-sweet-potato-avocado": "2027-01-01",
 "marry-me-chicken-with-white-beans": "2026-12-20",
 "vegetarian-protein-bowl": "2027-01-01", "budget-gym-food": "2027-01-01",
 "high-protein-overnight-oats-with-chia": "2027-01-01",
 "whipped-cottage-cheese-sweet-potato-protein-bowl": "2026-12-20",
 "smash-burger-tacos-high-protein": "2026-12-23",
 "cottage-cheese-alfredo-pasta-with-chicken": "2026-12-23",
 "greek-yogurt-butter-chicken": "2026-12-23",
 "high-protein-taco-salad-bowl": "2026-12-23",
 "miso-salmon-rice-bowl": "2026-12-23",
 "teriyaki-chicken-rice-bowl": "2026-12-26",
 "high-protein-breakfast-burrito": "2026-12-26",
 "korean-ground-beef-rice-bowl": "2026-12-26",
 "sesame-chicken-rice-bowl": "2026-12-26",
 "chipotle-chicken-rice-bowl": "2026-12-26",
 "15-minute-high-protein-chicken-bowl": "2026-12-29",
 "30-minute-salmon-protein-bowl": "2026-12-29",
 "45-minute-meal-prep-for-muscle-gain": "2026-12-29",
 "15-minute-egg-breakfast": "2026-12-29",
 "post-workout-protein-meal": "2026-12-29",
}
def mod_date(r): return max(pub_date(r), SITE_UPDATED, PAGE_UPDATED.get(r["slug"], ""))

# one real, distinct description per Amazon tool (no generic repeated sentence)
PROD_DESC = {
 "Glass Meal Prep Containers": "Airtight glass boxes that go from fridge to microwave without staining — the same boxes this recipe is portioned into.",
 "Non-Stick Frying Pan": "A 28 cm pan that sears chicken evenly without sticking, so you get a golden crust instead of a torn one.",
 "Large Non-Stick Pan": "A wide pan that fits a full batch of chicken and broccoli at once, so nothing has to cook in two rounds.",
 "Digital Kitchen Scale": "Weighs chicken and rice in grams, so the protein number in this recipe is real and not a guess.",
 "Cast Iron Skillet": "Holds high heat for a proper sear and browns food evenly — the pan this recipe was written for.",
 "Baking Sheet Tray": "A heavy tray that roasts sweet potato evenly at 200°C without warping in the oven.",
 "Fish Spatula": "Thin and flexible, so it slides under a salmon fillet without breaking the skin or the fish.",
 "Rice Cooker": "Set it once and the rice is ready when the chicken is — no watching the pot and no burnt bottom.",
 "Egg Cooker": "Steams eggs to jammy or firm yolks on a timer, so breakfast turns out the same every morning.",
 "Meal Prep Bowls": "Deep ceramic bowls that hold a full portion without spilling — the bowl this recipe is built in.",
 "Blender for Shakes": "Blends a thick post-workout shake in 30 seconds, oats and all, with no lumps left behind.",
 "Personal Blender": "A single-serve blender that turns frozen banana, oats and protein powder into a smooth shake.",
 "Whey Protein Powder": "One scoop adds about 24g of protein — the easiest way to push this recipe past 45g.",
 "Glass Straws Set": "Reusable glass straws, wide enough for thick oat smoothies and easy to clean after.",
 "Air Fryer": "Crisps tofu and sweet potato wedges with a spoon of oil instead of a pan full of it.",
 "Tofu Press": "Presses the water out of tofu in minutes, which is what makes it go crispy instead of soggy.",
}

def article_features(r):
    return f"""<div class="takeaways" id="takeaways"><h2>Key takeaways</h2><ul>
<li><strong>{r['protein']}g protein</strong> per serving, ready in <strong>{total(r)} minutes</strong>.</li>
<li>Built on {r['main']} with {r['base']} &mdash; normal supermarket ingredients, nothing fancy.</li>
<li>Meal-prep friendly: the cooked components keep 3&ndash;4 days in the fridge.</li>
<li>About {r['cal']} calories per serving, with {r['carbs']}g carbs and {r['fat']}g fat.</li>
</ul></div>
<div class="toc"><h2 id="in-this-article">In this article</h2><ul>
<li><a href="#takeaways">Key takeaways</a></li>
<li><a href="#why">Why this recipe works for gym guys</a></li>
<li><a href="#ingredients">Ingredients</a></li>
<li><a href="#steps">Step-by-step instructions</a></li>
<li><a href="#tools">Tools that make this easier</a></li>
<li><a href="#tips">Tips for the best result</a></li>
<li><a href="#storage">Storage and meal prep</a></li>
<li><a href="#nutrition">Nutrition summary</a></li>
<li><a href="#serve">How to serve and make it your own</a></li>
<li><a href="#faq">Frequently asked questions</a></li>
<li><a href="#bottom-line">Bottom line</a></li>
<li><a href="#sources">Sources</a></li>
</ul></div>"""

# UNIQUE FAQ (user approved 2026-12-26): dish-specific FAQ per recipe, added
# 5 per audit run. Slug not in dict falls back to the shared pattern below.
# Progress: ~/workspace/seo/unique-content-progress.md (FAQ section).
UNIQUE_FAQS = {
 "15-minute-high-protein-chicken-bowl": [
  ("How much protein is in the 15 Minute High Protein Chicken Bowl?",
   "52g per bowl, from 200g of chicken breast plus a boiled egg. That is more than most guys get from a full lunch, and it comes with only 540 calories, so it fits a muscle-gain day and a fat-loss day alike."),
  ("Can I really make this chicken bowl in 15 minutes?",
   "Yes, if the quinoa is already cooked. The chicken needs 5 minutes of prep and about 10 minutes in the pan, and everything else is assembly. No cooked quinoa? Microwave a pouch while the chicken sears, or swap in leftover rice from yesterday."),
  ("Is quinoa better than rice in this bowl?",
   "Quinoa adds a little extra protein and fibre and has a nutty bite that suits the lemon and paprika. Rice works perfectly well too &mdash; the protein number barely moves, because the chicken and egg do the heavy lifting."),
  ("Can I meal prep the 15 minute chicken bowl?",
   "Yes. Cook the chicken and quinoa in a batch and keep them together for up to 3 days; keep the egg unpeeled and the spinach, tomatoes and avocado separate. Cut the avocado fresh when you eat, because it browns in the fridge."),
  ("How do I stop the chicken in this bowl going dry?",
   "Three things: pat it dry before seasoning, use a properly hot pan so it browns in 4 to 5 minutes a side instead of steaming, and rest it 2 minutes before slicing against the grain. Dry chicken is almost always overcooked chicken."),
  ("What can I swap for the avocado in this chicken bowl?",
   "A spoon of Greek yogurt with lemon gives you the same creamy contrast with extra protein, and hummus works if you want something thicker. You lose the healthy fats, so add a drizzle of olive oil if calories are not a worry."),
  ("Is this chicken bowl good after a workout?",
   "It is built for it: 52g of fast, complete protein from chicken and egg, 38g of carbs from the quinoa to refill energy, and it is on the table 15 minutes after you walk in. Eat it within an hour or two of training."),
  ("Can I freeze this chicken bowl?",
   "Freeze the cooked chicken and quinoa portions for up to 2 months, but not the spinach, tomatoes, avocado or egg &mdash; they come back watery and sad. Thaw overnight, reheat with a spoon of water, and rebuild with fresh toppings."),
 ],
 "30-minute-salmon-protein-bowl": [
  ("How much protein is in the 30 Minute Salmon Protein Bowl?",
   "46g per bowl. The 180g salmon fillet provides most of it, and the pumpkin seeds on top add a few extra grams along with crunch. At 610 calories it is a filling main meal, not a light lunch."),
  ("How do I get crispy salmon skin every time?",
   "Pat the fillet very dry, put it skin-side down in a cold non-stick pan, then turn the heat to medium and press gently for 10 seconds. Cook it mostly on the skin side for 6 to 7 minutes and flip for just 30 seconds. Wet skin or a ripping-hot pan is what ruins it."),
  ("Can I use frozen salmon for this bowl?",
   "Yes. Thaw it overnight in the fridge, then pat it extra dry &mdash; frozen fillets release more water, and water is the enemy of crispy skin. The cooking time stays the same once the fish is fully thawed."),
  ("Is the sweet potato in this salmon bowl a good carb?",
   "Yes. One medium sweet potato gives you about 42g of carbs in this bowl, plus fibre and potassium, and it roasts in the same 30 minutes the salmon needs. It is slower, steadier energy than white rice, which suits an evening meal."),
  ("Why does the kale in this salmon bowl need massaging?",
   "Raw kale is tough and bitter. Thirty seconds of massaging with olive oil, lemon juice and salt breaks the leaves down until they turn dark and soft, and the lemon cuts the bitterness. Skip it and the bowl eats like a chore."),
  ("Can I meal prep the salmon bowl ahead?",
   "For up to 2 days, yes &mdash; store the salmon and sweet potato together and keep the kale and pumpkin seeds separate. Be honest with yourself though: the skin will not stay crispy, so this bowl is at its best cooked fresh."),
  ("What can I use instead of kale in the salmon bowl?",
   "Baby spinach needs no massaging and wilts nicely under the warm sweet potato. Rocket (arugula) gives a peppery bite. Either swap keeps the protein and timing exactly the same."),
  ("Is this salmon bowl good for fat loss?",
   "It can be. Keep the salmon and kale as written and use half a sweet potato instead of a whole one; you keep 46g of protein and the healthy fats that keep you full, and drop roughly 100 calories."),
 ],
 "45-minute-meal-prep-for-muscle-gain": [
  ("How much protein is in each meal prep box?",
   "48g per box, from 200g of chicken breast and one boiled egg in every portion. Four boxes from one 45-minute session means four lunches or dinners where the protein target is already handled."),
  ("How long do the meal prep boxes keep in the fridge?",
   "Up to 4 days, sealed and refrigerated. Cool everything fully before closing the lids &mdash; sealing warm food traps condensation and makes the rice soggy. Eat one box a day and the batch is finished inside the safe window."),
  ("Can I freeze the 45 minute meal prep boxes?",
   "Freeze the chicken and rice portions for up to 2 months, but leave out the egg and broccoli: boiled egg white goes rubbery and broccoli turns mushy after thawing. Add a fresh egg and some frozen veg when you reheat."),
  ("Why is there an egg in every meal prep box?",
   "One egg adds about 6g of protein and makes the box feel like a complete meal instead of plain chicken and rice. Boil them a full 9 minutes so the yolks stay firm and slice cleanly over four days."),
  ("How do I stop meal prep chicken tasting boring by Wednesday?",
   "The lemon wedge and chilli flakes in each box are there for exactly that &mdash; acid and heat added fresh at eating time wake the whole box up. Rotating a sauce (hot sauce one day, yogurt and lime the next) changes the meal without changing the prep."),
  ("What if I do not have a rice cooker for this meal prep?",
   "A pot with a tight lid works fine: rinse the rice, use 1 part rice to 1.5 parts water, simmer on the lowest heat for 12 minutes, then leave it covered off the heat for 10 minutes to steam. Start it first and it is done while you cook the chicken."),
  ("Can I swap the broccoli in this meal prep for another vegetable?",
   "Yes. Green beans, carrots or frozen peas all survive 4 days in the fridge and reheat well. Char them briefly like the broccoli so they keep some bite instead of steaming soft."),
  ("Is this meal prep good for fat loss too?",
   "Yes. Keep the chicken and egg, and pack a smaller scoop of rice per box. You keep the 48g of protein that protects muscle while cutting the calories that decide fat loss."),
 ],
 "15-minute-egg-breakfast": [
  ("How much protein is in the 15 Minute Egg Breakfast?",
   "32g, from two eggs plus 100g of cooked chicken breast. That is a proper gym breakfast &mdash; far more than toast or cereal &mdash; in only 430 calories and 15 minutes."),
  ("How long should I boil the eggs for this breakfast?",
   "Six and a half minutes in boiling water, then straight into cold water to stop the cooking. If you prefer firm yolks for meal prep, go to 9 minutes. The yolk is the sauce in this bowl, so jammy is worth it."),
  ("Can I make this egg breakfast without leftover chicken?",
   "Yes. Swap the chicken for 100g of Greek yogurt on the side, a small tin of tuna, or two extra eggs. Each swap keeps you close to the 32g protein mark; plain eggs alone would leave you short."),
  ("Is this egg breakfast good before an early workout?",
   "It works well 60 to 90 minutes before training: solid protein, only 12g of carbs, and nothing heavy sitting in your stomach. If you train within 30 minutes of waking, eat half before and half after."),
  ("Can I meal prep this egg breakfast?",
   "Prep the parts, not the bowl. Boiled eggs, cooked chicken and washed spinach and tomatoes keep separately for up to 3 days; assemble in the morning and cut the avocado fresh so it does not brown."),
  ("What can I use instead of avocado at breakfast?",
   "A spoon of hummus or Greek yogurt with lemon gives the same creamy contrast. You will lose some healthy fats, so the seeds on top become more important for keeping you full until lunch."),
  ("Why are there oats in this egg breakfast?",
   "Just 2 tablespoons &mdash; enough slow carbs and fibre to stop the bowl feeling like a snack, without turning breakfast into porridge. Cooked leftover grains work the same way if you have them."),
  ("Is the 15 minute egg breakfast good for fat loss?",
   "Yes. At 430 calories with 32g of protein and healthy fats from the avocado and yolks, it keeps most guys full for 3 to 4 hours, which is what actually protects a calorie deficit."),
 ],
 "post-workout-protein-meal": [
  ("How much protein is in the Post-Workout Protein Meal?",
   "45g in the bowl itself &mdash; 200g of chicken breast plus a boiled egg &mdash; and the chocolate shake alongside adds roughly another 24g from the protein powder and milk. Together they cover the post-training window properly."),
  ("How soon after training should I eat this post-workout meal?",
   "Within an hour or so is ideal, but do not panic about a magic 30-minute window. What matters most is hitting your total protein for the day; this meal simply makes the biggest chunk of it easy."),
  ("Do I need the protein shake as well as the post-workout bowl?",
   "No. The bowl alone gives you 45g of protein, which is plenty for one meal. The shake is there for guys who struggle to eat enough overall &mdash; it adds calories and protein without another plate of food."),
  ("Why microwave the sweet potato in this post-workout meal?",
   "Speed. A whole sweet potato microwaves soft in 6 to 8 minutes; roasting takes 35 to 40. After training you are tired and hungry, and the faster option is the one that actually gets cooked."),
  ("Can I swap the chicken in this post-workout meal?",
   "Turkey breast, lean beef or a salmon fillet all work with the same rice, broccoli and sweet potato base. Keep the portion around 200g and the protein number stays close to 45g."),
  ("Can I meal prep the post-workout meal?",
   "Yes &mdash; cook double chicken and rice and the bowl keeps 3 days in the fridge, broccoli included. Keep the egg unpeeled until you eat, and always blend the shake fresh, because it separates and turns chalky in storage."),
  ("Is this post-workout meal good for fat loss?",
   "Yes, with two tweaks: skip the shake and halve the rice. The chicken, egg, broccoli and sweet potato still give you 45g of protein and a full plate, at far fewer calories."),
  ("Can I eat this post-workout meal late in the evening?",
   "This meal suits late training well: it is ready in 30 minutes, easy to digest, and the carbs from rice and sweet potato help you sleep and refill energy for tomorrow. Just keep the chilli and heavy sauces light if they keep you awake."),
 ],
 "protein-smoothie-and-snacks": [
  ("How much protein is in this banana protein smoothie?",
   "35g in one glass, mostly from the scoop of protein powder and the 250ml of milk, with smaller amounts from the peanut butter, oats and almonds. At 480 calories it is a filling snack or a light breakfast, not just a drink."),
  ("Why is my protein smoothie gritty from the oats?",
   "It was not blended long enough. Blend the banana, oats, peanut butter and powder for a full 45 to 60 seconds before the ice goes in, then 15 seconds more. Put the milk in first so the powder does not stick to the base of the blender."),
  ("Can I make this smoothie without protein powder?",
   "Yes, but the protein will drop. Swap the powder for 200g of Greek yogurt and keep the milk, banana, oats and peanut butter; it will taste more like a yogurt drink and be thicker, so add a splash of extra milk if your blender struggles."),
  ("Is this banana smoothie good after a workout?",
   "Yes. The 35g of protein covers the post-training target for most guys, and the banana and oats give you 42g of carbs to refill energy. It is also useful between meals on days when lunch was small and dinner is still hours away."),
  ("Can I make this protein smoothie the night before?",
   "It is much better fresh. Oat smoothies thicken as they sit and the banana darkens, so if you must make it ahead, keep it sealed in the fridge for up to 4 hours only and shake or re-blend it with a splash of milk before drinking."),
  ("Can I use a frozen banana in this smoothie?",
   "Yes, and it makes the smoothie thicker and colder, so you may need less ice. Freeze a ripe banana in chunks, blend it straight from frozen, and add the milk first so the blades can catch. A ripe banana is also sweet enough to skip the honey."),
  ("How do I make this smoothie lower in calories for fat loss?",
   "Keep the protein powder and banana, use half the peanut butter, and skip the honey and almond topping. You keep most of the 35g of protein and the filling oats, while cutting the easiest calories to lose without making the drink thin."),
  ("What can I use instead of milk in this protein smoothie?",
   "A Greek yogurt drink works and keeps it creamy, or use a plant milk you like. Check the label if protein matters to you, because many plant milks have far less protein than dairy milk, and the total will no longer be 35g."),
 ],
 "chicken-bowl-variation-sweet-potato-avocado": [
  ("How much protein is in this chicken sweet potato avocado bowl?",
   "50g per bowl, almost all of it from the 200g of chicken breast, with a little extra from the Greek yogurt sauce. At 590 calories and 40g of carbs from the sweet potato, it is a full main meal."),
  ("Can I really make this chicken bowl in 30 minutes?",
   "Yes. The sweet potato wedges roast for 18 to 20 minutes at 200°C (400°F) while the chicken sears for 5 to 6 minutes a side, and the yogurt-lime sauce takes about 20 seconds. Nothing waits on anything else."),
  ("How do I stop the sweet potato wedges going soft in this bowl?",
   "Cut them as wedges rather than thin fries, give them space on the tray so they roast instead of steaming, and do not cover them while they rest. If you meal prep, reheat the wedges in a hot oven or air fryer to bring the edges back."),
  ("Can I meal prep this chicken avocado bowl?",
   "Prep the chicken and sweet potato together for up to 3 days, but keep the mixed greens, avocado and yogurt sauce in a separate box. Cut the avocado on the day you eat, because it browns in storage, and add the cold toppings after reheating."),
  ("What can I swap for avocado in this chicken bowl?",
   "Extra Greek yogurt sauce with lime gives the same creamy contrast and adds protein, or use a spoon of hummus for a thicker topping. You lose the healthy fats from the avocado, so the bowl will be a little less filling."),
  ("Is this sweet potato chicken bowl good for muscle gain?",
   "Yes. 50g of protein, 40g of carbs and 590 calories is exactly the shape of a muscle-gain lunch or dinner. If you need more food, add a second half avocado or a bigger sweet potato rather than a second chicken breast."),
  ("How do I make the yogurt sauce for this avocado bowl less bland?",
   "Stir 1 tablespoon of Greek yogurt with 1 teaspoon of lime juice, a pinch of salt and the optional hot sauce, then taste it before it goes on the bowl. Spoon it over the chicken rather than the whole bowl so the greens stay crisp."),
  ("Can I freeze this chicken sweet potato bowl?",
   "Freeze the cooked chicken and sweet potato portions, but not the greens, avocado or yogurt sauce &mdash; they come back watery and split. Thaw overnight, reheat the chicken and wedges, then rebuild with fresh greens, avocado and sauce."),
 ],
 "vegetarian-protein-bowl": [
  ("How much protein is in this vegetarian tofu bowl?",
   "38g per bowl, from 150g of firm tofu plus a cup of chickpeas, with quinoa and tahini adding smaller amounts. No single ingredient does it alone &mdash; the tofu, chickpeas and quinoa together are what make a meat-free bowl hit a gym target."),
  ("How do I make the tofu crispy in this vegetarian bowl?",
   "Press it between paper towels for 5 minutes first, then toss the cubes with oil, paprika, turmeric and soy sauce and roast or air-fry at 200°C (400°F) for 15 to 18 minutes with the chickpeas. Wet tofu steams; pressed tofu crisps."),
  ("Can I make this vegetarian bowl without tofu?",
   "Yes. Use extra chickpeas and add 100g of Greek yogurt or cottage cheese on the side if you eat dairy, or add a cup of cooked lentils. Without a tofu-sized protein portion the bowl will fall well short of 38g, so do not just leave it out."),
  ("Is this vegetarian protein bowl good for muscle gain?",
   "Yes, as one of the day's main meals: 38g of protein, 52g of carbs from the quinoa and chickpeas, and 560 calories. Guys bulking hard can add a second spoon of tahini or a bigger scoop of quinoa for easy extra calories."),
  ("Can I meal prep this tofu chickpea bowl?",
   "Yes, for up to 3 days. Keep the roasted tofu, chickpeas and quinoa together, with the tahini sauce and broccoli in separate boxes. Reheat the tofu and chickpeas in an air fryer or hot oven to bring the edges back; a microwave works but softens them."),
  ("Why is the tahini sauce in this vegetarian bowl so thick?",
   "Tahini seizes when lemon juice first hits it. Whisk 1 tablespoon of tahini with 1 teaspoon of lemon juice and 2 tablespoons of warm water until it turns pourable, and loosen stored sauce with a teaspoon of warm water and lemon before serving."),
  ("What can I swap for quinoa in this vegetarian bowl?",
   "Rice or couscous work with the same tofu, chickpeas and broccoli, and the cooking time barely changes. Quinoa adds a little extra protein and fibre, so if you swap it out, keep the chickpea portion full to stay close to 38g."),
  ("Is this vegetarian bowl good for fat loss?",
   "It can be. Keep the tofu, chickpeas and broccoli as written and use a smaller scoop of quinoa and half the tahini sauce. You keep most of the 38g of protein and the fibre that keeps you full, at fewer than the original 560 calories."),
 ],
 "budget-gym-food": [
  ("How much protein is in this budget gym food?",
   "42g per serving, and the recipe makes 2 servings from 300g of chicken, a 400g can of beans, 3 eggs and rice. The beans and eggs are why it stays cheap without dropping the protein number."),
  ("Why is this budget food cheaper than a plain chicken bowl?",
   "Because beans, eggs and rice carry part of the protein and most of the filling volume, so you need less chicken per portion. Onion, garlic, paprika and cumin do the flavour work, and frozen peas can go in if you already have them."),
  ("Can I use chicken thigh instead of breast in this budget food?",
   "Yes &mdash; the recipe allows chicken breast or thigh. Thigh is usually cheaper and stays juicier when reheated, which suits a budget meal prep. Sear it 6 to 7 minutes a side with the paprika and cumin, rest it, then shred or slice it."),
  ("Can I meal prep this budget gym food for the week?",
   "Portion the 2 servings into boxes, cool the rice quickly and refrigerate for up to 3 days. Reheat until steaming hot all the way through, with a spoon of water over the rice so it softens instead of drying at the edges."),
  ("Can I freeze this budget rice and beans food?",
   "The chicken, rice and beans freeze well for up to 2 months, but the scrambled egg turns rubbery after freezing. For freezer portions, leave the egg out and add a fresh egg or some frozen peas when you reheat."),
  ("What beans work best in this budget gym food?",
   "Kidney beans or black beans, drained from a 400g can, are what the recipe is built on. Chickpeas also work and keep their shape well, but rinse canned beans either way so the pan sauce does not taste tinny."),
  ("How do I stop this budget food tasting plain?",
   "Brown the chicken properly instead of steaming it, soften the onion and garlic in the same pan so they pick up the chicken flavour, and season the beans before the eggs go in. Paprika, cumin and enough salt are doing real work here."),
  ("Is this budget gym food good for fat loss?",
   "Yes. Keep the chicken, beans and eggs, and serve a smaller scoop of rice per portion. You keep the 42g of protein and the fibre from the beans that keeps you full, while cutting calories from the easiest place."),
 ],
 "high-protein-overnight-oats-with-chia": [
  ("How much protein is in these overnight oats with chia?",
   "48g per jar, from a scoop of vanilla protein powder and 150g of Greek yogurt, with the oats, chia seeds and milk adding smaller amounts. At 580 calories and 72g of carbs, it is a full breakfast, not a light snack."),
  ("How long do overnight oats with chia need in the fridge?",
   "At least 4 hours, and overnight is better. The oats and chia soak up the milk and yogurt and turn thick and creamy; eating them after only an hour leaves them runny with a raw oat taste."),
  ("Why are my overnight oats lumpy from the protein powder?",
   "The powder met the liquid in a clump. Stir the oats, chia seeds and protein powder together dry first, then add the Greek yogurt, milk, vanilla and salt and stir hard for 30 seconds until no dry powder is left."),
  ("Can I make overnight oats without protein powder?",
   "Yes, but the protein will drop well below 48g. Use extra Greek yogurt in place of some of the milk to claw some back, and keep the chia seeds &mdash; they are what set the jar thick instead of soupy."),
  ("How many days do these chia overnight oats keep?",
   "Up to 3 days in sealed jars in the fridge, so Sunday prep genuinely covers you until Wednesday. Add the banana slices fresh each morning if you can, because banana browns and softens in the jar, while the blueberries hold up fine."),
  ("Can I warm these overnight oats instead of eating them cold?",
   "Yes. Microwave the jar for 60 seconds and stir; it turns into a warm, thick porridge. Do not freeze it, because the yogurt and chia gel turn grainy when thawed."),
  ("Are these overnight oats good before a morning workout?",
   "They suit an early session if you eat 60 to 90 minutes before training: 48g of protein and 72g of slow carbs from the oats and banana. If you train within half an hour of waking, eat half the jar before and half after."),
  ("How do I make these chia oats lower in calories for fat loss?",
   "Keep the protein powder, Greek yogurt and chia, and use half the oats and skip the honey. You keep most of the 48g of protein and the thick texture, while cutting calories from the carb side of the jar."),
 ],
}


def recipe_faqs(r):
    if r["slug"] in UNIQUE_FAQS:
        return UNIQUE_FAQS[r["slug"]]
    dish = r["title"].split(" - ")[0]
    faqs = [
        (f"How much protein is in {dish}?",
         f"Each serving gives you about {r['protein']} grams of protein. That is a serious chunk of a daily target in a single bowl, which is exactly why it works as a main meal after training."),
        (f"How long does it take to make {dish}?",
         f"{total(r)} minutes in total &mdash; {r['prep']} minutes of prep and {r['cook']} minutes of cooking. If your {r['base']} is already cooked from a previous meal prep session, you are even closer to the plate."),
        (f"Can I meal prep {dish} ahead of time?",
         "Yes. Cook the components, cool them quickly and store them in separate containers in the fridge. Most of these bowls keep well for three to four days, and fresh toppings and leafy greens are best added fresh on the day you eat."),
        (f"How can I add even more protein to {dish}?",
         "Add one simple extra rather than redesigning the recipe: an extra egg, 100 grams of Greek yogurt on the side, or a slightly larger portion of the main protein will usually add 10 to 20 grams of protein without changing the method at all."),
        (f"What if I do not have one of the ingredients for {dish}?",
         f"Swap like for like. Any firm white fish, turkey or tofu can stand in for {r['main']} in most bowls, frozen vegetables work wherever fresh ones are listed, and rice, quinoa and couscous are interchangeable as a base in almost every recipe on this site."),
        (f"Is {dish} good for muscle gain?",
         f"Yes. With {r['protein']}g of protein and {r['cal']} calories per serving, it works well as a main meal alongside two other protein-rich meals in the day. The {r['base']} gives you enough carbohydrates to actually fuel training."),
        (f"Is {dish} good for fat loss?",
         f"Yes, with one small change. Keep the protein and the sauce exactly as written and serve a slightly smaller portion of the {r['base']}. You stay full, which is what actually decides whether a plan survives the week."),
        (f"Can I freeze {dish}?",
         "Yes, without the fresh toppings. Freeze portions for up to two months, thaw overnight in the fridge, and rebuild the bowl with fresh greens and sauce the next day."),
    ]
    return faqs

def article_end(r):
    faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in recipe_faqs(r))
    return f"""<h2 id="serve">How to serve and make it your own</h2>
<p>The bowl format is forgiving, and that is exactly why it works for busy people. Keep the protein and the base the same, then rotate the vegetables and the sauce with whatever is in the fridge. A spoon of Greek yogurt with lime, a drizzle of hot sauce, or a tahini and lemon dressing can make the same {r['main']} taste like a completely different meal on Thursday than it did on Monday. If your goal is weight loss rather than muscle gain, keep the protein portion and halve the {r['base']}; if you are bulking, add an extra egg, a bigger scoop of the base, or a handful of nuts on top. Small changes like these are how a single recipe survives in a real weekly routine instead of being cooked once and forgotten.</p>
<h2 id="faq">Frequently asked questions</h2>
{faq_html}
<div class="bottom-line"><h2 id="bottom-line">Bottom line</h2>
<p>{r['protein']}g of protein in {total(r)} minutes, from ingredients you can buy in any normal supermarket. That is the whole idea of this recipe: no complicated method, no hard-to-find ingredients, just a proper plate of food that hits your protein target and actually tastes good. Cook it once this week, and if it earns a place in your routine, double the protein next time and let tomorrow's lunch take care of itself.</p></div>
<h2 id="sources">Sources</h2>
<ul class="sources">
<li><a href="https://www.hsph.harvard.edu/nutritionsource/what-should-you-eat/protein/" target="_blank" rel="noopener">Protein &mdash; The Nutrition Source, Harvard T.H. Chan School of Public Health</a></li>
<li><a href="https://fdc.nal.usda.gov/" target="_blank" rel="noopener">FoodData Central &mdash; U.S. Department of Agriculture</a></li>
</ul>
<p class="fine">Nutrition values on this page are estimates based on the ingredients listed above.</p>"""

def header(active=""):
    return f"""<header class="site-header"><div class="wrap nav">
<a class="brand" href="/"><img src="/assets/images/logo.jpg" width="400" height="400" alt="HealthyBiteHub logo" class="logo-img"><span>Healthy<span class="bite">Bite</span>Hub</span></a>
<nav><a href="/">Home</a><a href="/recipes/">Recipes</a><a href="/#shop">Shop</a><a href="https://www.pinterest.com/HealthyBiteHub______9468/" target="_blank" rel="noopener">Pinterest</a></nav></div></header>"""

FOOTER = """<footer class="site-footer"><div class="wrap foot">
<img src="/assets/images/logo.jpg" width="400" height="400" alt="HealthyBiteHub logo" class="footer-logo" loading="lazy">
<p><strong>HealthyBiteHub</strong> — High protein recipes, protein bowls and easy 15, 30 and 45 minute meals for gym guys.</p>
<nav><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a> · <a href="/disclaimer/">Disclaimer</a> · <a href="/affiliate-disclosure/">Affiliate Disclosure</a></nav>
<p class="fine">As an Amazon Associate, HealthyBiteHub earns from qualifying purchases. Nutrition values are estimates.</p>
</div></footer>"""

SHORT_TITLES = {
 "High Protein Recipes, Protein Bowls & Easy Gym Meals": "High Protein Recipes & Protein Bowls for Gym Guys",
 "15 Minute High Protein Chicken Bowl for Gym Guys": "15 Minute High Protein Chicken Bowl - 52g Protein",
 "30 Minute Salmon Protein Bowl for Muscle Gain": "30 Minute Salmon Protein Bowl for Muscle Gain - 46g",
 "45 Minute Meal Prep for Muscle Gain": "45 Minute Meal Prep for Muscle Gain - 48g Protein",
 "15 Minute Egg Breakfast - High Protein 32g": "15 Minute Egg Breakfast - 32g Protein",
 "Post-Workout Protein Meal - 30 Min, 45g Protein": "Post-Workout Protein Meal - 45g Protein, 30 Min",
 "Protein Smoothie & Snacks - 10 Minute High Protein": "High Protein Smoothie & Snacks - 35g, 10 Minutes",
 "30 Minute Chicken Protein Bowl with Sweet Potato & Avocado": "30 Min Chicken Protein Bowl, Sweet Potato - 50g",
 "30 Minute Vegetarian Protein Bowl for Muscle Gain": "Vegetarian Protein Bowl - 38g Protein, 30 Minutes",
 "Budget Gym Food - 20 Minute High Protein, Low Cost": "Budget Gym Food - 42g Protein, 20 Minutes, Low Cost",
 "High-Protein Overnight Oats with Chia - 48g Protein, 10 Min Prep": "High-Protein Overnight Oats - 48g Protein, 10 Min",
 "Marry Me Chicken with White Beans - 55g Protein, 35 Minutes": "Marry Me Chicken, White Beans - 55g, 35 Minutes",
 "Whipped Cottage Cheese & Sweet Potato Protein Bowl - 45g Protein, 15 Minutes": "Whipped Cottage Cheese Protein Bowl - 45g, 15 Min",
 "Smash Burger Tacos - High Protein, 40g Protein, 20 Minutes": "High-Protein Smash Burger Tacos - 40g, 20 Minutes",
 "Cottage Cheese Alfredo Pasta with Chicken - 58g Protein, 30 Minutes": "Cottage Cheese Alfredo Pasta - 58g Protein, 30 Min",
 "All High Protein Recipes": "All High Protein Recipes - Bowls, Breakfast & Prep",
 "About HealthyBiteHub": "About HealthyBiteHub - High Protein Recipes",
 "Contact": "Contact HealthyBiteHub - Questions and Feedback",
 "Privacy Policy": "HealthyBiteHub Privacy Policy - Cookies & Data",
 "Terms of Use": "HealthyBiteHub Terms of Use - Recipes & Sharing",
 "Disclaimer": "HealthyBiteHub Disclaimer - Nutrition Estimates",
 "Affiliate Disclosure": "Affiliate Disclosure - Amazon Associate Info",
}
ORG = {"@type": "Organization", "name": "HealthyBiteHub", "url": BASE + "/",
       "logo": {"@type": "ImageObject", "url": BASE + "/assets/images/logo.jpg"}}
def breadcrumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u}
                                for i, (n, u) in enumerate(items)]}
def ld_json(obj):
    return '<script type="application/ld+json">' + json.dumps(obj) + '</script>'

def page(path, title, desc, body, extra_head="", og_image="/assets/images/logo.jpg", og_type="website", og_w=400, og_h=400):
    seo_title = SHORT_TITLES.get(title, title)
    title_tag = seo_title if len(seo_title) > 42 else seo_title + " | HealthyBiteHub"
    if path not in ("/",) and not (path.startswith("/recipes/") and path != "/recipes/"):
        extra_head += ld_json(breadcrumb_schema([("Home", "/"), (seo_title.split(" - ")[0], path)]))
    meta_desc = desc if len(desc) <= 160 else desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "..."
    full = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title_tag)}</title>
<meta name="description" content="{html.escape(meta_desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1f4224">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta name="p:domain_verify" content="1d8aa158fc91bae6f0dda218a36611f9"/>
<meta name="google-site-verification" content="7f_o4Ci0hw1gh9tDPbGRPa3aGHLdk3hFtviq-uJJCII"/>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-G1Q9DS3TP7"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G1Q9DS3TP7');</script>
<meta property="og:title" content="{html.escape(seo_title)}"><meta property="og:description" content="{html.escape(meta_desc)}">
<meta property="og:site_name" content="HealthyBiteHub"><meta property="og:locale" content="en_US">
<meta property="og:image" content="{BASE}{og_image}"><meta property="og:image:width" content="{og_w}"><meta property="og:image:height" content="{og_h}"><meta property="og:image:alt" content="{html.escape(seo_title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(seo_title)}"><meta name="twitter:description" content="{html.escape(meta_desc)}"><meta name="twitter:image" content="{BASE}{og_image}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="{og_type}"><meta property="og:url" content="{BASE}{path}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600;700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=9"><script src="/assets/js/site.js?v=9" defer></script>{extra_head}</head>
<body>{header()}<main>{body}</main>{FOOTER}</body></html>"""
    out = os.path.join(SITE, path.strip("/"), "index.html") if path != "/" else os.path.join(SITE, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(full)

def _build_related():
    # 4 related recipes per page: same category / shared main ingredient / same base,
    # newer first, but penalise pages already linked a lot so internal links spread
    # across the whole site instead of piling onto the newest chicken bowl.
    inbound = {}
    out = {}
    for r in RECIPES:
        def score(i, x):
            sc = i / 100.0
            if x["cat"] == r["cat"]: sc += 3
            shared = {"chicken", "salmon", "beef", "cottage", "egg", "eggs"} & set(r["main"].lower().split()) & set(x["main"].lower().split())
            if shared: sc += 2
            if x["base"].split()[-1] == r["base"].split()[-1]: sc += 1
            return sc - 1.2 * inbound.get(x["slug"], 0)
        rel = [x for _, x in sorted(((score(i, x), x) for i, x in enumerate(RECIPES) if x["slug"] != r["slug"]),
                                     key=lambda t: t[0], reverse=True)][:4]
        out[r["slug"]] = rel
        for x in rel: inbound[x["slug"]] = inbound.get(x["slug"], 0) + 1
    return out
RELATED = _build_related()

# Per-recipe unique Why/Tips/Storage (SEO unique-content batches, user approved
# 2026-12-14: 5 recipes per audit). Recipes not listed here fall back to the
# template text in recipe_body(). Progress: ~/workspace/seo/unique-content-progress.md
UNIQUE_CONTENT = {
 "hot-honey-salmon-rice-bowl": dict(
  why="Most gym salmon is plain, dry and eaten out of duty. This one is the opposite: a sticky hot-honey glaze \u2014 sweet first, then a slow chilli heat \u2014 over crisp-skinned salmon and warm jasmine rice. The avocado and cucumber are not garnish; they cool each bite down so the glaze never gets too much, and the edamame quietly pushes the bowl to 46g protein. It tastes like a restaurant rice bowl, but it is one pan and 25 minutes.",
  tips="Dry the salmon skin properly before it touches the pan \u2014 wet skin steams instead of crisping. Keep the glaze off the heat until the last 60\u201390 seconds, because honey burns fast and turns bitter. Too spicy? Halve the hot sauce and add a squeeze of lime instead of more honey.",
  storage="Best eaten fresh while the skin is crisp. If you meal prep it, keep the salmon and rice together but the avocado, cucumber and carrots in a separate box, and add them cold after reheating. Eat within 2 days; do not freeze the avocado or cucumber."),
 "high-protein-chicken-ramen": dict(
  why="Instant ramen is comfort food with almost no protein. This version keeps the slurp and the rich broth, then loads it properly: sliced chicken breast, a jammy egg, edamame and corn take it to 52g protein in 20 minutes. The miso and soy make the broth taste slow-cooked, and the chilli crisp on top is what stops it tasting like \u201cdiet food\u201d. Perfect after a cold evening workout.",
  tips="The egg timing is the whole photo: 6\u00bd minutes, then straight into cold water. Taste the broth before the noodles go in \u2014 that is your only chance to fix the salt. Cook the noodles in the broth, not in plain water, so they drink up the flavour.",
  storage="Ramen does not wait well: noodles left in broth go soft and swollen. For meal prep, store broth, chicken and egg in one box and keep the dry noodles separate; boil them fresh in the reheated broth for 3\u20134 minutes. Broth and chicken keep 3 days in the fridge."),
 "cottage-cheese-pancakes-high-protein": dict(
  why="Protein pancakes usually taste like a compromise \u2014 rubbery, eggy, a bit sad. Blending cottage cheese with eggs and oats fixes that: the batter turns silky, the pancakes stay fluffy, and there is no cheese taste at all. With banana, blueberries and a thin honey drizzle, this is a 42g-protein breakfast that feels like a weekend, ready in 15 minutes on a weekday.",
  tips="Rest the batter 3 minutes so the oats thicken it \u2014 skip this and the pancakes spread thin. Cook on medium-low heat: cottage cheese batter browns faster than normal batter, so gentle heat keeps the middle fluffy instead of burnt outside and raw inside. Flip only once, when bubbles show on top.",
  storage="Cooked pancakes keep 3 days in the fridge with baking paper between them so they do not stick. Reheat in a dry pan or toaster for the edges to crisp again; the microwave makes them soft. They freeze well for up to 1 month \u2014 add the blueberries, banana and honey fresh when serving."),
 "15-minute-high-protein-chicken-bowl": dict(
  why="This is the bowl that started HealthyBiteHub, and it still earns its place: smoky paprika chicken, lemony quinoa, a jammy egg and creamy avocado in 15 minutes flat. The chicken and egg together take it to 52g protein, while the spinach and cherry tomatoes keep it tasting fresh instead of heavy. No sauce to make, no oven to heat \u2014 just one pan and a bowl that actually fills you up after training.",
  tips="Pat the chicken dry and let the pan get properly hot before it goes in \u2014 that is how you get a golden crust in 4\u20135 minutes a side instead of pale, steamed chicken. Rest it 2 minutes and slice against the grain. Season the quinoa with lemon and salt while it is warm, and put a pinch of salt on the avocado; both taste flat without it.",
  storage="Meal prep the chicken and quinoa together for up to 3 days, and keep the boiled egg unpeeled until you eat. Spinach, tomatoes and avocado go in a separate box and get added cold \u2014 cut the avocado fresh if you can, because it browns in storage. Reheat the chicken and quinoa with a spoon of water so the quinoa steams instead of drying out."),
 "30-minute-salmon-protein-bowl": dict(
  why="Crispy salmon skin, caramelised sweet potato and lemony kale \u2014 this bowl is built on contrast, not just macros. The salmon and pumpkin seeds bring the protein to 46g and the healthy fats that keep you full, the sweet potato gives you the carbs to train on, and massaging the kale with oil and lemon turns a tough leaf into something you actually want to eat. Thirty minutes, mostly hands-off while the potato roasts.",
  tips="Start the salmon skin-side down in a cold pan and press it gently for 10 seconds \u2014 the skin renders slowly and crisps without curling. Do not crowd the sweet potato on the tray or it steams instead of roasting. Massage the kale for a full 30 seconds; it should turn dark and soft. Rest the salmon skin-side up so the crisp skin stays crisp.",
  storage="This one is best fresh, while the skin is crisp. For meal prep, store salmon and sweet potato together for up to 2 days and keep the kale and pumpkin seeds separate. Reheat the sweet potato in a hot oven or air fryer to bring the edges back, and warm the salmon gently at low heat \u2014 the skin will not fully re-crisp, but the fish stays moist. Do not freeze the assembled bowl; kale and cooked salmon both lose their texture."),
 "chicken-gyros-bowl-high-protein": dict(
  why="Chicken gyros is the takeaway order everyone already loves - lemony, herby chicken, cool tzatziki, salty feta - and this bowl keeps all of that while quietly hitting 56g protein in 30 minutes. The Greek yogurt does double duty: half tenderises the chicken in the marinade, half becomes the tzatziki, so there is no heavy sauce and no wasted tub in the fridge. Hot chicken and rice against cold cucumber, tomato and romaine is the contrast that makes it taste like the real thing.",
  tips="Shake the excess marinade off before the chicken hits the pan, or the yogurt steams instead of charring. Squeeze the grated cucumber properly dry for thick tzatziki. Slice the red onion as thin as you can and, if raw onion bites too hard, soak the slices in cold water for 5 minutes - the crunch stays, the harshness goes.",
  storage="Meal prep the chicken and rice together for up to 3 days and keep the tzatziki, feta and salad vegetables in a separate box. Reheat the chicken and rice until steaming, then add the cold toppings fresh - warm tzatziki and wilted romaine ruin the contrast. Do not freeze the tzatziki or the salad; the cooked chicken and rice freeze fine for up to 2 months."),
"creamy-spicy-chicken-pasta-high-protein": dict(
  why="Creamy pasta and gym goals usually fight each other; this one does not. Blended cottage cheese melts into the spicy tomato sauce and turns it silky without cream, the chicken and parmesan take it to 56g protein, and the chilli heat keeps every bite interesting instead of bland diet pasta. It is ready in 25 minutes, mostly while the penne cooks, and it tastes like the spicy chicken pasta all over Pinterest right now - just built to hit your target.",
  tips="Blend the cottage cheese until completely smooth before it goes near the pan, and always stir it in off the heat or the sauce can turn grainy. Save the pasta water - a splash at a time is how you get the sauce to cling to the penne. Start with half a teaspoon of chilli flakes; you can add heat at the table, you cannot take it out.",
  storage="This pasta meal preps well for up to 3 days in the fridge. Store the sliced chicken on top of the pasta so it does not dry out, and reheat gently with a spoon of water, stirring halfway, so the cottage cheese sauce turns creamy again instead of splitting. Add fresh parmesan and chilli flakes after reheating. Freezing is not recommended - the sauce and spinach lose their texture."),
 "hot-honey-ground-turkey-bowl": dict(
  why="Ground turkey has a reputation problem: lean, cheap, and usually cooked into something dry and forgettable. This bowl fixes it with the trick all over Pinterest right now - a hot honey glaze. Sweet first, then chilli heat, clinging to properly browned turkey crumbles over warm jasmine rice. Broccoli and carrots keep it fresh, the cool yogurt drizzle tames the heat, and the turkey plus yogurt take it to 50g protein in 25 minutes for very little money.",
  tips="Do not stir the turkey for the first 3 minutes. That patience is what browns it; constant stirring steams it grey. Add the honey glaze only at the very end and toss for a minute - honey burns fast and turns bitter. Taste before serving: if the heat is shy, add hot sauce, not more honey, so the bowl stays balanced instead of just sweet.",
  storage="This is a strong meal prep bowl: turkey, rice and broccoli keep together for up to 3 days in the fridge. Keep the carrots, spring onions and yogurt sauce separate and add them cold after reheating, so the bowl still has crunch and contrast. Reheat with a spoon of water until steaming. The cooked turkey and rice freeze fine for up to 2 months; add fresh vegetables and sauce after thawing."),
"cottage-cheese-egg-muffins-high-protein": dict(
  why="Egg muffins are the breakfast meal prep that actually survives a busy week: bake six on Sunday, grab three on the way out. The cottage cheese is the upgrade that matters - it melts into the eggs, keeps every muffin moist and creamy, and quietly takes a serving of three muffins to 38g protein without protein powder or a chalky taste. Spinach, red pepper and a cheddar top make them taste like a proper cooked breakfast, not a diet compromise, and the whole batch is done in 30 minutes.",
  tips="Grease the tin properly, rims included, or the muffins will tear. Do not overbake: pull them when the centres are just set, because they keep cooking in the hot tin and dry eggs are the usual egg-muffin failure. Squeeze any water out of the spinach if it looks wet, and let the muffins rest 5 minutes before lifting them out so they hold their shape.",
  storage="These are built for meal prep. Cool them completely, then store in an airtight box in the fridge for up to 4 days. Reheat three muffins in the microwave for 60 to 90 seconds, or in a 160°C oven for 8 minutes if you want the cheddar tops crisp again. They also freeze well for up to 2 months - wrap individually, thaw overnight in the fridge, and reheat the same way."),
 "buffalo-chicken-rice-bowl": dict(
  why="Buffalo chicken is usually wings, deep-fried skin and a bowl of ranch you regret later. This rice bowl keeps the part everyone actually wants - glossy, spicy, buttery chicken with a cool ranch drizzle - and rebuilds the rest for training: 150g of chicken breast, jasmine rice, crunchy romaine, tomatoes and carrots, and a Greek yogurt ranch that adds protein instead of hiding it. The result is 54g protein in 25 minutes, hot and spicy against cold and crunchy, which is why this bowl never tastes like diet food.",
  tips="Toss the sliced chicken in the buffalo sauce off the heat, in the warm pan - boiling hot sauce splits the butter and turns the coating greasy instead of glossy. Slice the chicken thick so it stays juicy under the sauce. Keep the romaine and tomatoes cold and add them at the very end; warm lettuce is where buffalo bowls go sad. Want more heat? Add hot sauce, not more butter, so the flavour rises without the calories following.",
  storage="Meal prep the buffalo chicken and rice together for up to 3 days in the fridge, and keep the romaine, tomatoes, carrots, cheddar and yogurt ranch in a separate box. Reheat the chicken and rice with a spoon of water until steaming, then build the bowl with the cold toppings fresh - reheated lettuce and warm ranch ruin the contrast. The cooked chicken and rice freeze fine for up to 2 months; make the ranch and salad fresh after thawing."),
 "garlic-butter-shrimp-bowl": dict(
  why="Shrimp is the protein most gym guys forget: leaner than chicken, faster than eggs, and it tastes like a restaurant order instead of a meal-prep obligation. Here 180g of shrimp get a hard sear, then a foaming garlic butter with chilli and lemon that becomes the sauce for the whole bowl. Edamame quietly pushes the protein to 48g, cucumber and carrots keep it fresh, and the entire dinner is done in 20 minutes - faster than ordering takeaway, and it looks like the garlic butter shrimp all over Pinterest right now.",
  tips="Dry the shrimp properly and do not crowd the pan, or they steam grey instead of searing gold. Watch the curl: a loose C is perfect, a tight O is rubber. Add the garlic only after the heat drops, and pull the pan off the moment it smells sweet - browned garlic turns bitter and takes the butter with it. Spoon all the pan butter over the rice; leaving it behind is leaving the flavour behind.",
  storage="Shrimp are best eaten fresh, straight from the pan. If you meal prep, store the shrimp and rice together for up to 2 days maximum and keep the cucumber, carrots and lemon separate. Reheat gently in a pan over low heat with a splash of water just until warm - blasting shrimp in the microwave makes them tough. Do not freeze the assembled bowl; the cucumber and cooked shrimp both lose their texture."),
 "creamy-tuscan-chicken-orzo": dict(
  why="Creamy Tuscan chicken is the dinner Pinterest cannot stop saving, but the classic version swims in heavy cream and the protein gets lost. This one-pan orzo version keeps everything people love - golden chicken, sun-dried tomatoes, spinach, parmesan - and rebuilds the sauce from blended cottage cheese, so each bowl lands at 58g protein in 30 minutes. The orzo cooks directly in chicken broth, drinking up the flavour instead of being drained away, which is why it tastes slow-cooked on a weeknight schedule.",
  tips="Stir the orzo every couple of minutes while it simmers; orzo loves to stick to the pan bottom and scorch. Add the blended cottage cheese only off the heat, or the sauce turns grainy. Do not drain the sun-dried tomatoes to death - a little of their oil in the pan is what gives the sauce its deep orange colour. Want it looser and saucier? Add hot water a splash at a time at the end, never cold milk, which dulls the flavour.",
  storage="This orzo meal preps well for up to 3 days in the fridge, but the pasta keeps drinking the sauce as it sits, so it will look thick when cold. Reheat gently in a pan or microwave with 2 to 3 tablespoons of water stirred through until it turns creamy again. Keep the extra parmesan separate and add it fresh after reheating. Freezing is not recommended: the cottage cheese sauce can split and the orzo goes soft when thawed."),
 "high-protein-big-mac-bowl": dict(
  why="A Big Mac craving usually ends with a drive-through bag and a protein target in ruins. This bowl keeps every flavour that makes the burger work - caramelised seasoned beef, melted cheddar, pickles, red onion, shredded lettuce and that tangy orange sauce - then rebuilds it over jasmine rice with a cottage cheese burger sauce. The result is 52g protein in 20 minutes, eaten with a spoon, and it genuinely scratches the fast-food itch instead of tasting like a salad pretending to be a burger.",
  tips="Do not stir the beef for the first 3 to 4 minutes; the crispy browned crust is the whole burger illusion. Blend the cottage cheese completely smooth before whisking the sauce, or it stays lumpy. Dice the pickles and onion small so they distribute through every bite instead of landing in one mouthful. Keep the romaine cold and add it at the very end - warm lettuce under hot beef wilts in minutes and the crunch is half the point.",
  storage="Meal prep the seasoned beef and rice together for up to 3 days in the fridge, and keep the romaine, pickles, red onion, cheddar and burger sauce in a separate box. Reheat the beef and rice until steaming, then build the bowl with the cold toppings and sauce fresh - reheated lettuce and warm burger sauce ruin the contrast. The cooked beef and rice freeze fine for up to 2 months; make the sauce and salad fresh after thawing."),
 "bang-bang-chicken-bowl": dict(
  why="Bang bang chicken is the takeaway flavour everyone saves on Pinterest - crispy chicken under a sweet, spicy, creamy orange sauce - but the restaurant version drowns it in mayonnaise and the protein target pays for it. This bowl keeps the crunch and the sauce, then rebuilds both for training: a cornstarch shell crisped in a pan instead of a fryer, and Greek yogurt whisked with sweet chilli and sriracha instead of mayo. Over jasmine rice with a cold cabbage slaw, it lands at 58g protein in 25 minutes and still tastes like the cheat meal.",
  tips="Dry chicken plus cornstarch is the crispness formula; wet pieces shed their coating in the pan. Give the pieces space and do not stir for the first 3 to 4 minutes, or they steam instead of browning. Always toss the chicken in sauce off the heat - boiled yogurt sauce splits and goes watery. Shred the cabbage as fine as you can so the slaw eats like a salad, not a garnish, and keep it cold until serving for the hot-cold contrast.",
  storage="Meal prep the cooked chicken and rice together for up to 3 days in the fridge, and keep the cabbage, carrots, cucumber and extra sauce in a separate box. Reheat the chicken and rice in a hot pan or air fryer for a few minutes to bring back some crispness - the microwave works but softens the coating. Add the cold slaw and fresh sauce drizzle after reheating. The sauced chicken does not freeze well because the yogurt sauce splits on thawing; freeze plain crisped chicken and rice instead and make the sauce fresh."),
"breakfast-egg-sandwich-high-protein": dict(
  why="The breakfast egg sandwich is the meal-prep pin Pinterest keeps resurfacing because it solves the real morning problem: you want something hot, handheld and filling, but a cafe sandwich rarely gets near a gym protein target. This version stacks folded eggs boosted with egg whites, sliced chicken breast and melted cheddar into a toasted wholemeal muffin with spinach and tomato, reaching 46g protein in 15 minutes. It eats like the drive-through version, travels wrapped in foil, and actually keeps you full until lunch.",
  tips="Cook the eggs on medium-low heat and fold them into a muffin-sized square; scrambled rubble falls out of the sandwich, a folded square stays put. Toast the muffin darker than you think - it is the only defence against tomato juice. Salt the tomato slices and blot them dry for 1 minute so they season the sandwich instead of soaking it. For meal prep, assemble without the tomato and spinach and add them fresh after reheating.",
  storage="For meal prep, wrap assembled sandwiches (without tomato) tightly in foil and refrigerate for up to 3 days, or freeze for up to 1 month. Reheat from the fridge in a 180C oven or air fryer for 8 to 10 minutes still wrapped, then unwrap for 2 minutes to re-crisp the muffin; from frozen, add 10 minutes. The microwave works in 90 seconds but softens the muffin. Add fresh spinach and tomato after reheating so they stay bright instead of steaming inside the wrap."),
 # batch 2 — 2026-12-17 audit
 "45-minute-meal-prep-for-muscle-gain": dict(
  why="Most meal prep fails by Wednesday, when the same plain chicken and rice stops feeling like food. This batch is built to survive the week: smoky paprika chicken, lemon to squeeze over each box, chilli flakes at serving time, and a boiled egg in every portion so lunch never feels short on protein. Forty-five minutes on Sunday gives you four boxes at 48g protein each — that is four training days where the hardest decision is already made.",
  tips="Start the rice first and let everything else happen around it. Boil the eggs a full 9 minutes so the yolks stay firm over four days, and char the broccoli briefly instead of steaming it soft — it keeps its bite after reheating. Slice the chicken only after it rests, and cool every box fully before sealing it, or condensation makes the rice soggy.",
  storage="These boxes are the recipe: refrigerate them sealed for up to 4 days and eat one a day. Reheat until the chicken and rice are steaming, with a spoon of water over the rice so it does not dry out, then add the lemon and chilli flakes fresh. If you will not finish them in 4 days, freeze the chicken and rice portions without the egg and broccoli for up to 2 months."),
 "15-minute-egg-breakfast": dict(
  why="A high-protein breakfast does not have to mean a shake or a sad plate of plain eggs. Here two jammy eggs meet leftover chicken, avocado, spinach and tomatoes, with seeds on top for crunch — 32g protein and only 12g carbs in 15 minutes. It is the breakfast for mornings when you train early or have no time: warm, filling, and built from things already in most gym fridges.",
  tips="The egg timing decides everything: 6 and a half minutes for jammy yolks, 9 for firm. Warm the chicken until its edges turn golden instead of serving it cold from the fridge, and wilt the spinach in the same pan for 30 seconds so it picks up the chicken flavour. Season the yolks and the avocado directly — both taste flat without salt.",
  storage="This bowl is best built and eaten straight away, while the eggs are warm and the avocado is fresh. For meal prep, keep cooked chicken, boiled eggs and washed spinach and tomatoes in separate boxes for up to 3 days, then assemble in the morning and cut the avocado fresh. Do not freeze the assembled bowl; avocado and spinach do not survive it."),
 "post-workout-protein-meal": dict(
  why="After training you need two things fast: protein to rebuild and carbs to refill. This plate does both without a supplement-shop bill — grilled chicken, rice, sweet potato, broccoli and a boiled egg for 45g protein and 55g carbs, plus a chocolate shake alongside. The microwave sweet potato is the speed trick that keeps the whole meal at 30 minutes when you are tired and hungry.",
  tips="Microwave the sweet potato whole for 6 to 8 minutes instead of roasting it for half an hour. Add the soy sauce to the chicken only in the last minute so it glazes instead of burning, and keep the broccoli bright green — grey broccoli means the texture and most of the flavour are gone. Blend the shake while the bowl rests, and drink it with the meal, not instead of it.",
  storage="Cook double chicken and rice and the bowl portion keeps 3 days in the fridge; store the broccoli with it and add the boiled egg fresh or keep it unpeeled. Reheat with a spoon of water until steaming. The shake does not store — blend it fresh each time, because protein shakes separate and turn chalky within a few hours."),
 "protein-smoothie-and-snacks": dict(
  why="Between meals is where protein targets quietly die — a biscuit here, nothing there, and the day ends 30g short. This banana, oat and peanut butter smoothie fixes that gap in 10 minutes with 35g protein, and it tastes like a milkshake, not a supplement. The oats and peanut butter make it genuinely filling, the cinnamon stops it tasting plain, and the almonds on top give you something to chew.",
  tips="Milk goes in first, then the protein powder, or the powder sticks to the blender base. Blend a full 45 to 60 seconds — oats need that extra time to go completely smooth instead of gritty. Add the ice only at the end for a thick, cold finish, and use a ripe banana so you can skip the honey entirely.",
  storage="Drink it fresh if you can; oat smoothies thicken as they sit and the banana darkens. If you must make it ahead, keep it sealed in the fridge for up to 4 hours and shake or re-blend it with a splash of milk before drinking. For a freezer version, freeze the banana in chunks and blend from frozen — the smoothie comes out thicker and colder."),
 "chicken-bowl-variation-sweet-potato-avocado": dict(
  why="Chicken, rice, repeat is how good diets get boring. This bowl swaps the rice for roasted sweet potato wedges with cumin, adds avocado and greens, and finishes with a 20-second Greek yogurt, lime and hot sauce drizzle — same 50g protein as a classic chicken bowl, completely different plate. The warm wedges against cool avocado and crisp greens keep every bite interesting, and it is ready in 30 minutes.",
  tips="Cut the wedges the same thickness so they roast evenly, and do not crowd the tray or they steam instead of caramelising. Rest the chicken before slicing, and spoon the yogurt sauce over the chicken rather than the whole bowl so the greens stay crisp. If the sauce is too thick, loosen it with a teaspoon of water at a time.",
  storage="Meal prep the chicken and sweet potato together for up to 3 days, and keep the greens, avocado and yogurt sauce in a separate box. Reheat the wedges in a hot oven or air fryer to bring their edges back, warm the chicken gently, then add the cold toppings fresh. Cut the avocado on the day — it browns in storage — and do not freeze the sauce or greens."),
 "vegetarian-protein-bowl": dict(
  why="A meat-free bowl only works for the gym if the protein is planned, not hoped for. This one stacks three sources — 150g firm tofu, a full cup of chickpeas and quinoa — to reach 38g protein and 560 calories in 30 minutes. Smoked paprika and turmeric give the tofu and chickpeas a roasted, savoury crust, charred broccoli adds a slight bitterness, and the tahini-lemon sauce pulls the whole bowl together so it tastes like lunch, not a compromise.",
  tips="Press the tofu for the full 5 minutes and spread the cubes out on the tray — crowded tofu steams and stays pale instead of crisping at 200°C. Char the broccoli in a dry, properly hot pan before the splash of water goes in. Whisk the tahini with warm water a spoon at a time; it seizes first, then suddenly turns pourable, and that is exactly the texture you want.",
  storage="Keep the roasted tofu, chickpeas and quinoa together in the fridge for up to 3 days, with the tahini sauce and broccoli in separate boxes. Reheat the tofu and chickpeas in an air fryer or hot oven for a few minutes to bring the edges back — a microwave works but softens them. The sauce thickens in storage, so loosen it with a teaspoon of warm water and lemon before serving."),
 "budget-gym-food": dict(
  why="Hitting your protein target on a student budget usually means choosing between cheap and filling. This pan refuses to choose: 300g chicken, a 400g can of beans, 3 eggs and rice make two generous portions at 42g protein and 520 calories each, in 20 minutes. Paprika and cumin do the flavour work, the beans stretch the chicken further, and the eggs folded through at the end make it taste like a proper fried-rice dinner, not a budget compromise.",
  tips="Day-old rice is genuinely better here — cold grains stay separate in the pan instead of clumping. Drain and rinse the beans so the pan stays dry enough to fry rather than stew, and scramble the eggs in the cleared space on lower heat so they stay soft. Chicken thigh, if it is cheaper where you shop, stays juicier than breast when reheated the next day.",
  storage="Portion the two servings into boxes, cool the rice quickly and refrigerate for up to 3 days. Reheat until steaming hot all the way through, with a spoon of water over the rice so it softens instead of drying at the edges. The chicken, rice and beans freeze well for up to 2 months, but the scrambled egg turns rubbery after freezing, so this one is best eaten from the fridge."),
 "high-protein-overnight-oats-with-chia": dict(
  why="Breakfast is where gym diets quietly fall apart — no time to cook, so protein waits until lunch. These overnight oats solve it the night before: rolled oats and chia soaked with 150g Greek yogurt, milk and a 30g scoop of vanilla protein powder give you 48g protein and 580 calories with 10 minutes of prep and zero cooking. Banana and blueberries on top make it taste like dessert, and the chia sets it thick and creamy by morning.",
  tips="Stir the oats, chia and protein powder together dry first, or the powder clumps the moment the milk hits it. Give the jar a second stir after about 10 minutes in the fridge — chia seeds love to gel into one lump at the bottom. If it sets thicker than you like, loosen it with a splash of milk in the morning; if you want it thicker, use a spoon less milk next time.",
  storage="Make two or three jars at once and they keep in the fridge for up to 3 days — Sunday prep genuinely covers you until Wednesday. Add the banana slices fresh each morning if you can, because banana browns and softens in the jar, while the blueberries hold up fine. Eat cold straight from the fridge or microwave for 60 seconds and stir; do not freeze it, as the yogurt and chia gel turn grainy when thawed."),
 "marry-me-chicken-with-white-beans": dict(
  why="Marry Me chicken is famous for one reason: that creamy sun-dried tomato sauce. This version keeps the sauce and the name, but blends 150g cottage cheese smooth instead of using heavy cream, and adds a 400g can of cannellini beans so each of the two servings lands at 55g protein and 540 calories in 35 minutes. Golden chicken, wilted spinach, a little chilli heat and shaved parmesan on top — it eats like a restaurant dinner that happens to fit your macros.",
  tips="Blend the cottage cheese completely smooth before it goes near the pan, and keep the sauce on low heat once it is in — boiling can make it split and turn grainy. Rest the seared chicken while the sauce builds, then slice and return it so the juices stay in the meat. Add the spinach last and let it just wilt; three to four minutes is enough before it goes dark and watery.",
  storage="The chicken, beans and sauce keep together in the fridge for up to 3 days, and the flavours honestly improve overnight as the sun-dried tomato soaks in. Reheat gently on low with a splash of water or milk, stirring, until hot through — never a hard boil, for the same split-sauce reason. It freezes for up to 2 months, though the spinach comes back softer; add fresh parmesan when you serve."),
 "whipped-cottage-cheese-sweet-potato-protein-bowl": dict(
  why="This is the viral bowl that actually deserves the hype: cool whipped cottage cheese as the base, hot sweet potato and taco-seasoned ground chicken piled on top, avocado, pumpkin seeds and a hot honey drizzle to finish. The contrast is the whole point — warm against cold, sweet against salty, creamy against crunchy — and it still delivers 45g protein and 650 calories in 15 minutes, with no oven involved.",
  tips="Cut the sweet potato into even cubes so the 6 to 7 minutes in the microwave cooks them all at the same rate, and let the ground chicken sit undisturbed in the pan for the first minute so it browns instead of steaming in its own juice. Whip the cottage cheese for a full 30 seconds until it looks like thick yogurt. Add the avocado and hot honey at the very end, never mixed in, so every bite keeps its contrast.",
  storage="Store the cooked chicken and sweet potato together for up to 3 days and the whipped cottage cheese in its own box, where it keeps 2 to 3 days — give it a stir before serving, as a little liquid separates on top. Reheat only the chicken and potato, then build the bowl over the cold cottage cheese with fresh avocado, pumpkin seeds and hot honey. Do not freeze the whipped cottage cheese or avocado; both lose the texture that makes this bowl work."),
 "street-corn-chicken-bowl": dict(
  why="Street corn chicken bowls keep showing up in Pinterest chicken bowl searches because they pack a whole street food stall into one bowl: charred corn, salty cheese, lime, chilli and creamy sauce over rice. The usual version leans on mayonnaise and falls short on protein. This one rebuilds it for training - 170g of smoky grilled chicken, black beans, feta and a Greek yogurt lime sauce instead of mayo - landing at 56g protein in 30 minutes with the sweet, smoky, tangy contrast fully intact.",
  tips="Char the corn properly: one layer, hot pan, no stirring for the first 3 to 4 minutes, or it steams pale and sweet instead of smoky. Rest the chicken a full 5 minutes before slicing so the slices stay juicy. Crumble the feta over at the very end, never in the pan, so it stays salty and distinct. If your corn is frozen, thaw and pat it dry first - wet corn will not char.",
  storage="Meal prep the sliced chicken, cilantro rice, corn and black beans together for up to 3 days in the fridge, and keep the lime yogurt sauce, feta, tomatoes and red onion in a separate box. Reheat the chicken and rice portion until steaming, then add the cold toppings and sauce so the hot-cold contrast survives. The chicken, rice and beans freeze well for up to 2 months; the yogurt sauce and fresh toppings do not, so make those fresh."),
 "high-protein-chicken-enchiladas": dict(
  why="Chicken enchiladas with creamy white sauce are one of the top high-protein dinner pins on Pinterest right now, because they look like pure comfort food. The classic version gets its creaminess from sour cream and heavy cheese, which pushes calories up before protein gets anywhere. This version keeps the bubbling white sauce and golden cheese, but builds the sauce from blended cottage cheese and Greek yogurt and adds black beans to the filling, reaching 54g protein per serving in 40 minutes with two portions from one dish.",
  tips="Blend the cottage cheese and yogurt into the sauce off the heat; boiling them splits the sauce and turns it grainy. Warm the tortillas before rolling or they crack and the filling escapes. Cover every tortilla edge with sauce before baking - dry edges turn hard in the oven. Shred the chicken while it is still warm so it pulls into strands that soak up the filling sauce instead of crumbling.",
  storage="These enchiladas are built for meal prep: keep the baked portions in the fridge for up to 3 days, covered, and reheat in a 180C oven for 12 to 15 minutes until the sauce bubbles again, or microwave for 3 minutes with a splash of milk over the top. They freeze well unbaked or baked for up to 2 months; thaw overnight in the fridge before reheating. Add the fresh coriander and red onion after reheating, not before storing."),
 "thai-peanut-chicken-bowl": dict(
  why="Thai peanut chicken bowls sit right in the Pinterest chicken bowl search chips because the sauce does all the work: creamy peanut, lime, chilli and garlic over warm rice and crunchy vegetables. The takeout version pours that sauce over very little chicken and lands low on protein. This bowl keeps the sauce front and centre but builds it with Greek yogurt, adds edamame next to 160g of grilled chicken, and reaches 56g protein in 25 minutes without losing the sweet, salty, crunchy contrast.",
  tips="Thin the peanut sauce with warm water a spoon at a time - peanut butter seizes and turns pasty with cold liquid, and a sauce that pours coats every bite instead of sitting in one blob. Slice the carrot and pepper thin so they stay crunchy but easy to eat with rice. Rest the chicken before slicing, and add the crushed peanuts at the very end so they stay crisp instead of going soft in the sauce.",
  storage="Store the sliced chicken, rice and edamame together for up to 3 days in the fridge, and keep the peanut sauce, carrot, cucumber and red pepper in separate boxes. Reheat the chicken and rice until steaming, then add the cold vegetables and sauce so the warm-cool crunch survives. The chicken, rice and edamame freeze well for up to 2 months; the yogurt peanut sauce and fresh vegetables do not, so make those fresh."),
 "high-protein-pasta-salad": dict(
  why="High protein pasta salad is one of the top protein pasta pins on Pinterest right now because it solves the lunch problem: one bowl, no reheating, and it tastes better after a night in the fridge. A normal pasta salad is mostly pasta and mayonnaise, so protein stays low. This one uses protein pasta, 300g of chicken and a blended cottage cheese and Greek yogurt dressing, reaching 50g protein per serving in 20 minutes with two portions from one bowl.",
  tips="Cook the pasta just to al dente and rinse it cold - soft pasta turns to mush once the dressing goes on, and warm pasta melts the yogurt dressing thin. Blend the cottage cheese completely smooth or the dressing stays lumpy. If you are meal prepping, hold back a third of the dressing and stir it through before eating, because the pasta drinks up sauce overnight and can look dry by day two.",
  storage="This pasta salad is made for the fridge: keep it covered for up to 3 days and eat it cold straight from the box, no reheating needed. The baby spinach softens after the first day, so stir in a fresh handful before serving if you want it bright. It does not freeze well - the yogurt dressing splits and the cucumber goes watery - so make two portions at a time and finish them within 3 days."),
 "chicken-burrito-bowl-high-protein": dict(
  why="The chicken burrito bowl is the top chicken bowl pin on Pinterest right now, and the cilantro lime search chip shows exactly why: it is the burrito-shop order everyone already loves, eaten with a spoon. A takeaway version hides very little chicken under a mountain of rice and sour cream. This bowl flips the ratio - 150g of spiced grilled chicken, black beans, Greek yogurt crema instead of sour cream and a full section of romaine, tomatoes and avocado - reaching 58g protein in 30 minutes while keeping every flavour that makes the original work.",
  tips="Rest the chicken before slicing so the juices stay in the meat, and slice it thick so it stays juicy over the rice. Rinse the black beans well or the canning liquid turns the bowl grey and salty. Add the cheddar while the chicken and rice are still hot so it melts into them, and keep the romaine and avocado cold until the last second - warm lettuce and brown avocado are where burrito bowls go sad.",
  storage="Meal prep the sliced chicken, cilantro lime rice, black beans and sweetcorn together for up to 3 days in the fridge, and keep the romaine, cherry tomatoes, red onion, cheddar and yogurt crema in a separate box. Cut the avocado fresh when you eat. Reheat the chicken and rice until steaming, then build the bowl with the cold toppings so the warm-cool contrast survives. The chicken, rice and beans freeze well for up to 2 months; the yogurt crema and salad do not."),
"ground-turkey-sweet-potato-skillet": dict(
  why="Ground turkey sweet potato skillet is right there in the Pinterest ground turkey search suggestions, because it is the rare meal-prep dinner that needs one pan and no rice cooker. Ground turkey on its own can be bland and dry, which is why most people abandon it. Here it browns hard in the same pan as paprika sweet potato cubes, gets smoky cumin and chilli, black beans for staying power and a melted cheddar lid, reaching 54g protein per serving in 30 minutes across two portions.",
  tips="Cut the sweet potato small and even, about 2cm cubes, so it cooks in the same time the turkey needs and browns instead of steaming. Do not stir the turkey for the first 3 to 4 minutes - the browned crust is where the flavour lives, and lean turkey needs that help. Add the spinach off the fiercest heat and fold it in gently, or it releases water and thins the whole skillet.",
  storage="This skillet is built for meal prep: divide it into two boxes, keep it in the fridge for up to 3 days and reheat until steaming, with a spoon of water if the sweet potato looks dry. Keep the Greek yogurt in a separate small pot and add it cold after reheating, because hot yogurt splits and turns grainy. The turkey, sweet potato and bean base freezes well for up to 2 months; add fresh spinach and yogurt after thawing if you can."),
 "smash-burger-tacos-high-protein": dict(
  why="A smash burger and a taco had a baby, and it turned out to be perfect gym food. Pressing 350g of lean ground beef straight onto flour tortillas gives you crispy, lacy beef edges in every bite, melted cheddar, sharp pickles and a tangy Greek-yogurt burger sauce — 40g protein and 560 calories per serving in 20 minutes. It eats like takeaway night, but the numbers behave like a meal plan.",
  tips="Spread the beef right to the tortilla edges in a thin layer; thick patches steam instead of crisping. Get the pan properly hot before the tortilla goes in meat-side down, press hard for 10 seconds, then leave it alone for 2 to 3 minutes so the crust can form. Add the lettuce, pickles and sauce only after flipping, so the cold crunch stays cold against the hot beef.",
  storage="These are best eaten straight from the pan, because the tortilla softens as it sits. If you must prep ahead, keep the cooked beef tortillas, burger sauce, lettuce and pickles in separate boxes in the fridge for up to 2 days. Re-crisp the beef side in a dry hot pan for a minute before adding the cold toppings and sauce fresh."),
 "cottage-cheese-alfredo-pasta-with-chicken": dict(
  why="Alfredo usually means a cup of heavy cream and a protein number that does not justify it. Here 180g of blended cottage cheese does the cream's job: silky, tangy and completely smooth once it hits the blender. With 240g chicken breast, fettuccine, spinach and parmesan, each serving lands at 58g protein and 620 calories in 30 minutes — proper comfort pasta that still fits a training day.",
  tips="Save a full cup of the starchy pasta water before draining; it is what turns blended cottage cheese into a glossy sauce instead of a thick paste. Blend the cottage cheese with the lemon juice until no curds remain, and keep the pan on low heat when the sauce goes in — boiling it can make it grainy. Wilt the spinach in the pasta pan at the very end so it stays bright green.",
  storage="Keep leftovers in the fridge for up to 3 days; the sauce thickens as it cools, which is normal. Reheat gently in a pan on low heat with a splash of milk or water, stirring until it turns silky again, and avoid a hard microwave blast that can split the sauce. Freeze portions without the spinach for up to 1 month and add fresh spinach when reheating."),
 "greek-yogurt-butter-chicken": dict(
  why="Butter chicken is the takeaway order most gym guys quietly miss. This version keeps the creamy tomato sauce, garam masala warmth and butter richness, but swaps the cream for 150g Greek yogurt, so 350g chicken breast over basmati rice gives 58g protein and 640 calories per serving in 30 minutes. Same orange, glossy sauce, same comfort — numbers you do not have to apologise for.",
  tips="Even a 10-minute yogurt marinade makes the chicken noticeably more tender, so coat it before you chop the onion. Sear the chicken until golden but let it finish cooking in the sauce, and stir the remaining yogurt in off the boil on low heat — a rolling boil can split it. A teaspoon of honey and the lemon juice at the end balance the tomato acidity.",
  storage="This one actually improves overnight as the spices settle into the sauce. Keep chicken, sauce and rice together or separate in the fridge for up to 3 days, and reheat gently on the stove or in the microwave at medium power so the yogurt sauce stays smooth. Freeze the chicken and sauce without rice for up to 2 months; cook fresh basmati when you thaw it."),
 "high-protein-taco-salad-bowl": dict(
  why="Taco flavour usually arrives with a shell that shatters and a salad that is mostly decoration. This bowl flips it: 120g taco-seasoned chicken, black beans, sweet corn, avocado, cheddar and crushed tortilla chips over crisp romaine, finished with a yogurt-lime drizzle instead of ranch. That is 50g protein and 600 calories in 20 minutes, with crunch in every forkful.",
  tips="Dice the chicken small so the taco seasoning coats more surface and it cooks golden in 5 to 6 minutes. Build the bowl in sections over the romaine rather than tossing everything, so the lettuce stays crisp and each bite tastes different. Crush the tortilla chips and add the avocado and drizzle at the very end — they are the crunch and cream, and both fade if they sit.",
  storage="For meal prep, keep the cooked chicken, beans and corn in one box and the romaine, tomatoes, cheddar and yogurt-lime drizzle in separate containers for up to 3 days. Reheat only the chicken mixture, then build the bowl over the cold salad. Add avocado and tortilla chips fresh at serving; both go soft and brown in storage."),
 "miso-salmon-rice-bowl": dict(
  why="Miso is the cheat code for salmon that tastes like a restaurant made it. A thick glaze of white miso, honey, soy and sesame caramelises on a 160g salmon fillet, and a jammy egg plus edamame push the bowl to 46g protein and 700 calories in 25 minutes. Sweet, savoury, rich and fresh at once — this is the bowl that makes a plain rice dinner feel like a treat.",
  tips="Cook the egg for exactly 6 and a half minutes, then straight into cold water; one minute more and the jammy yolk turns chalky. Cook the salmon skin-side down in a dry non-stick pan and brush the second half of the glaze on while it rests, so the sugars shine instead of burning. Warm the edamame only in the last minute so it stays bright green.",
  storage="Salmon is best fresh, but leftovers keep in the fridge for up to 2 days with the rice and edamame; keep spring onions, sesame seeds and pickled ginger separate and add them at serving. Reheat gently in a covered pan on low heat with a spoon of water, or eat the salmon cold flaked over warm rice. Do not freeze the cooked egg — boil a fresh one instead."),
"ground-beef-taco-bowl-high-protein": dict(
  why="The ground beef taco bowl is one of the top ground beef bowl pins on Pinterest right now, because it is taco night rebuilt for people who train. A takeaway taco bowl usually means a mountain of rice, a sprinkle of beef and sour cream doing the heavy lifting. This version flips the ratio: 180g of crispy seasoned lean beef, black beans, Greek yogurt crema instead of sour cream and proper sections of corn, salsa, romaine and avocado, reaching 54g protein in 25 minutes while tasting exactly like the original.",
  tips="Do not stir the beef for the first 3 to 4 minutes, because the browned crust is where taco flavour actually lives and lean beef needs that help. Rinse the black beans well or the canning liquid turns the rice grey. Salt the tomato salsa a few minutes before serving so it releases its juice, then spoon it over with that juice - it seasons the rice underneath better than any sauce. Keep the romaine and avocado cold until the last second for the warm-cool contrast.",
  storage="Meal prep the seasoned beef, rice, black beans and sweetcorn together for up to 3 days in the fridge, and keep the romaine, tomato salsa, cheddar and yogurt crema in a separate box. Cut the avocado fresh when you eat, because it browns within hours. Reheat the beef and rice until steaming, ideally crisping the beef edges in a dry pan for two minutes, then build the bowl with the cold toppings. The beef, rice and bean base freezes well for up to 2 months."),
"buffalo-chicken-mac-and-cheese": dict(
  why="High protein mac and cheese and buffalo chicken pasta are both all over the protein pasta search on Pinterest right now, and this skillet combines the two ideas that actually work. Regular mac and cheese is a side dish pretending to be dinner. Here 300g of buffalo-sauced chicken strips sit on top of a cottage cheese and cheddar sauce that coats every elbow, with crispy turkey bacon bits and celery crunch for the full wings-and-ranch experience, reaching 58g protein per serving in 30 minutes across two portions.",
  tips="Blend the cottage cheese until it is completely smooth before it meets the pan, because any remaining curds stay visible in the finished sauce. Keep the sauce off a hard boil once the cheese blend goes in or it splits and turns grainy. Save more pasta water than you think you need: mac and cheese sauce thickens as it sits, and a splash of hot pasta water brings it back to glossy in seconds, especially when you reheat the second portion.",
  storage="This mac and cheese meal preps well for up to 3 days in the fridge, and the buffalo flavour deepens overnight. Reheat it gently with a splash of milk or water, stirring halfway, so the cottage cheese sauce loosens instead of clumping, and add a fresh drizzle of hot sauce after reheating because the heat mellows in the fridge. Keep the celery and spring onions separate and scatter them on fresh for crunch. Freezing is not ideal because the creamy sauce can split when thawed."),
 "sheet-pan-chicken-fajitas": dict(
  why="Sheet pan chicken fajitas keep trending on Pinterest because they solve the weeknight problem gym guys actually have: a high-protein dinner with almost no washing up. Restaurant fajitas hide a lot of oil and a small amount of chicken under a mountain of peppers. This version uses 340g of chicken breast across two servings, adds black beans to every tortilla and swaps sour cream for lime Greek yogurt, reaching 54g protein per serving in 30 minutes while the oven does the work.",
  tips="Spread the peppers and onion in one layer with gaps between the pieces, because crowded vegetables steam instead of charring and you lose the blistered edges that make fajitas taste like fajitas. Slice the chicken only after a 5-minute rest, and cut it thick so the strips stay juicy. Warm the tortillas properly - a cold tortilla cracks and makes the whole meal feel like a compromise.",
  storage="Store the sliced chicken, peppers, onion and black beans together in the fridge for up to 3 days, and keep the tortillas and lime yogurt separate. Reheat the chicken and vegetables in a hot pan for 3 to 4 minutes so the pepper edges crisp again instead of going soft in the microwave. The chicken, pepper and bean mixture freezes well for up to 2 months; warm fresh tortillas and make the yogurt drizzle when you serve."),
"garlic-butter-chicken-bites-bowl": dict(
  why="Garlic butter chicken bites are one of the most saved chicken ideas on Pinterest right now, and for good reason: bite-size chicken means more golden crust in every mouthful than a whole breast ever gives you. This bowl keeps the butter honest at 15g, adds soy and honey for a glossy savoury-sweet glaze, and pairs 170g of chicken with jasmine rice and broccoli to reach 54g protein in 20 minutes - a proper gym dinner that tastes like takeout.",
  tips="Pat the chicken cubes completely dry before they hit the pan, because surface moisture is what stops the crust forming. Do not move the pieces for the first 3 to 4 minutes. Add the garlic only after the heat drops and give it 30 seconds - garlic cooked hard in butter goes bitter fast. Spoon the pan sauce over the rice, not just the chicken, so none of the flavour is left behind.",
  storage="This bowl meal preps well for up to 3 days in the fridge with the chicken, rice and broccoli together. Reheat it covered with a splash of water so the rice steams and the garlic butter sauce loosens instead of clumping. The chicken bites and rice freeze well for up to 2 months, but add fresh broccoli when you serve because frozen-then-reheated broccoli goes soft and dull."),
"leftover-turkey-fried-rice": dict(
  why="Every Christmas fridge has the same two things on December 25: a plate of leftover turkey and a box of cold rice nobody knows what to do with. Together they are the best high-protein meal of the whole holiday. Cold rice fries better than fresh rice, shredded turkey crisps at the edges in minutes, and one egg plus peas take the bowl to 50g protein in 15 minutes. It tastes like takeaway fried rice, costs almost nothing, and saves the most expensive leftovers of the year from the bin.",
  tips="Use rice that is properly cold and break up every clump before it hits the pan, because clumps steam instead of frying. Do not stir the rice for the first 2 minutes - the toasted bottom layer is the flavour. Add the soy sauce around the hot edge of the pan so it sizzles instead of soaking one spot, and keep the sesame oil for off the heat or its flavour disappears. If your turkey is dry breast meat, add a splash of water with the peas so it steams back to juicy.",
  storage="Eat it fresh if you can, because fried rice is at its best straight from the pan. Leftovers keep in the fridge for up to 2 days - remember the turkey was already cooked once, so do not stretch it further. Reheat in a hot pan with a splash of water until steaming hot all the way through, and only reheat it once. Do not freeze this one; the egg and peas lose their texture and the turkey dries out."),
"mediterranean-chicken-rice-bowl": dict(
  why="Mediterranean chicken rice bowls keep showing up in the meal prep search on Pinterest because they solve the gym-food boredom problem without any strange ingredients. Warm shawarma spices, yellow turmeric rice, crispy potato wedges and a cold cucumber tomato salad give you four different flavours in one bowl, and swapping the usual white sauce for garlic Greek yogurt takes it to 55g protein in 30 minutes. It eats like a takeaway shawarma plate, but the numbers are honest gym numbers.",
  tips="Let the chicken strips sit undisturbed in the hot pan for the first few minutes so the spice crust chars properly - stirring early steams the spices off. Cut the potato wedges evenly or the thin ones burn before the thick ones crisp. Grate the garlic for the yogurt sauce instead of chopping it, so it melts through the sauce instead of landing in raw chunks. Salt the salad only at the end, or the cucumber releases its water and floods the rice.",
  storage="This bowl meal preps well for up to 3 days if you keep the parts separate: chicken, rice and potatoes together, salad and garlic yogurt in their own boxes. Reheat the chicken, rice and potatoes in a hot oven or air fryer for 6 to 8 minutes so the wedges crisp again instead of going soft in the microwave, then add the cold salad and sauce fresh. The cooked chicken and rice freeze well for up to 2 months, but do not freeze the salad or yogurt sauce."),
 # batch 5 (final) — 2026-12-26 audit
 "teriyaki-chicken-rice-bowl": dict(
  why="Teriyaki chicken is the takeaway bowl most people already order, so the gym version does not need to convince you twice. Here 180g of seared chicken breast gets a glossy homemade glaze of soy, honey, rice vinegar, garlic and ginger over jasmine rice, with broccoli and shredded carrots for crunch. That is 48g protein and 620 calories in 25 minutes, sweet and savoury in every bite, with none of the hidden sugar a bottled sauce brings.",
  tips="Make the glaze before the chicken touches the pan, because once the pan is hot everything moves fast. Rest the chicken a full 3 minutes before slicing, and let the glaze bubble in the same pan so it picks up the browned bits. Stir the cornstarch slurry in last and stop the moment the sauce coats a spoon - one minute too long and it turns gluey instead of glossy.",
  storage="Meal prep the sliced chicken, rice and broccoli together for up to 3 days in the fridge, and keep the shredded carrots, sesame seeds and spring onions separate for crunch. Reheat with a spoon of water until steaming so the glaze loosens and shines again. The chicken and rice freeze well for up to 2 months; add fresh carrots and spring onions after thawing."),
 "high-protein-breakfast-burrito": dict(
  why="A breakfast burrito that only has eggs in it will not hold a gym guy until lunch. This one stacks 3 eggs with 80g of diced chicken, black beans, melted cheddar, red pepper and spinach in a toasted flour tortilla, finished with a Greek yogurt and hot sauce drizzle instead of sour cream. That is 50g protein and 640 calories in 20 minutes - hot, handheld, and filling enough that the mid-morning snack stops calling your name.",
  tips="Warm the chicken and beans first, because cold filling is why homemade burritos taste flat. Take the eggs off the heat while they still look slightly soft; they finish cooking inside the hot tortilla. Warm the tortilla 20 seconds a side so it folds without cracking, and always toast the rolled burrito seam-side down for a minute so it seals shut and crisps.",
  storage="Wrap the toasted burrito tightly in foil and refrigerate for up to 3 days, or freeze for up to 1 month. Reheat from the fridge in a 180C oven or air fryer for 8 to 10 minutes still wrapped, then unwrap for 2 minutes to re-crisp the tortilla; from frozen, add 10 minutes. The microwave works in 90 seconds but softens the outside, so the oven is worth it when you have time."),
 "korean-ground-beef-rice-bowl": dict(
  why="Korean ground beef is bibimbap energy without the hour of separate vegetable prep. Here 160g of lean ground beef crisps in a hot pan, then drinks up a gochujang, soy and honey glaze over jasmine rice, with kimchi, carrots, cucumber and a fried egg on top. That is 50g protein and 640 calories in 20 minutes - sweet, salty, a little heat at the end, and the runny yolk turns into a second sauce when you break it.",
  tips="Leave the beef completely alone for the first 3 to 4 minutes in the hot pan; that untouched time is where the crispy caramelised edges come from, and stirring early just steams it grey. Pour the sauce in only after the beef is browned, and let it bubble until glossy. Keep the kimchi, carrots and cucumber cold and add them at the end so the bowl keeps its hot-cold contrast.",
  storage="Meal prep the glazed beef and rice together for up to 3 days in the fridge, and keep the kimchi, carrots and cucumber in a separate box. Reheat the beef and rice until steaming, ideally crisping the beef edges in a dry pan for 2 minutes, then fry a fresh egg on top - a reheated fried egg loses the runny yolk that makes this bowl. The beef and rice freeze well for up to 2 months."),
 "sesame-chicken-rice-bowl": dict(
  why="Sesame chicken is the Chinese takeaway order everyone misses on a training diet: crispy bites under a sticky, glossy sauce with sesame seeds over rice. This version keeps the crunch with a thin cornstarch coating crisped in a pan instead of a deep fryer, then tosses 170g of chicken in a soy, honey and sesame glaze with broccoli and carrots. That is 50g protein and 610 calories in 25 minutes, and it still eats like the takeaway.",
  tips="Coat every chicken piece lightly in cornstarch and give them space in one layer; a crowded pan steams the coating soft instead of crisping it. Pour the glaze over only once the chicken is golden, bubble it for 30 seconds, then add the slurry and toss constantly until thick and sticky. Shower the sesame seeds on while the glaze is still wet so they actually stick.",
  storage="This one is best fresh, while the coating is crisp. For meal prep, keep the chicken, rice and broccoli together for up to 2 days and the carrots and spring onions separate. Reheat in a hot pan or air fryer for a few minutes to bring back some crispness - the microwave softens the coating. The glazed chicken does not freeze well because the sauce turns watery on thawing."),
 "chipotle-chicken-rice-bowl": dict(
  why="The chipotle chicken rice bowl is the burrito-shop order rebuilt at home: smoky chipotle-marinated chicken over cilantro-lime rice with black beans, sweet corn, avocado, tomatoes, lettuce and a cool Greek yogurt drizzle. With 190g of chicken breast it reaches 52g protein and 640 calories in 30 minutes, and every bite gets smoky, fresh and creamy at once - which is exactly why this bowl never feels like diet food.",
  tips="Even 10 minutes in the chipotle and adobo marinade while you prep gives the chicken its deep-red smoky flavour, so coat it first. Rest the chicken 3 minutes before slicing, and warm the beans and corn in the same pan to scrape up the chipotle bits left behind - that residue is free flavour. Stir the lime and coriander through the rice while it is warm so it absorbs instead of sitting on top.",
  storage="Meal prep the sliced chicken, cilantro-lime rice, black beans and corn together for up to 3 days in the fridge, and keep the lettuce, tomatoes and yogurt drizzle in a separate box. Cut the avocado fresh when you eat, because it browns within hours. Reheat the chicken and rice until steaming, then build the bowl with the cold toppings. The chicken, rice and beans freeze well for up to 2 months."),
"honey-garlic-chicken-bowl": dict(
  why="Honey garlic chicken keeps showing up at the top of the high-protein dinner search because it solves the oldest gym-food problem: plain chicken breast is boring. A two-tablespoon honey and soy glaze, thickened until it shines, turns the same chicken into something sticky and takeaway-like, while jasmine rice and fresh parsley keep the bowl balanced. With 170g of chicken breast doing the heavy lifting, it reaches 56g protein in 25 minutes without a single strange ingredient.",
  tips="Keep the heat low once the honey goes in, because honey scorches fast and burnt honey turns bitter and dark. Add the cornflour slurry a little at a time - the sauce thickens in seconds and you can always add more, but you cannot thin it back without diluting the flavour. If you like heat, a pinch of chilli flakes in the glaze turns this into a hot honey garlic bowl without changing the protein numbers at all.",
  storage="This bowl meal preps well for up to 3 days in the fridge, and the glaze keeps the chicken moist when reheated. Store the rice and chicken together, but keep the parsley separate to add fresh. Reheat in a pan or microwave with a splash of water until steaming hot, which loosens the glaze back to glossy. The cooked chicken and rice freeze well for up to 2 months; add fresh parsley after reheating so it still looks and tastes fresh."),
"creamy-cajun-chicken-pasta": dict(
  why="Creamy Cajun chicken pasta is the meal prep answer for people who are tired of chicken and rice. The Cajun spice crust on the chicken, sweet peppers and a sauce that actually coats the penne make it taste like a restaurant plate, while 300g of chicken breast and a blended cottage cheese sauce quietly take each serving to 62g protein in 30 minutes. It reheats better than most pasta, which is exactly why it keeps getting saved as a weekly meal prep bowl.",
  tips="Blend the cottage cheese until it is completely smooth before it meets the pan, because any lumps stay lumpy in the finished sauce. Keep the sauce off a hard boil once the dairy goes in - gentle heat and hot pasta water are enough, and boiling is what makes yogurt-based sauces split. Taste your Cajun seasoning first: blends vary a lot in salt and heat, so adjust the extra salt at the end rather than at the start.",
  storage="This pasta meal preps for up to 3 days in the fridge, and the Cajun flavour settles into the sauce overnight. The penne will drink up some sauce as it sits, so reheat each portion with a splash of milk or water, covered, until steaming hot, then stir well to bring the creaminess back. Add the parsley fresh after reheating. It can be frozen for up to 2 months, but the peppers soften a lot, so fridge meal prep is where this one shines."),
"coconut-chicken-rice-bowl": dict(
  why="Coconut chicken keeps ranking in the high-protein dinner search because it tastes like a takeaway curry while still portioning like gym food. This bowl pairs a crispy panko chicken cutlet with a light coconut curry sauce, carrot, potato and yellow pepper over jasmine rice, so every bite has crunch, creaminess and sweetness together. With 170g of chicken breast at the centre, it reaches 54g protein in 30 minutes without needing a long ingredient list.",
  tips="Keep the sauce beside the chicken, not over it, until the moment you eat - pouring coconut curry over the panko early turns the crisp crust soft. Press the panko on firmly and let the coated chicken sit for 2 minutes before it hits the pan, which helps the crumb stay attached when you turn it. If your curry powder is mild, a pinch of chilli flakes in the sauce lifts the whole bowl without changing the protein numbers.",
  storage="For meal prep, store the rice and coconut curry sauce together but keep the crispy chicken in a separate container for up to 3 days in the fridge. Reheat the sauce and rice until steaming hot, and re-crisp the chicken in a hot dry pan or air fryer for 3 to 4 minutes so the crumb comes back. Add the sesame seeds and spring onion fresh after reheating. The sauce and rice freeze well for up to 2 months; freeze the cooked chicken separately and re-crisp it from thawed."),
"garlic-parmesan-chicken-pasta": dict(
  why="Garlic parmesan chicken pasta is the meal prep bowl for people who are tired of chicken and rice. The garlicky, cheesy sauce coats every piece of pasta, the sliced grilled chicken on top makes it feel like a restaurant plate, and 300g of chicken breast with a blended cottage cheese sauce quietly takes each serving to 60g protein in 30 minutes. It reheats better than most creamy pasta, which is exactly why it keeps getting saved as a weekly meal prep dinner.",
  tips="Blend the cottage cheese until it is completely smooth before it meets the pan, because any lumps stay lumpy in the finished sauce. Cook the garlic low and brief - 30 seconds is enough, and browned garlic will make the whole sauce taste bitter. Grate the parmesan finely so it melts into the sauce instead of clumping, and save the shavings for the top where they stay visible.",
  storage="This pasta meal preps for up to 3 days in the fridge, and the garlic parmesan flavour settles into the sauce overnight. The pasta will drink up some sauce as it sits, so reheat each portion with a splash of milk or water, covered, until steaming hot, then stir well to bring the creaminess back. Add the chives and parmesan shavings fresh after reheating. It can be frozen for up to 2 months, but the sauce is at its silkiest from fridge meal prep."),
"chicken-shawarma-bowl": dict(
  why="A chicken shawarma bowl gives you the wrap-shop flavours - warm cumin, paprika and cinnamon on charred chicken, cold garlic yogurt, crunchy cucumber and tomato - in a bowl that portions like gym food. With 170g of chicken breast plus Greek yogurt in the sauce, it reaches 56g protein in 30 minutes, and the turmeric rice underneath soaks up every bit of spiced pan juice. It is the bowl to make when plain chicken and rice has started to feel like a punishment.",
  tips="Slice the chicken into strips before it meets the spices, not after cooking, so every strip gets coated and chars on more sides. Keep the pan hot and the chicken in one layer; crowded strips steam and the spices turn muddy instead of toasting. If your cinnamon is fresh and strong, use a scant quarter teaspoon - it should sit in the background as warmth, never taste like dessert.",
  storage="This bowl meal preps well for up to 3 days if you keep the parts separate: chicken and turmeric rice in one container, cucumber, tomato and red onion in another, and the garlic yogurt in a small pot. Reheat the chicken and rice until steaming hot, then add the cold salad and sauce fresh so the crunch and contrast survive. The cooked chicken also freezes for up to 2 months; thaw it in the fridge and reheat it in a hot pan to bring back the charred edges."),
"egg-roll-in-a-bowl": dict(
  why="Egg roll in a bowl is the meal prep answer for people who love takeaway flavours but not takeaway macros. You get the savoury turkey, cabbage, carrot, ginger and sesame of an egg roll filling, cooked in one pan in 20 minutes, with 500g of lean ground turkey taking each of the two servings to 50g protein. There is no wrapper, no deep frying and almost no chopping if you buy the cabbage pre-shredded, which is exactly why it keeps getting saved.",
  tips="Use the widest pan you have, because cabbage needs room to wilt in the heat instead of steaming in a pile. Add the soy sauce around the edges of the hot pan rather than straight onto the cabbage, so it sizzles and coats everything instead of pooling at the bottom. If your turkey is very lean, the teaspoon of olive oil at the start is what lets it brown properly instead of sticking and tearing.",
  storage="This is one of the best fridge meal preps on the site: it keeps for up to 3 days and the ginger and sesame flavour settles into the cabbage overnight. The cabbage softens a little more each day, so if crunch matters to you, cook it for 3 minutes instead of 4 when you know it is for meal prep. Reheat until steaming hot and add fresh spring onion and sesame seeds after reheating. It freezes for up to 2 months, though the cabbage will be softer after thawing."),
"crispy-chicken-sweet-potato-bowl": dict(
  why="A crispy chicken sweet potato bowl is the answer when grilled chicken and rice has gone flat but you still need real numbers. Panko gives the chicken a proper crunch without deep frying, roasted sweet potato brings caramelised sweetness and slow carbs, and 170g of chicken breast takes the bowl to 54g protein in 30 minutes. The lemony greens and cherry tomatoes keep it tasting fresh instead of heavy, which is why this combination keeps getting saved.",
  tips="Cut the chicken into thick strips, not thin ones - thin strips dry out before the panko browns. Press the crumbs on with your palm so they stick, and let the coated strips sit for 5 minutes while the sweet potato roasts; that short rest helps the crust set. Spread the sweet potato in one layer with space between the chunks, because crowded sweet potato steams and goes soft instead of caramelising at the edges.",
  storage="The sweet potato and greens keep well, but crispy chicken is best eaten fresh. For meal prep up to 2 days, store the roasted sweet potato and chicken in one container and the greens and tomatoes separately, then reheat the chicken and sweet potato in a hot oven or air fryer for 6 to 8 minutes to bring the crunch back - a microwave will make the crust soft. Add the lemon juice to the greens only when you serve. The cooked chicken freezes for up to 2 months; reheat it from thawed in a hot oven so the panko crisps again."),
"steak-fajita-rice-bowl": dict(
  why="A steak fajita rice bowl gives you the sizzling fajita flavours - charred beef strips, sweet peppers, onion, smoked paprika, cumin and lime - in a bowl that portions cleanly for training days. With 400g of lean steak across two servings it reaches 56g protein in 30 minutes, and the white rice underneath catches every bit of spiced pan juice. It is the bowl to make when chicken has started to feel like homework and you want dinner to taste like a treat.",
  tips="Slice the steak into strips before it meets the pan, and pat them dry first - wet beef steams instead of searing. Get the pan properly hot and cook the strips in one layer; if your pan is small, do the beef in two batches rather than crowding it. Add the lime juice in two stages, half in the marinade and half at the end, so you get both depth and a fresh, bright finish.",
  storage="This bowl meal preps well for up to 3 days: keep the steak, peppers and onion in one container and the rice in another, or side by side in the same box like the photo. Reheat until steaming hot, ideally in a hot pan for 2 to 3 minutes so the beef edges crisp again instead of going rubbery in a microwave. Add the coriander, sesame seeds and a fresh squeeze of lime after reheating. The cooked steak and peppers freeze for up to 2 months; thaw in the fridge and reheat in a hot pan."),
"marry-me-salmon": dict(
  why="Marry me salmon works because salmon and a creamy sun-dried tomato sauce were made for each other: the fish is rich and flaky, the sauce is garlicky, sweet from the tomatoes and salty from Parmesan, and fresh spinach on top stops the whole bowl feeling heavy. Two 180g fillets give you 46g protein per serving in 25 minutes, with omega-3 fats chicken cannot offer. It is the high-protein dinner to cook when plain grilled fish sounds like a punishment.",
  tips="Buy fillets of even thickness so both finish at the same time, and sear them hard on the first side only - that golden crust is flavour, and the gentle simmer in sauce finishes the centre. Drain the sun-dried tomatoes well or the sauce turns oily. If the sauce thickens too much, loosen it with a splash of stock; if it is thin, simmer it one minute longer before the salmon goes back in. Add the spinach at the very end so it stays bright green.",
  storage="Marry me salmon is best eaten fresh, but leftovers keep for up to 2 days in the fridge in a sealed container with the sauce spooned over the fish. Reheat very gently in a covered pan over low heat with a splash of water or stock until just warm - boiling the sauce will split the cream and toughen the salmon. Do not freeze the finished dish, because cream sauces separate and the spinach goes limp; freeze raw salmon fillets instead and make the sauce fresh."),
"ground-turkey-teriyaki-bowl": dict(
  why="A ground turkey teriyaki bowl is meal prep that does not taste like meal prep. Lean turkey crumbles brown fast and soak up the sweet-savoury teriyaki glaze, grated carrot and spring onion keep the colour and freshness, and white rice underneath catches the extra sauce. With 480g of turkey across two bowls it reaches 52g protein in 25 minutes, and ground turkey is usually cheaper than chicken breast, which matters when you are eating for muscle every single day.",
  tips="Do not use the leanest turkey you can find if you can avoid it - a little fat keeps the crumbles juicy and helps them brown. Get the pan hot and leave the turkey undisturbed for the first 3 minutes; that crust is where the flavour lives. Add the cornflour slurry only after the sauce is bubbling, and stop as soon as it turns glossy, because teriyaki sauce goes from shiny to sticky very quickly with honey in it.",
  storage="This bowl was built for meal prep and keeps for up to 4 days in the fridge: rice on one side, turkey and carrot on the other, spring onion added after reheating so they stay fresh. Reheat until steaming hot, with a teaspoon of water over the rice so it softens again. The cooked turkey and vegetables freeze for up to 2 months; thaw overnight in the fridge and reheat in a hot pan so the glaze shines again."),
"greek-yogurt-protein-bowl": dict(
  why="A Greek yogurt protein bowl is the sweet breakfast that still respects your macros. Thick 0% Greek yogurt gives you 43g protein for very few calories, strawberries and blackberries bring real sweetness and fibre, and a measured 40g of granola adds the crunch that makes it feel like a treat instead of a diet. It takes 10 minutes, needs no cooking, and works before training, after training, or as a high-protein dessert that kills the evening sweet craving.",
  tips="Use the thickest Greek yogurt you can find - if it pours like single cream it is not Greek yogurt and the protein will be far lower, so check the label for around 10g protein per 100g. Keep the granola measured, because an unmeasured handful can double the calories without adding much protein. Frozen berries work too: thaw them for 10 minutes and spoon the juice over the yogurt. Add the granola and honey only when you are about to eat.",
  storage="Assemble this bowl fresh if you can, but you can prep the base ahead: yogurt and berries keep together in a sealed container in the fridge for up to 2 days, and the berry juice will marble the yogurt purple, which tastes great. Keep granola and mint separate and add them at serving so the crunch and colour survive. Do not freeze the finished bowl - thawed yogurt turns grainy and watery, and the granola goes soft."),
"white-chicken-chili": dict(
  why="Creamy white chicken chili is the meal-prep dinner that eats like comfort food. Chicken breast and two cans of white beans stack the protein to 54g per serving, potato makes it a complete bowl with no rice to cook, and sweetcorn, lime and cilantro keep the creamy broth bright instead of heavy. It is the crockpot-style high-protein dinner everyone is saving on Pinterest this winter, made on the stovetop in 40 minutes so it fits a training day.",
  tips="Slow-cooker version: add everything except the beans, corn, cream cheese and toppings to the slow cooker and cook on low for 4 to 5 hours, then stir in the beans, corn and cream cheese for the final 30 minutes. On the stovetop, mash some beans into the broth for creaminess and keep the dairy off the boil. If you use Greek yogurt instead of cream cheese, stir it in off the heat. Taste for lime and salt at the end - both make a bigger difference than extra spice.",
  storage="White chicken chili is built for meal prep and keeps for up to 4 days in the fridge in sealed containers; the flavour honestly improves overnight as the cumin and lime settle into the beans. Reheat gently on the hob or in the microwave until steaming, adding a splash of stock if it has thickened. Freeze portions without the avocado for up to 2 months, thaw overnight in the fridge, and add fresh avocado, cilantro and lime when you serve."),
"high-protein-breakfast-casserole": dict(
  why="A high protein breakfast casserole solves the hardest meal of the day for gym guys: breakfast that is big, hot and high in protein without cooking every morning. Eggs and egg whites set the base, cottage cheese keeps the slices moist while pushing protein up, diced chicken makes it a real meal instead of a snack, and potato, pepper and spinach turn it into a complete plate. One 45-minute bake gives you 4 slices at 47g protein each, ready to reheat before training or work.",
  tips="Dice the potato small - 1cm cubes - so it cooks through in the same time as the eggs; big chunks stay hard in the middle. Leftover roast chicken or turkey works perfectly here and saves the cooking step. If you swap the chicken for cooked turkey sausage or ham, keep the total meat around 300g so the protein stays near 47g per slice. Let the dish rest 5 minutes before slicing, and reheat slices covered so the cheese softens instead of drying out.",
  storage="Cut the cooled casserole into 4 slices and store them in sealed containers in the fridge for up to 4 days; the flavour settles overnight and the slices reheat well. Microwave one slice for 90 seconds to 2 minutes until steaming hot in the centre, or warm it in a 170C (340F) oven for 10 minutes for crisper edges. Individual slices also freeze for up to 2 months - thaw overnight in the fridge before reheating so the eggs stay tender."),
"honey-garlic-beef-broccoli": dict(
  why="Honey garlic beef and broccoli is the takeout order gym guys actually crave, rebuilt as a proper high-protein dinner. Thin-sliced lean beef gives you 52g protein per bowl, broccoli adds volume and crunch for very few calories, and the honey, soy and garlic sauce delivers the glossy sweet-savoury flavour that makes plain beef and rice impossible to face. It cooks in one pan in 25 minutes, costs far less than ordering in, and the second bowl is tomorrow's lunch already made.",
  tips="Slice the beef against the grain and as thin as you can - partly freezing the steak for 20 minutes makes thin slicing much easier. The cornflour coating is what helps the sauce cling to every slice instead of sliding off into the rice, so do not skip it. Keep the pan properly hot and cook the beef in one layer; a crowded pan steams the meat grey instead of browning it. Add chilli flakes or sriracha to the sauce if you like sweet heat.",
  storage="Store the beef, broccoli and rice together in sealed containers in the fridge for up to 3 days; the sauce keeps the beef moist and the flavours deepen overnight. Reheat in the microwave for 2 minutes with a splash of water over the rice, or in a hot pan for 3 to 4 minutes until the sauce glosses up again. The beef and broccoli freeze well for up to 2 months without the rice - cook fresh rice when you serve for the best texture."),
"sticky-chicken-rice-bowl": dict(
  why="A sticky chicken rice bowl gives gym guys the takeout flavour they actually crave with numbers that still work: 54g protein per bowl from lean chicken breast, jasmine rice to refill training energy, and a honey-soy glaze that makes plain chicken impossible to get bored of. It cooks in one pan in 25 minutes, the sauce uses pantry staples, and the second bowl is a ready-made lunch that reheats with the glaze still glossy.",
  tips="Do not crowd the pan - chicken pieces touching each other steam grey instead of browning, so cook in two batches if your pan is small. The glaze thickens fast once the cornflour goes in, so have the rice bowls ready before that step. Swap honey for brown sugar if that is what you have, add sriracha for sweet heat, or stir frozen edamame through the rice for extra protein and colour without changing the cooking time.",
  storage="Store the chicken and rice together in sealed containers in the fridge for up to 3 days; the glaze keeps the chicken moist and the flavours deepen overnight. Reheat in the microwave for 2 minutes with a splash of water over the rice, or in a hot pan for 3 to 4 minutes until the sauce shines again. The glazed chicken freezes well for up to 2 months without the rice - cook fresh rice when you serve for the best texture."),
"high-protein-taco-pasta": dict(
  why="High protein taco pasta is comfort food rebuilt for training days: lean ground beef and black beans push each bowl to 56g protein, penne refills the carbs a hard session burns, and taco seasoning plus melted cheddar deliver the flavour that keeps a meal plan alive past week two. It cooks in 30 minutes with one pan and one pasta pot, costs little per serving, and the leftovers reheat like they were made fresh.",
  tips="Brown the beef properly before the vegetables go in - grey steamed mince makes the whole dish taste flat, while crisped edges carry the taco spices. Keep a mug of pasta water; a splash loosens the sauce so it coats the penne instead of clumping. Swap beef for ground turkey or chicken mince for a leaner bowl, add sweetcorn or jalapenos for a street-taco twist, and use high-protein pasta if you want the grams even higher.",
  storage="Store cooled taco pasta in sealed containers in the fridge for up to 3 days; the flavours meld overnight and it reheats beautifully. Microwave for 2 to 3 minutes with a splash of water stirred through, or warm in a covered pan over low heat for 5 minutes, adding the yogurt fresh after reheating. Portions freeze for up to 2 months - thaw overnight in the fridge and reheat until steaming hot throughout."),
}


def recipe_body(r):
    url = f"{BASE}/recipes/{r['slug']}/"
    schema = {"@context":"https://schema.org","@type":"Recipe","name":r["title"],
      "image":[f"{BASE}/assets/images/hero-{r['slug']}.jpg", f"{BASE}/assets/images/{r['img']}"],
      "description":r["desc"],"url":url,"mainEntityOfPage":url,"inLanguage":"en",
      "author":ORG,"publisher":ORG,
      "keywords":f"high protein recipe, {r['main']}, {r['base']}, {r['protein']}g protein, {total(r)} minute recipe, gym food, muscle gain",
      "datePublished":pub_date(r),"dateModified":mod_date(r),"prepTime":f"PT{r['prep']}M","cookTime":f"PT{r['cook']}M","totalTime":f"PT{total(r)}M",
      "recipeYield":f"{r['servings']} serving(s)","recipeCategory":r["cat"],
      "recipeIngredient":r["ingredients"],
      "recipeInstructions":[{"@type":"HowToStep","text":s} for s in r["steps"]],
      "nutrition":{"@type":"NutritionInformation","calories":f"{r['cal']} calories","proteinContent":f"{r['protein']} g","carbohydrateContent":f"{r['carbs']} g","fatContent":f"{r['fat']} g"}}
    ing = "".join(f"<li>{html.escape(i)}</li>" for i in r["ingredients"])
    steps = "".join(f"<li>{html.escape(s)}</li>" for s in r["steps"])
    pimg = {"Glass Meal Prep Containers":"meal-prep-containers","Non-Stick Frying Pan":"non-stick-pan","Large Non-Stick Pan":"non-stick-pan","Digital Kitchen Scale":"kitchen-scale","Cast Iron Skillet":"cast-iron-skillet","Baking Sheet Tray":"baking-sheet","Fish Spatula":"fish-spatula","Rice Cooker":"rice-cooker","Egg Cooker":"egg-cooker","Meal Prep Bowls":"meal-prep-bowls","Blender for Shakes":"blender","Personal Blender":"blender","Whey Protein Powder":"whey-protein","Glass Straws Set":"glass-straws","Air Fryer":"air-fryer","Tofu Press":"tofu-press"}
    prods = "".join(f"""<div class="product"><img src="/assets/products/{pimg[n]}.webp" width="600" height="400" alt="{html.escape(n)} for this high protein recipe" loading="lazy" decoding="async"><h3>{html.escape(n)}</h3><p>{html.escape(PROD_DESC.get(n, "A tool this recipe genuinely uses."))}</p><a class="btn small" href="{amz(q)}" rel="nofollow sponsored noopener" target="_blank">Check on Amazon</a></div>""" for n,q in r["products"])
    related = RELATED[r["slug"]]
    rel = "".join(f'<a class="rel-card" href="/recipes/{x["slug"]}/"><img src="/assets/images/thumb-{x["slug"]}.jpg" width="480" height="270" alt="{html.escape(x["title"])} - {x["protein"]}g protein" loading="lazy" decoding="async"><div><span class="tag">{meta_tag(x)}</span><span class="rel-title">{html.escape(x["title"])}</span></div></a>' for x in related)
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q,
                                  "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
                                 for q, a in recipe_faqs(r)]}
    crumb_schema = breadcrumb_schema([("Home", "/"), ("Recipes", "/recipes/"), (r["title"].split(" - ")[0], f"/recipes/{r['slug']}/")])
    u = UNIQUE_CONTENT.get(r["slug"], {})
    why_html = f"<p>{html.escape(u['why'])}</p>" if u.get("why") else f"""<p>If you train hard and still cook like an afterthought, this is the kind of meal that quietly fixes the problem. This bowl brings together {r['hero']}, and it does it in {total(r)} minutes from fridge to plate. There is nothing fancy here and nothing hard to find in a normal supermarket, which is the whole point. Gym food fails when it is complicated, not when it is simple, and a recipe you can cook on a tired weekday evening will always beat a perfect recipe you only make once.</p>
<p>The numbers are the reason it earns its place in a weekly routine. Each serving gives you about {r['protein']} grams of protein with {r['cal']} calories, {r['carbs']} grams of carbohydrates and {r['fat']} grams of fat. That is a serious protein target hit in a single bowl, with enough carbohydrates to actually fuel training instead of leaving you flat in the gym the next day. The {r['main']} does the heavy lifting, the {r['base']} keeps you full, and the vegetables are not decoration — they bring the volume that makes a high protein meal feel like a proper plate of food rather than a diet plate.</p>"""
    tips_html = f"<p>{html.escape(u['tips'])}</p>" if u.get("tips") else f"<p>First, do not skip the resting time for cooked protein. Two or three minutes off the heat keeps the juices in the meat instead of on the board, and it is the easiest upgrade in all of home cooking. Second, build the bowl in sections rather than mixing everything together; it looks better in photos, which matters if you are sharing it, and more importantly you get a different bite each time instead of one flat flavour. Third, if you are cooking this after an evening workout, get the base on first and let it cook while you shower — the whole meal is then ten minutes of assembly. Finally, double the protein portion when you cook, not the whole recipe. Leftover cooked {r['main']} in the fridge is tomorrow's lunch already half made.</p>"
    storage_html = f"<p>{html.escape(u['storage'])}</p>" if u.get("storage") else "<p>Store the components separately in airtight containers and they will keep for three to four days in the fridge. Keep sauces, avocado and leafy greens apart and add them fresh when you serve, because those are the parts that suffer in storage. To reheat, use a pan or a microwave at medium power and add a spoon of water to the base so it steams instead of drying out. This recipe also freezes well without the fresh toppings: freeze portions for up to two months, thaw overnight in the fridge, and rebuild the bowl with fresh greens and sauce the next day.</p>"
    body = f"""<article class="wrap"><div class="layout"><div class="article-col">
<p class="crumb"><a href="/">Home</a> / <a href="/recipes/">Recipes</a> / {html.escape(r['cat'])}</p>
<h1>{html.escape(r['title'])}</h1>
<p class="article-lede">{html.escape(r['desc'])}</p>
<p class="disclosure">This post may contain affiliate links. As an Amazon Associate, HealthyBiteHub earns from qualifying purchases — at no extra cost to you.</p>
<img class="hero-img" width="1200" height="675" fetchpriority="high" decoding="async" src="/assets/images/hero-{r['slug']}.jpg?v=2" alt="{html.escape(r['hero'].capitalize())} - {html.escape(r['title'])}">
<div class="facts"><div><strong>{r['prep']} min</strong><span>Prep</span></div><div><strong>{r['cook']} min</strong><span>Cook</span></div><div><strong>{total(r)} min</strong><span>Total</span></div><div><strong>{r['servings']}</strong><span>Servings</span></div><div><strong>{r['protein']}g</strong><span>Protein</span></div><div><strong>{r['cal']}</strong><span>Calories</span></div></div>
<p><a class="btn" href="https://www.pinterest.com/pin/create/button/?url={urllib.parse.quote(url, safe='')}&amp;media={urllib.parse.quote(BASE + '/assets/images/' + r['img'], safe='')}&amp;description={urllib.parse.quote(r['desc'])}" target="_blank" rel="noopener">📌 Save on Pinterest</a></p>
{article_features(r)}
<h2 id="why">Why this recipe works for gym guys</h2>
{why_html}
<h2 id="ingredients">Ingredients</h2>
<ul class="ingredients">{ing}</ul>
<p>A quick note on the ingredients before you start. Fresh {r['main']} makes a noticeable difference here, so buy the best you can afford and bring it to room temperature for fifteen minutes before cooking if you remember. Everything else is flexible. Frozen vegetables work fine, dried herbs can replace fresh ones at a third of the amount, and if your {r['base']} is already cooked from a previous meal prep session, you are even closer to the plate than the times above suggest. Seasoning is where most home gym meals go wrong — they are under-salted and under-spiced, then blamed on the recipe. Taste as you go and adjust at the end.</p>
<h2 id="steps">Step-by-step instructions</h2>
<ol class="steps">{steps}</ol>
<h2 id="tools">Tools that make this easier</h2>
<div class="products">{prods}</div>
<h2 id="tips">Tips for the best result</h2>
{tips_html}
<h2 id="storage">Storage and meal prep</h2>
{storage_html}
<h2 id="nutrition">Nutrition summary</h2>
<p>Per serving: approximately {r['cal']} calories, {r['protein']}g protein, {r['carbs']}g carbohydrates and {r['fat']}g fat. These are honest estimates based on the ingredients listed, and your exact numbers will move a little with brands and portion sizes. For muscle gain, this bowl works best as a main meal alongside two other protein-rich meals in the day. For fat loss, keep the protein and sauce exactly as written and serve a slightly smaller portion of the base — you stay full, which is what actually decides whether a plan survives the week.</p>
{article_end(r)}
<div class="ebook"><h2>Want the whole week planned for you?</h2><p>A full 7-day meal plan — breakfast, lunch and dinner, with the protein counted for every day (115–133g daily) and a weekly shopping list. No more standing at the fridge wondering what to eat.</p><p><span class="price">$9</span> one-time · instant PDF download</p><a class="btn" href="https://healthybitehub.gumroad.com/l/zqanks" target="_blank" rel="noopener">Get the 7-Day Meal Plan Ebook</a><p style="margin-top:14px">Want everything? <a href="https://healthybitehub.gumroad.com/l/gzoez" target="_blank" rel="noopener" style="color:#ffb37a;font-weight:700">Get all 4 ebooks in the Complete Bundle — $29 (save $26)</a></p></div>
<h2>More high-protein recipes like this</h2><div class="related">{rel}</div>
</div>{sidebar(r)}
</div>
{ld_json(schema)}{ld_json(faq_schema)}{ld_json(crumb_schema)}
</article>"""
    return body

def make_recipe_shopping_pdf(r, dst):
    """Unique 1-page A4 shopping list PDF for one recipe (its own ingredients).
    Rendered with Pillow (already a build dependency) so build.py needs no extra packages."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1240, 1754  # A4 at 150 dpi
    GREEN = (31, 66, 36); CREAM = (247, 242, 227); TERRA = (200, 90, 30)
    INK = (44, 51, 42); MUTED = (95, 106, 92)
    def font(bold, size):
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
        for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
            p = base + name
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
        return ImageFont.load_default()
    def wrap(draw, text, fnt, max_w):
        lines, cur = [], ""
        for word in text.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur); cur = word
        if cur:
            lines.append(cur)
        return lines
    img = Image.new("RGB", (W, H), (255, 253, 247))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 272], fill=GREEN)
    d.text((90, 48), "FREE SHOPPING LIST", font=font(True, 30), fill=TERRA)
    site = "healthybitehub.pages.dev"
    d.text((W - 90 - d.textlength(site, font=font(True, 30)), 48), site, font=font(True, 30), fill=TERRA)
    ty = 96
    for line in wrap(d, r["title"], font(True, 52), W - 180)[:2]:
        d.text((90, ty), line, font=font(True, 52), fill=CREAM)
        ty += 62
    d.text((90, ty + 4), f"Serves {r['servings']}  •  {r['protein']}g protein  •  {total(r)} min  •  {r['cal']} cal per serving",
           font=font(False, 30), fill=CREAM)
    y = 342
    d.text((90, y), "What to buy for this recipe", font=font(True, 38), fill=GREEN)
    y += 58
    d.line([90, y, W - 90, y], fill=TERRA, width=3)
    y += 36
    for item in r["ingredients"]:
        lines = wrap(d, item, font(False, 34), W - 260)
        d.rectangle([90, y + 4, 122, y + 36], outline=GREEN, width=3)
        for line in lines:
            d.text((150, y), line, font=font(False, 34), fill=INK)
            y += 44
        y += 22
    y += 18
    for line in wrap(d, "Quantities are for the recipe exactly as written. Check your pantry first for salt, oil and spices — you may already have them at home.", font(False, 28), W - 180):
        d.text((90, y), line, font=font(False, 28), fill=MUTED)
        y += 38
    foot1 = f"Full recipe: healthybitehub.pages.dev/recipes/{r['slug']}/"
    foot2 = "HealthyBiteHub — High protein recipes for gym guys"
    d.text(((W - d.textlength(foot1, font=font(False, 27))) / 2, H - 110), foot1, font=font(False, 27), fill=MUTED)
    d.text(((W - d.textlength(foot2, font=font(False, 27))) / 2, H - 68), foot2, font=font(False, 27), fill=MUTED)
    img.save(dst, "PDF", resolution=150.0)

def main():
    if os.path.exists(SITE): shutil.rmtree(SITE)
    os.makedirs(os.path.join(SITE, "assets/images"))
    os.makedirs(os.path.join(SITE, "assets/css"))
    # images (optimized for web to save bandwidth: resize + recompress)
    from PIL import Image as PILImage
    def opt_jpg(src, dst, max_w, q=78):
        im = PILImage.open(src).convert("RGB")
        if im.size[0] > max_w: im = im.resize((max_w, int(im.size[1]*max_w/im.size[0])), PILImage.LANCZOS)
        im.save(dst, quality=q, optimize=True)
    opt_jpg(os.path.join(IMG_SRC, "HealthyBiteHub-profile-pic.jpg"), os.path.join(SITE, "assets/images/logo.jpg"), 400, 82)
    # favicons (Google needs /favicon.ico + a square png multiple of 48px to show the logo in search)
    _logo = PILImage.open(os.path.join(IMG_SRC, "HealthyBiteHub-profile-pic.jpg")).convert("RGB")
    _logo.save(os.path.join(SITE, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    for _sz, _name in ((48, "favicon-48.png"), (192, "favicon-192.png"), (180, "apple-touch-icon.png")):
        _logo.resize((_sz, _sz), PILImage.LANCZOS).save(os.path.join(SITE, _name), optimize=True)
    # recipe hero images: 16:9, whole dish always visible. A plain 16:9 crop of a tall
    # portrait food photo cuts the top and bottom of the bowl, so instead: take the food
    # region (below any baked-in headline, above any brand line), put the whole region
    # on a blurred 16:9 background made from itself, centred. Bowl is never cut.
    def hero_crop(src, dst, slug):
        from PIL import ImageFilter, ImageEnhance
        im = PILImage.open(src).convert("RGB")
        W, H = im.size
        framed = "photo-framed" in os.path.basename(src)
        y0f, y1f = HERO_CROP.get(slug, (0.38, 0.97) if framed else (0.40, 0.94))
        y0 = int(H * y0f); y1 = int(H * y1f)
        region = im.crop((0, y0, W, y1))
        rw, rh = region.size
        ch = int(rw * 9 / 16)
        by0 = max(0, (rh - ch) // 2)
        bg = region.crop((0, by0, rw, by0 + ch)).resize((1200, 675), PILImage.LANCZOS)
        bg = bg.filter(ImageFilter.GaussianBlur(28))
        bg = ImageEnhance.Brightness(bg).enhance(0.85)
        fw = int(675 * rw / rh)
        fg = region.resize((fw, 675), PILImage.LANCZOS)
        out = bg.copy()
        out.paste(fg, ((1200 - fw) // 2, 0))
        out.save(dst, quality=78)
    for r in RECIPES:
        hero_crop(os.path.join(IMG_SRC, HERO_SRC[r["slug"]]), os.path.join(SITE, "assets/images", f"hero-{r['slug']}.jpg"), r["slug"])
    for r in RECIPES:  # small list/related thumbnails (homepage weight)
        opt_jpg(os.path.join(SITE, "assets/images", f"hero-{r['slug']}.jpg"),
                os.path.join(SITE, "assets/images", f"thumb-{r['slug']}.jpg"), 480, 72)
    for r in RECIPES: opt_jpg(os.path.join(IMG_SRC, r["img"]), os.path.join(SITE, "assets/images", r["img"]), 800)
    prod_src = os.path.join(ROOT, "product-img")
    os.makedirs(os.path.join(SITE, "assets/products"), exist_ok=True)
    if os.path.isdir(prod_src):
        for f in os.listdir(prod_src):
            if f.endswith(".webp"):
                im = PILImage.open(os.path.join(prod_src, f)).convert("RGB")
                if im.size[0] > 600: im = im.resize((600, int(im.size[1]*600/im.size[0])), PILImage.LANCZOS)
                im.save(os.path.join(SITE, "assets/products", f), "WEBP", quality=72)
    eb_src = os.path.join(ROOT, "ebook-covers")
    os.makedirs(os.path.join(SITE, "assets/ebooks"), exist_ok=True)
    if os.path.isdir(eb_src):
        for f in os.listdir(eb_src):
            if f.endswith(".jpg"):
                opt_jpg(os.path.join(eb_src, f), os.path.join(SITE, "assets/ebooks", f), 640, 75)
    # css
    open(os.path.join(SITE, "assets/css/style.css"), "w").write(CSS)
    # js (calculator + pagination)
    os.makedirs(os.path.join(SITE, "assets/js"), exist_ok=True)
    open(os.path.join(SITE, "assets/js/site.js"), "w").write(JS_CODE)
    # free shopping-list pdf (durable asset, copied in on every build)
    os.makedirs(os.path.join(SITE, "assets/downloads"), exist_ok=True)
    pdf_src = os.path.join(ROOT, "assets", "downloads", "high-protein-grocery-shopping-list.pdf")
    if os.path.exists(pdf_src):
        shutil.copy(pdf_src, os.path.join(SITE, "assets/downloads", "high-protein-grocery-shopping-list.pdf"))
    # unique per-recipe shopping list PDFs (article sidebar)
    for r in RECIPES:
        make_recipe_shopping_pdf(r, os.path.join(SITE, "assets/downloads", f"shopping-list-{r['slug']}.pdf"))
    # home
    rows = list_rows()
    home = f"""<section class="hero"><div class="wrap">
<img class="hero-logo" width="400" height="400" src="/assets/images/logo.jpg" alt="HealthyBiteHub logo">
<p class="eyebrow">High protein &middot; 15 &middot; 30 &middot; 45 minutes</p>
<h1>High Protein Recipes for Gym Guys</h1>
<p class="lede">Easy 15, 30 and 45 minute protein bowls, breakfasts, post-workout meals and meal prep — every recipe is a full article with tools, tips and nutrition, and every Pinterest pin links straight to its recipe page.</p>
<p class="credit">By HealthyBiteHub &middot; Easy gym food for muscle gain</p>
<div class="btn-row"><a class="btn" href="#recipes">Browse recipes</a> <a class="btn ghost" href="https://www.pinterest.com/HealthyBiteHub______9468/" target="_blank" rel="noopener">Follow on Pinterest</a></div></div></section>
<section class="recipes-section" id="recipes"><div class="wrap">
<div class="section-head"><h2>Latest recipes</h2><p>Fresh from the kitchen — every recipe is a full article with tools, tips and honest nutrition numbers.</p></div>
<div class="layout"><div class="list-col">{chips_html()}<div class="recipe-list" data-per-page="4">{rows}</div><div class="pagination"></div></div>{sidebar()}</div></div></section>
<section class="wrap section" id="shop">
<div class="section-head"><h2>The HealthyBiteHub Shop</h2><p>Free recipes are great. A full plan is faster. Ebooks, templates, trackers and printables — instant download, real protein numbers, nothing boring.</p></div>
<div class="shop-grid">
<div class="prod best"><img src="/assets/ebooks/bundle.jpg?v=2" width="640" height="360" loading="lazy" decoding="async" alt="The Complete HealthyBiteHub Bundle — all 4 ebooks"><div><span class="best-tag">Best value</span><h3>The Complete Bundle — All 4 Ebooks</h3><p>The 7-Day Plan, the 30-Day Plan, Recipe Pack Vol. 2 and the Meal Prep System. Everything, once.</p><p class="price-row"><span class="price">$29</span><span class="was">$55</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/gzoez" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/30day.jpg?v=2" width="640" height="360" loading="lazy" decoding="async" alt="30-Day High-Protein Meal Plan for Gym Guys ebook cover"><div><h3>30-Day Meal Plan</h3><p>A whole month planned: 4 weekly plans, 9 recipes and a twist system so nothing gets boring. 115–133g protein a day.</p><p class="price-row"><span class="price">$19</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/lvaljn" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/prep.jpg?v=2" width="640" height="360" loading="lazy" decoding="async" alt="Meal Prep System ebook cover"><div><h3>Meal Prep System</h3><p>Cook once, eat all week: a 45-minute weekly prep, 9 prep cards, storage and freezer guides, troubleshooting.</p><p class="price-row"><span class="price">$15</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/ydinc" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/vol2.jpg?v=2" width="640" height="360" loading="lazy" decoding="async" alt="Recipe Pack Vol. 2 — 20 new high-protein recipes ebook cover"><div><h3>Recipe Pack Vol. 2</h3><p>20 new trending recipes — hot honey salmon, smash burger tacos, protein ramen — up to 64g protein per meal.</p><p class="price-row"><span class="price">$12</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/cuthre" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/7day.jpg?v=2" width="640" height="360" loading="lazy" decoding="async" alt="7-Day High-Protein Meal Plan ebook cover"><div><h3>7-Day Meal Plan</h3><p>9 core recipes plus a full 7-day plan (115–133g protein a day) and a weekly shopping list.</p><p class="price-row"><span class="price">$9</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/zqanks" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/notion.jpg" width="640" height="360" loading="lazy" decoding="async" alt="Notion Meal Planner Template cover"><div><h3>Notion Meal Planner Template</h3><p>Plan your week in Notion: 11-recipe library, weekly meal plan, grocery list and macro log. CSV import + setup guide.</p><p class="price-row"><span class="price">$19</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/sjcha" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/challenge.jpg" width="640" height="360" loading="lazy" decoding="async" alt="30-Day High-Protein Challenge cover"><div><h3>30-Day High-Protein Challenge</h3><p>30 days, 30 meals — never the same recipe twice in a row. 34 pages with grocery tips and a progress tracker.</p><p class="price-row"><span class="price">$12</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/cxuob" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/spreadsheet.jpg" width="640" height="360" loading="lazy" decoding="async" alt="Macro Tracker Spreadsheet cover"><div><h3>Macro Tracker Spreadsheet</h3><p>Daily log with auto sums, macro calculator, weekly planner and grocery list. Works in Google Sheets and Excel.</p><p class="price-row"><span class="price">$9</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/nixnzv" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/planner.jpg" width="640" height="360" loading="lazy" decoding="async" alt="Printable Meal Prep Planner Pack cover"><div><h3>Meal Prep Planner Pack</h3><p>17 printable pages: weekly meal prep planner, daily macro log, grocery list and habit tracker. Print and fill in.</p><p class="price-row"><span class="price">$7</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/lzbcmux" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
<div class="prod"><img src="/assets/ebooks/cards.jpg" width="640" height="360" loading="lazy" decoding="async" alt="Printable High-Protein Recipe Cards cover"><div><h3>High-Protein Recipe Cards</h3><p>20 printable cards: 11 recipes with full ingredients and macros, plus plan cards, grocery cards and a cheat sheet.</p><p class="price-row"><span class="price">$6</span></p><div class="buy"><a class="btn" href="https://healthybitehub.gumroad.com/l/pwstji" target="_blank" rel="noopener">Get it on Gumroad</a></div></div></div>
</div></section>"""
    home_schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "HealthyBiteHub", "url": BASE + "/",
         "description": "High protein recipes, protein bowls and easy 15, 30 and 45 minute meals for gym guys."},
        dict(ORG, sameAs=["https://www.pinterest.com/HealthyBiteHub______9468/",
                          "https://www.instagram.com/healthybitehub.recipes/",
                          "https://medium.com/@healthybitehubrecipes",
                          "https://healthybitehub.gumroad.com/"])]}
    page("/", "High Protein Recipes, Protein Bowls & Easy Gym Meals", "HealthyBiteHub: high protein recipes, protein bowls and easy 15, 30 and 45 minute meals for gym guys, with meal prep and post-workout recipes.", home, extra_head=ld_json(home_schema))
    # recipes index
    idx = f"""<section class="recipes-section"><div class="wrap">
<div class="section-head"><h1>All Recipes</h1><p>Every recipe below has its own Pinterest pin, and every pin links back here. Filter by time or goal.</p></div>
<div class="layout"><div class="list-col">{chips_html()}<div class="recipe-list" data-per-page="4">{rows}</div><div class="pagination"></div></div>{sidebar()}</div></div></section>"""
    list_schema = {"@context": "https://schema.org", "@type": "ItemList", "name": "All High Protein Recipes",
                   "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r["title"],
                                        "url": f"{BASE}/recipes/{r['slug']}/"} for i, r in enumerate(reversed(RECIPES))]}
    page("/recipes/", "All High Protein Recipes", f"Browse all {len(RECIPES)} HealthyBiteHub high protein recipes: 15, 30 and 45 minute bowls, breakfasts, post-workout meals and meal prep for muscle gain.", idx, extra_head=ld_json(list_schema))
    # recipe pages
    for r in RECIPES:
        page(f"/recipes/{r['slug']}/", r["title"], r["desc"], recipe_body(r),
             og_image=f"/assets/images/hero-{r['slug']}.jpg", og_type="article", og_w=1200, og_h=675)
    # info pages
    page("/about/", "About HealthyBiteHub", "About HealthyBiteHub: high protein recipes, protein bowls and easy 15, 30 and 45 minute gym meals with honest protein numbers for muscle gain.",
      """<section class="wrap prose"><img src="/assets/images/logo.jpg" width="400" height="400" class="about-logo" alt="HealthyBiteHub logo"><h1>About HealthyBiteHub</h1><p>HealthyBiteHub exists for one simple reason: gym guys kept asking what to eat. Training is the easy part to plan. The food is where most people fall off — boring chicken and rice, or meals so complicated they happen once and never again.</p><p>So we publish the middle ground: high protein recipes that take 15, 30 or 45 minutes, use normal supermarket ingredients, and come with honest nutrition numbers, the tools that actually help, and the tips that make them work on a tired weekday. Every recipe lives here as a full article, and every Pinterest pin we publish links to its own recipe page, so what you save is always what you can cook.</p><p>Some links on this site are affiliate links to Amazon, which is how the site pays for itself. It never changes the price you pay, and we only recommend tools a recipe genuinely uses.</p></section>""")
    page("/contact/", "Contact", "Contact HealthyBiteHub with recipe questions, corrections or business enquiries. We read everything and reply to recipe questions first.",
      """<section class="wrap prose"><h1>Contact</h1><p>Questions about a recipe, a correction, or a business enquiry? Reach us through our Pinterest profile, where we are active every day:</p><p><a class="btn" href="https://www.pinterest.com/HealthyBiteHub______9468/" target="_blank" rel="noopener">Message us on Pinterest</a></p><p>We read everything and reply to recipe questions first. If you spot a nutrition or ingredient error, tell us — accuracy matters more than pride here.</p></section>""")
    page("/privacy-policy/", "Privacy Policy", "HealthyBiteHub privacy policy: what information is collected when you visit, how cookies and analytics are used, and your choices.",
      """<section class="wrap prose"><h1>Privacy Policy</h1><p>Last updated: December 2026. HealthyBiteHub ("we") operates this website. This page explains what information is collected when you visit and how it is used.</p><h2>Information we collect</h2><p>We do not ask you to create an account. Standard server and analytics logs may record your IP address, browser type and pages visited. If advertising is enabled on this site, advertising partners including Google AdSense may use cookies to serve ads based on your visits to this and other websites.</p><h2>Cookies</h2><p>Cookies are small files stored by your browser. You can disable cookies in your browser settings at any time. Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits. Users may opt out of personalised advertising via Google's Ads Settings.</p><h2>Third-party links</h2><p>Articles link to retailers such as Amazon. We are not responsible for the privacy practices of other websites, and we encourage you to read their policies.</p><h2>Changes</h2><p>We may update this policy from time to time. The current version will always be published on this page.</p></section>""")
    page("/terms/", "Terms of Use", "HealthyBiteHub terms of use: recipe content, nutrition estimates, food safety responsibility and how you may share our pages.",
      """<section class="wrap prose"><h1>Terms of Use</h1><p>By using HealthyBiteHub you agree to these terms. Content on this site is provided for general information and cooking inspiration. Recipes are written in good faith, but cooking times, temperatures and results vary with equipment and ingredients, and food safety — including cooking meat and eggs to safe temperatures — is your responsibility.</p><p>Nutrition figures are estimates only and are not medical or dietary advice. Consult a qualified professional for advice about your own health, diet or training. You may share links to our pages and one photo with a clear credit and link back; republishing full recipes or articles without permission is not allowed.</p></section>""")
    page("/disclaimer/", "Disclaimer", "HealthyBiteHub disclaimer: nutrition values are estimates and content is general information, not medical, diet or fitness advice.",
      """<section class="wrap prose"><h1>Disclaimer</h1><p>The information on HealthyBiteHub is for general educational purposes only and is not a substitute for professional medical, nutrition or fitness advice. Always seek the advice of a qualified professional with questions about a medical condition, diet or exercise programme.</p><p>Nutrition values are calculated estimates. Actual values depend on the exact ingredients, brands and portions you use. Always follow safe food handling practices and cook proteins to recommended internal temperatures.</p></section>""")
    page("/affiliate-disclosure/", "Affiliate Disclosure", "HealthyBiteHub affiliate disclosure: as an Amazon Associate we earn from qualifying purchases made through links on this site.",
      """<section class="wrap prose"><h1>Affiliate Disclosure</h1><p>HealthyBiteHub is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.</p><p><strong>As an Amazon Associate, HealthyBiteHub earns from qualifying purchases.</strong> When you buy through an affiliate link on this site, we may earn a small commission at no additional cost to you. This is the main way the site is funded.</p><p>We only recommend products that a recipe genuinely uses or that we believe will help you cook it better. Prices and availability shown on Amazon are subject to change and are accurate as of the date and time indicated on Amazon's own pages.</p></section>""")
    # 404, robots, sitemap, netlify
    open(os.path.join(SITE, "404.html"), "w").write(page404())
    newest = max(pub_date(r) for r in RECIPES)
    urls = [(u, max(newest, SITE_UPDATED)) for u in ["/", "/recipes/"]] + \
           [(u, SITE_UPDATED) for u in ["/about/", "/contact/", "/privacy-policy/", "/terms/", "/disclaimer/", "/affiliate-disclosure/"]] + \
           [(f"/recipes/{r['slug']}/", mod_date(r)) for r in RECIPES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls) + "\n</urlset>"
    open(os.path.join(SITE, "sitemap.xml"), "w").write(sm)
    open(os.path.join(SITE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    open(os.path.join(SITE, "netlify.toml"), "w").write('[build]\n  publish = "."\n\n[[headers]]\n  for = "/assets/images/*"\n  [headers.values]\n    Cache-Control = "public, max-age=31536000, immutable"\n\n[[headers]]\n  for = "/assets/products/*"\n  [headers.values]\n    Cache-Control = "public, max-age=31536000, immutable"\n\n[[headers]]\n  for = "/assets/ebooks/*"\n  [headers.values]\n    Cache-Control = "public, max-age=31536000, immutable"\n\n[[headers]]\n  for = "/assets/downloads/*"\n  [headers.values]\n    Cache-Control = "public, max-age=31536000, immutable"\n\n[[headers]]\n  for = "/assets/css/*"\n  [headers.values]\n    Cache-Control = "public, max-age=3600"\n\n[[headers]]\n  for = "/assets/js/*"\n  [headers.values]\n    Cache-Control = "public, max-age=3600"\n\n[[headers]]\n  for = "/*.html"\n  [headers.values]\n    Cache-Control = "public, max-age=3600"\n')
    # Cloudflare Pages cache headers (same rules, _headers format)
    open(os.path.join(SITE, "_headers"), "w").write('/assets/images/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/products/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/ebooks/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/downloads/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/css/*\n  Cache-Control: public, max-age=3600\n/assets/js/*\n  Cache-Control: public, max-age=3600\n/*.html\n  Cache-Control: public, max-age=3600\n')
    # word counts
    for r in RECIPES:
        txt = re.sub(r"<[^>]+>", " ", recipe_body(r)); txt = re.sub(r"\{.*?\}", " ", txt)
        print(r["slug"], len(txt.split()))

def page404():
    newest = "".join(f'<li><a href="/recipes/{r["slug"]}/">{html.escape(r["title"])}</a></li>' for r in reversed(RECIPES[-3:]))
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Page not found | HealthyBiteHub</title><meta name="description" content="This page could not be found on HealthyBiteHub. Browse all our high protein recipes, protein bowls and easy gym meals instead."><meta name="robots" content="noindex, follow"><link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><script async src="https://www.googletagmanager.com/gtag/js?id=G-G1Q9DS3TP7"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G1Q9DS3TP7');</script><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600;700&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/css/style.css?v=9"></head><body>{header()}<main><section class="wrap prose"><h1>Page not found</h1><p>That recipe has left the kitchen. <a href="/recipes/">Browse all high protein recipes</a>, or try one of the newest:</p><ul>{newest}</ul></section></main>{FOOTER}</body></html>"""

CSS = """:root{--cream:#f7f2e3;--cream-soft:#fbf7ec;--deep:#1f4224;--green:#2f5d33;--terra:#c85a1e;--terra-dark:#a94a15;--ink:#2c332a;--muted:#5f6a5c;--line:#e6dec8;--tint:#e9efdf;--card:#fffdf7}
*{box-sizing:border-box}body{margin:0;font-family:'Public Sans',system-ui,-apple-system,'Segoe UI',sans-serif;background:var(--cream);color:var(--ink);line-height:1.65;font-size:17px}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
a{color:var(--green)}h1,h2,h3,h4{font-family:Lora,Georgia,'Times New Roman',serif;line-height:1.2;color:var(--deep)}
.site-header{background:rgba(247,242,227,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
.nav{display:flex;align-items:center;justify-content:space-between;min-height:68px;padding:0 24px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:Lora,Georgia,serif;font-weight:700;font-size:1.35rem;color:var(--deep)}
.brand .bite{color:var(--terra)}
.logo-img{width:44px;height:44px;border-radius:50%;object-fit:cover}
nav a{padding:10px 14px;text-decoration:none;font-size:.95rem;font-weight:600;color:var(--deep)}
nav a:hover{color:var(--terra)}
.hero{padding:48px 0 76px;text-align:center;background:var(--cream)}
.hero-logo{width:220px;height:220px;border-radius:50%;object-fit:cover;border:2px solid var(--line);box-shadow:0 14px 34px rgba(31,66,36,.18);margin:0 auto 30px;display:block}
.eyebrow{font-size:.8rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--green)}
.hero h1{font-family:Lora,Georgia,serif;font-weight:600;font-size:clamp(2.5rem,6vw,4.1rem);line-height:1.2;max-width:16ch;margin:20px auto 0;color:var(--deep)}
.hero p.lede{font-size:1.13rem;max-width:56ch;margin:24px auto 0;color:var(--muted)}
.hero .credit{font-size:.96rem;font-weight:600;color:var(--green);margin:22px auto 0}
.hero .btn-row{margin-top:36px;display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.section{padding:76px 0}
.recipes-section{padding:12px 0 76px;scroll-margin-top:80px}
.section-head{text-align:center;max-width:640px;margin:0 auto 48px}
.section-head h1,.section-head h2{font-size:clamp(1.9rem,4.5vw,2.6rem);margin:0 0 12px}
.section-head p{color:var(--muted);margin:0}
.btn{display:inline-block;background:var(--terra);color:#fff;min-height:50px;padding:13px 34px;border-radius:999px;text-decoration:none;font-weight:700;font-size:.96rem}
.btn.ghost{background:transparent;color:var(--deep);border:2px solid var(--deep)}
.btn.full{width:100%;text-align:center;padding:13px 16px}
.btn.small{padding:8px 16px;font-size:14px;min-height:0}
.ebook{background:var(--deep);color:#f7f2e3;border-radius:18px;padding:28px 30px;margin:34px 0;text-align:left}
.ebook h2,.ebook h3{color:#f7f2e3;margin-top:0}
.ebook p{color:#e8e2cd}
.ebook .price{font-size:28px;font-weight:800;color:#ffb37a;margin-right:6px}
.ebook .btn{display:table;margin:14px auto 0}
.shop-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;align-items:stretch}
.prod{background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;text-align:left;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.prod:hover{transform:translateY(-3px);box-shadow:0 12px 30px rgba(31,66,36,.16)}
.prod img{width:100%;height:210px;flex:0 0 auto;display:block;object-fit:contain;background:var(--cream)}
.prod>div{padding:22px 24px 26px;display:flex;flex-direction:column;flex:1}
.prod h3{margin:0;font-size:1.18rem}
.prod p{margin:10px 0 0;color:var(--muted);font-size:.95rem}
.prod .price-row{margin-top:12px}
.prod .price{font-family:Lora,Georgia,serif;font-size:1.4rem;font-weight:700;color:var(--deep)}
.prod .was{font-size:1rem;color:var(--muted);text-decoration:line-through;margin-left:8px;font-weight:400}
.prod .buy{margin-top:auto;padding-top:20px;width:100%;display:flex;justify-content:center}
.prod .btn{width:200px;min-height:50px;padding:13px 16px;text-align:center}
.prod.best{border:2px solid #c85a1e}
.prod .best-tag{display:inline-block;align-self:flex-start;background:#c85a1e;color:#fff;font-size:.72rem;font-weight:800;text-transform:uppercase;letter-spacing:.05em;border-radius:999px;padding:5px 13px;margin-bottom:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;padding:10px 0 50px}
.card{background:var(--card);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--ink);box-shadow:0 4px 18px rgba(31,66,36,.12);display:block}
.card img{width:100%;height:340px;object-fit:cover;display:block}
.card div{padding:16px}.card h3{margin:6px 0}.tag{color:var(--terra);font-size:12px;font-weight:700;text-transform:uppercase}
.recipe{max-width:820px;padding-bottom:50px}.hero-img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:18px}
.facts{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin:20px 0}
.facts div{background:var(--tint);border-radius:12px;text-align:center;padding:10px 4px}
.facts strong{display:block;font-family:Lora,Georgia,serif;color:var(--deep)} .facts span{font-size:12px}
.disclosure{background:var(--card);border-left:4px solid var(--terra);padding:10px 14px;font-size:14px}
.ingredients li,.steps li{margin-bottom:8px}
.products{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;grid-auto-rows:1fr}
.product{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;display:flex;flex-direction:column}
.product img{width:100%;height:150px;object-fit:cover;border-radius:10px;margin-bottom:10px}
.product h3{margin:0 0 6px;font-size:1.05rem}.product p{flex:1}
.product .btn{margin-top:auto;align-self:flex-start}
.related{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.rel-card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--ink);display:block}
.rel-card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.rel-card div{padding:12px 14px 14px}
.rel-card .rel-title{display:block;font-weight:700;font-size:15px;line-height:1.35;color:var(--deep);margin-top:4px}
.rel-card:hover .rel-title{text-decoration:underline}
.prose{max-width:760px;padding-bottom:50px}.about-logo{width:130px;height:130px;border-radius:50%;object-fit:cover;margin-top:24px}
.site-footer{background:var(--deep);color:#e9f0e4;margin-top:20px}.foot{padding:30px 20px;text-align:center}
.site-footer a{color:#ffd9a8}.footer-logo{width:70px;height:70px;border-radius:50%;object-fit:cover}.fine{font-size:13px;opacity:.85}
.crumb{font-size:13px}.article-lede{font-size:1.08rem;color:var(--muted);margin:10px 0 18px}
/* --- clean redesign: two-column layout with right sidebar (demo spec) --- */
.layout{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:44px;align-items:start;position:relative}
.article-col{min-width:0;padding-bottom:50px}
.list-col{min-width:0}
.sidebar{position:sticky;top:88px;display:flex;flex-direction:column;gap:22px;padding:8px 0 40px}
.side-box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px}
.side-box h2{margin-top:0;font-size:1.3rem}
.side-box label{display:block;font-size:.88rem;font-weight:700;color:var(--deep);margin:14px 0 6px}
.side-box input,.side-box select{width:100%;min-height:48px;padding:11px 14px;border:1.5px solid var(--line);border-radius:10px;font-size:1rem;background:var(--cream-soft);font-family:inherit}
.calc-result{background:var(--tint);border-radius:12px;padding:16px 18px;font-size:1rem;margin-top:16px}
.calc-result strong{display:block;font-family:Lora,Georgia,serif;font-size:1.9rem;font-weight:700;color:var(--deep)}
.calc-note{font-size:.82rem;color:var(--muted)}
.side-links{list-style:none;padding:0;margin:0}
.side-links li{border-bottom:1px solid var(--line)}
.side-links li:last-child{border-bottom:none}
.side-links a{display:block;min-height:44px;line-height:44px;font-size:.95rem;font-weight:600;color:var(--deep);text-decoration:none}
.side-links a:hover{color:var(--terra)}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:10px}
.chip{min-height:42px;padding:9px 18px;border-radius:999px;border:1.5px solid var(--line);background:var(--cream-soft);font-size:.92rem;font-weight:600;color:var(--deep);cursor:pointer;font-family:inherit}
.chip.active{background:var(--deep);border-color:var(--deep);color:var(--cream)}
.count{font-size:.92rem;color:var(--muted);margin:0 0 10px}
.list-row{display:grid;grid-template-columns:240px minmax(0,1fr);gap:24px;padding:36px 0;border-bottom:1px solid var(--line)}
.list-row .list-thumb{display:block}
.list-row .list-thumb img{width:240px;height:180px;object-fit:cover;object-position:50% 68%;border-radius:12px;display:block}
.list-row>div{display:flex;flex-direction:column;align-items:flex-start;min-width:0}
.cat-pill{background:var(--deep);color:#fff;font-size:.72rem;font-weight:700;letter-spacing:.07em;text-transform:uppercase;padding:5px 10px;border-radius:3px;margin-bottom:14px}
.list-row h2{margin:0;font-size:1.62rem;line-height:1.3;font-weight:500;color:var(--ink)}
.list-row h2 a{color:var(--ink);text-decoration:none}
.list-row h2 a:hover{text-decoration:underline}
.byline{font-size:.88rem;color:var(--muted);margin-top:18px;padding-bottom:16px;border-bottom:1px solid var(--line);width:100%}
.byline b{color:var(--ink)}
.list-row p.desc{font-size:.98rem;line-height:1.65;color:var(--muted);margin:16px 0 20px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.readmore{display:inline-block;background:var(--deep);color:#fff;min-height:44px;padding:11px 20px;border-radius:6px;font-size:.82rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;text-decoration:none}
.readmore:hover{background:var(--green)}
.pagination{display:grid;grid-template-columns:1fr auto 1fr;gap:16px;margin-top:30px;align-items:center}
.pg-nav{background:none;border:none;font-size:.98rem;font-weight:700;color:var(--deep);text-decoration:underline;cursor:pointer;min-height:44px;padding:10px 4px;font-family:inherit}
.pg-nav.prev{justify-self:start}
.pg-nav.next{justify-self:end}
.pg-nums{display:flex;gap:8px;justify-content:center}
.pg-nums button{min-width:44px;min-height:44px;padding:8px 12px;border-radius:999px;border:1.5px solid var(--line);background:var(--cream-soft);font-size:.95rem;font-weight:700;color:var(--deep);cursor:pointer;font-family:inherit}
.pg-nums button.pg-active{background:var(--deep);border-color:var(--deep);color:var(--cream)}
.pg-ellipsis{min-width:28px;text-align:center;color:var(--muted);align-self:center}
.takeaways{background:var(--tint);border:1px solid var(--line);border-left:5px solid var(--green);border-radius:12px;padding:18px 22px;margin:24px 0}
.takeaways h2{margin-top:0}
.toc{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 22px;margin:24px 0}
.toc h2{margin-top:0}
.toc ul{margin:0;padding-left:20px}
.toc li{margin-bottom:6px}
.bottom-line{background:var(--deep);color:#f7f2e3;border-radius:14px;padding:20px 24px}
.bottom-line h2{color:#f7f2e3;margin-top:0}
.bottom-line p{color:#e8e2cd}
.sources li{margin-bottom:6px}
@media(max-width:860px){.layout{grid-template-columns:1fr}.sidebar{position:static}.list-row{grid-template-columns:1fr}.list-row .list-thumb img{width:100%;height:auto;aspect-ratio:4/3}.related{grid-template-columns:1fr}.shop-pair{grid-template-columns:1fr}.shop-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){.facts{grid-template-columns:repeat(3,1fr)}nav a{padding:10px 8px;font-size:13px}.brand span{display:none}.nav{padding:10px 14px}.shop-grid{grid-template-columns:1fr}.hero-logo{width:160px;height:160px}}
"""

if __name__ == "__main__":
    main()
    print("SITE BUILT:", SITE)
