def clamp(x):
    return max(0.0, min(1.0, float(x)))

def calculate_priority(recyclability, contamination, hazard):
    # Membership values approximate low/high fuzzy sets.
    r, c, h = clamp(recyclability), clamp(contamination), clamp(hazard)
    low_hazard = max(0.0, 1.0 - 2*h)
    high_hazard = max(0.0, (h-.35)/.65)
    high_contamination = max(0.0, (c-.25)/.75)
    low_recyclability = max(0.0, 1.0-1.5*r)

    # Fuzzy rules: hazardous items and highly contaminated, hard-to-recycle items
    # receive greater special-handling priority.
    urgent = max(high_hazard, min(high_contamination, low_recyclability)*.65)
    normal = min(1.0, high_contamination*.55 + (1.0-low_hazard)*.25)
    score = round(100*min(1.0, .75*urgent+.25*normal), 1)

    if h >= .70:
        label, action = "High – special handling", "Keep separate and use an authorized collection facility."
    elif c >= .70:
        label, action = "Medium – contamination control", "Separate or clean only if safe and accepted locally."
    else:
        label, action = "Routine", "Follow the recommended waste stream and local collection rules."
    return {"score":score,"label":label,"action":action,"method":"Fuzzy-rule priority model",
            "membership":{"low_hazard":round(low_hazard,2),"high_hazard":round(high_hazard,2),
                          "high_contamination":round(high_contamination,2),"low_recyclability":round(low_recyclability,2)}}
