import os, json, requests

RULES = {
 "plastic":("Recyclable","Rinse and place in the dry recyclable stream.",.80,.15,.05),
 "bottle":("Recyclable","Empty and rinse; separate cap if local rules require it.",.85,.10,.03),
 "paper":("Recyclable","Keep paper dry and clean.",.90,.10,.02),
 "cardboard":("Recyclable","Flatten clean cardboard and keep it dry.",.90,.10,.02),
 "metal":("Recyclable","Empty and rinse metal before recycling.",.90,.10,.03),
 "can":("Recyclable","Empty and rinse the can before recycling.",.90,.10,.03),
 "banana":("Organic","Place food scraps in wet waste or compost.",.10,.15,.02),
 "food":("Organic","Separate food waste for composting where available.",.10,.20,.02),
 "leaf":("Organic","Collect leaves separately for composting.",.10,.10,.01),
 "battery":("Hazardous / E-waste","Never put batteries in regular bins; use an authorized collection point.",.05,.10,.95),
 "electronic":("Hazardous / E-waste","Use an authorized e-waste collection or take-back facility.",.10,.15,.90),
 "glass":("Recyclable / special handling","Keep glass separate; avoid handling broken pieces directly.",.75,.25,.15)
}

def demo_classify(text):
    lower = text.lower()
    for word, (category, advice, recycle, contam, hazard) in RULES.items():
        if word in lower:
            return {"item":word.title(),"category":category,"recyclability":recycle,
                    "contamination":contam,"hazard_score":hazard,
                    "recommendation":advice,"source":"demo keyword classifier"}
    return {"item":"Unrecognized item","category":"Needs manual review","recyclability":.4,
            "contamination":.5,"hazard_score":.2,
            "recommendation":"Check product labels and local municipal guidance. Keep potentially hazardous items separate until identified.",
            "source":"demo fallback"}

def analyze_waste(text):
    key, model = os.getenv("GENAI_API_KEY","").strip(), os.getenv("GENAI_MODEL","").strip()
    if not key or not model:
        return demo_classify(text)
    base = os.getenv("GENAI_BASE_URL","https://api.openai.com/v1").rstrip("/")
    prompt = ("Return only JSON with item, category, recyclability, contamination, hazard_score, "
              "recommendation. Scores 0..1. If uncertain, use Needs manual review. Waste: " + text)
    try:
        res = requests.post(base+"/chat/completions",
            headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"},
            json={"model":model,"messages":[{"role":"user","content":prompt}],"temperature":.2},timeout=30)
        res.raise_for_status()
        data = json.loads(res.json()["choices"][0]["message"]["content"])
        data["source"] = "configured GenAI model"
        return data
    except Exception:
        out = demo_classify(text)
        out["source"] = "demo fallback (GenAI unavailable or response invalid)"
        return out
