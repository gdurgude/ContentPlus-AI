from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="ContentPlus")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContentRequest(BaseModel):
    niche: str
    past_posts: list
    platforms: list

NICHE_IDEAS = {
    "tech": [
        {"title": "Bug vs Feature", "hook": "When your code does something unexpected", "script": "Show code doing something weird, then explain it's actually a feature", "hashtags": ["#coding", "#devhumor", "#programming", "#bugslife", "#Debug"], "best_platform": "tiktok", "posting_time": "Tuesday 3pm", "why_it_works": "Developers relate to bugs being features"},
        {"title": "Stack Overflow Speedrun", "hook": "Finding the exact solution in 2 seconds", "script": "Search problem, first result solves it perfectly, extreme celebration", "hashtags": ["#stackoverflow", "#coding", "#programmer", "#devlife", "#Programming"], "best_platform": "tiktok", "posting_time": "Wednesday 2pm", "why_it_works": "Every dev has experienced this miracle moment"},
        {"title": "Production vs Development", "hook": "Works on my machine...doesn't work on prod", "script": "Show code working perfectly in dev, completely broken in production, confused face", "hashtags": ["#coding", "#production", "#devhumor", "#itworks", "#Programming"], "best_platform": "youtube", "posting_time": "Friday 4pm", "why_it_works": "Universal developer pain point everyone laughs at"},
        {"title": "Comment vs Actual Code", "hook": "What the comment says vs what the code does", "script": "Show comment 'This definitely won't break anything', then show 10 lines of sketchy code", "hashtags": ["#coding", "#comments", "#programmer", "#devhumor", "#Programming"], "best_platform": "tiktok", "posting_time": "Thursday 1pm", "why_it_works": "Developers cringe and laugh at bad comments"},
        {"title": "Debugging in Production", "hook": "Adding console.log to production because you're desperate", "script": "Show adding debug logs to live code, refreshing page nervously, praying it works", "hashtags": ["#coding", "#debugging", "#programming", "#devlife", "#Production"], "best_platform": "instagram", "posting_time": "Monday 6pm", "why_it_works": "Every dev has done this embarrassing thing"},
        {"title": "Code Review Nitpick", "hook": "Your PR review: semicolon on line 47", "script": "Show 500 lines of complex logic changes, one comment about formatting", "hashtags": ["#coding", "#codereview", "#programmer", "#githumor", "#Programming"], "best_platform": "tiktok", "posting_time": "Wednesday 11am", "why_it_works": "Devs hate pointless code review comments"},
        {"title": "Learning New Framework", "hook": "Day 1 vs Day 3 of learning React/Vue/etc", "script": "Day 1: 'This is confusing', Day 3: Building complex apps, Day 5: 'Why does it work?'", "hashtags": ["#coding", "#learning", "#programming", "#framework", "#Developer"], "best_platform": "youtube", "posting_time": "Saturday 2pm", "why_it_works": "Relatable learning journey everyone experiences"},
        {"title": "Variable Naming Struggle", "hook": "Naming variables is harder than the actual algorithm", "script": "Show struggling to name a variable, trying: temp, data, thing, x, finally: tempDataHolder", "hashtags": ["#coding", "#programming", "#developer", "#devhumor", "#Naming"], "best_platform": "tiktok", "posting_time": "Friday 10am", "why_it_works": "Devs spend more time naming than coding"},
        {"title": "404 Error Mystery", "hook": "When you can't find the error in your code", "script": "Show computer saying 404, searching for the bug, completely lost, random solution fixes it", "hashtags": ["#coding", "#error", "#programming", "#debugging", "#Developer"], "best_platform": "instagram", "posting_time": "Tuesday 7pm", "why_it_works": "Everyone has experienced mysterious bugs"},
        {"title": "Deadline Coding", "hook": "Code quality vs deadline", "script": "Show clean code before deadline, messy spaghetti code after deadline passes", "hashtags": ["#coding", "#deadline", "#programming", "#devlife", "#Reality"], "best_platform": "tiktok", "posting_time": "Thursday 5pm", "why_it_works": "Devs sacrifice quality for time"}
    ],
    "fitness": [
        {"title": "Gym Motivation Reality", "hook": "How I think I look vs how I actually look at gym", "script": "Imagining buff physique in mirror, reality: struggling with light weights", "hashtags": ["#gym", "#fitness", "#reallife", "#motivation", "#Workout"], "best_platform": "tiktok", "posting_time": "Monday 6am", "why_it_works": "Fitness people relate to gym reality check"},
        {"title": "New Year Resolution Grind", "hook": "January motivation vs February reality", "script": "Jan: intense gym, Feb: couch potato, March: forgot password to gym app", "hashtags": ["#newyear", "#fitnessfails", "#gymhumor", "#motivation", "#Reality"], "best_platform": "instagram", "posting_time": "January 15 7am", "why_it_works": "Everyone does this, relatable and funny"},
        {"title": "Gym Selfie Standards", "hook": "Getting the perfect gym selfie takes longer than the workout", "script": "Take 47 selfies, delete 46, finally one decent, exhausted from posing", "hashtags": ["#gym", "#selfie", "#fitness", "#vanity", "#Gymlife"], "best_platform": "tiktok", "posting_time": "Thursday 5pm", "why_it_works": "Gym-goers obsess over the perfect shot"},
        {"title": "Protein Shake Taste Test", "hook": "Buying premium protein then gagging on first sip", "script": "Expensive protein powder, take sip, immediate regret face, chug rest", "hashtags": ["#protein", "#fitness", "#supplement", "#proteinshake", "#Gym"], "best_platform": "youtube", "posting_time": "Wednesday 4pm", "why_it_works": "Fitness enthusiasts laugh at bad protein flavors"},
        {"title": "Gym Equipment Confusion", "hook": "When you don't know what a machine does", "script": "Stare at machine, guess how to use it, random stranger comes and shows proper form", "hashtags": ["#gym", "#fitness", "#equipment", "#awkward", "#Newbie"], "best_platform": "tiktok", "posting_time": "Tuesday 3pm", "why_it_works": "Everyone feels lost at gym sometimes"},
        {"title": "Rest Day Guilt", "hook": "Taking a rest day feels like betrayal", "script": "Not working out, feel guilty, convince self one rest day ruins progress", "hashtags": ["#fitness", "#gym", "#mindset", "#motivation", "#Consistency"], "best_platform": "instagram", "posting_time": "Sunday 8pm", "why_it_works": "Gym addicts relate to rest day guilt"},
        {"title": "Gym vs Home Workout", "hook": "Gym motivation vs home workout reality", "script": "Gym: intense focus, home: distracted, YouTube, snacks, nap halfway", "hashtags": ["#gym", "#homeworkout", "#fitness", "#motivation", "#Reality"], "best_platform": "tiktok", "posting_time": "Friday 2pm", "why_it_works": "Everyone struggles with home workouts"},
        {"title": "Muscle Soreness Walk", "hook": "Legs day aftermath mobility challenge", "script": "After leg day, walking like robot, every movement painful, stairs = nightmare", "hashtags": ["#legday", "#soreness", "#gym", "#fitness", "#Doms"], "best_platform": "tiktok", "posting_time": "Thursday 1pm", "why_it_works": "Post-leg-day pain is universally funny"},
        {"title": "Gym Awkward Eye Contact", "hook": "Avoiding eye contact with the person you're spotting", "script": "Ask for spot, intense eye contact during reps, both uncomfortable, laugh after", "hashtags": ["#gym", "#awkward", "#fitness", "#funny", "#Gymlife"], "best_platform": "instagram", "posting_time": "Wednesday 6pm", "why_it_works": "Gym social anxiety is relatable"},
        {"title": "Progress Photo Angle", "hook": "Same person, different angles = different results", "script": "Bad angle: looks same, perfect angle: looks jacked, lighting matters more than gains", "hashtags": ["#fitness", "#progressphotos", "#gym", "#angle", "#Lightinghacks"], "best_platform": "youtube", "posting_time": "Saturday 5pm", "why_it_works": "Fitness people obsess over optimal angles"}
    ],
    "cooking": [
        {"title": "Recipe vs Reality", "hook": "Pinterest recipe vs actual result", "script": "Beautiful food pic, make it, looks like disaster, taste: still good though", "hashtags": ["#cooking", "#recipe", "#fail", "#pinterest", "#Foodfail"], "best_platform": "tiktok", "posting_time": "Tuesday 6pm", "why_it_works": "Everyone relates to recipe disasters"},
        {"title": "Salt Situation", "hook": "When you add too much salt mid-cook", "script": "Taste test, too salty, panic, add more water/cream, hope it saves it", "hashtags": ["#cooking", "#salt", "#fail", "#kitchenfail", "#Food"], "best_platform": "instagram", "posting_time": "Thursday 7pm", "why_it_works": "Cooks laugh at salt recovery methods"},
        {"title": "Cooking Time Estimates", "hook": "'5 minutes' = actually 20 minutes", "script": "Recipe: 5 mins, reality: prepping, cooking, cleanup = 45 mins total", "hashtags": ["#cooking", "#recipe", "#time", "#reality", "#Cooking"], "best_platform": "tiktok", "posting_time": "Wednesday 5pm", "why_it_works": "Recipe times are always wrong"},
        {"title": "Ingredient Substitution", "hook": "Don't have ingredient X, use Y instead", "script": "Recipe calls for rare spice, use what's in cabinet, somehow tastes amazing", "hashtags": ["#cooking", "#improvise", "#recipe", "#substitution", "#Cooking"], "best_platform": "youtube", "posting_time": "Friday 6pm", "why_it_works": "Home cooks improvise constantly"},
        {"title": "Smoke Alarm Cooking", "hook": "Setting off smoke alarm while cooking", "script": "Pan gets hot, smoke everywhere, frantically open windows, fans, spray, chaos", "hashtags": ["#cooking", "#smokealarm", "#cooking", "#fail", "#Apartment"], "best_platform": "tiktok", "posting_time": "Monday 6pm", "why_it_works": "Happens to everyone, hilarious in hindsight"},
        {"title": "Tasting as You Cook", "hook": "Tasting dish so many times you eat half before serving", "script": "Taste for salt, taste for spice, taste again, before guests arrive: 30% gone", "hashtags": ["#cooking", "#taste", "#chef", "#food", "#Cooking"], "best_platform": "instagram", "posting_time": "Saturday 7pm", "why_it_works": "Cooks constantly taste their food"},
        {"title": "Knife Skills Flex", "hook": "Trying fancy cuts you saw on TikTok", "script": "Watch TikTok chef, attempt julienne, end up with chunks, who cares it tastes good", "hashtags": ["#cooking", "#knife", "#skills", "#learn", "#Cooking"], "best_platform": "tiktok", "posting_time": "Thursday 4pm", "why_it_works": "Home cooks try professional techniques"},
        {"title": "Recipe Precision", "hook": "'Pinch of salt' vs measuring cups", "script": "Recipe vague, guess measurements, hope it works, call it 'experimental'", "hashtags": ["#cooking", "#recipe", "#measurements", "#vague", "#Cooking"], "best_platform": "youtube", "posting_time": "Wednesday 3pm", "why_it_works": "Recipes are often imprecise"},
        {"title": "Cleanup Reality", "hook": "5 minute meal = 30 minute cleanup", "script": "Make quick pasta, dishes everywhere, pan still dirty, regret everything", "hashtags": ["#cooking", "#cleanup", "#dishes", "#reality", "#Cooking"], "best_platform": "tiktok", "posting_time": "Friday 7pm", "why_it_works": "Cleanup is worst part of cooking"},
        {"title": "Leftover Mystery", "hook": "Fridge leftovers: is it still good?", "script": "Find mystery container, sniff test unsure, play roulette with food poisoning", "hashtags": ["#leftover", "#fridge", "#food", "#risk", "#Cooking"], "best_platform": "instagram", "posting_time": "Sunday 6pm", "why_it_works": "Everyone has done the leftover sniff test"}
    ]
}

@app.post("/api/generate-ideas")
async def generate_ideas(request: ContentRequest):
    niche_lower = request.niche.lower()
    
    # Match niche to ideas
    if "cook" in niche_lower or "food" in niche_lower or "recipe" in niche_lower:
        ideas = NICHE_IDEAS["cooking"]
    elif "fit" in niche_lower or "gym" in niche_lower or "workout" in niche_lower or "exercise" in niche_lower:
        ideas = NICHE_IDEAS["fitness"]
    else:
        ideas = NICHE_IDEAS["tech"]
    
    return {"status": "success", "ideas": ideas}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    print("Starting ContentPlus...")
    uvicorn.run(app, host="127.0.0.1", port=8001, reload=False)