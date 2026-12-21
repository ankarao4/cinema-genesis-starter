def make_scenes(prompt):
    beats = [
        ("Opening hook", "Establish the world and a striking visual question.", "Wide establishing shot; slow push-in.", "Atmospheric movement and environmental activity.", "Volumetric haze, subtle particles.", "Low ambience, cinematic opening texture."),
        ("Build-up", "Introduce the central subject, stakes, and visual objective.", "Medium tracking shot; controlled orbit.", "Subject reveal, purposeful movement.", "Light interaction, dust and practical effects.", "Rising pulse, location ambience."),
        ("Escalation", "Increase scale, tension, and visual complexity.", "Dynamic dolly, low angle, selective handheld energy.", "Fast but readable action with clear screen direction.", "Impact effects, debris, smoke or magical energy as appropriate.", "Rhythmic score, designed impacts and whooshes."),
        ("Climax", "Deliver the strongest image and decisive story beat.", "Hero close-up into wide payoff; motivated camera move.", "Peak action followed by a readable hold.", "Hero VFX moment with physically motivated lighting.", "Music peak, transient impacts, brief sound-space."),
        ("Resolution", "End with an emotional image and a clean final beat.", "Slow pull-back or composed locked-off frame.", "Settle motion; preserve a memorable silhouette.", "Atmospheric fade and restrained particles.", "Resolve score, ambience tail, clean ending.")
    ]
    return [{"number": i+1, "title": b[0], "time": f"Beat {i+1} of 5",
             "visual": b[1], "camera": b[2], "motion": b[3], "vfx": b[4], "audio": b[5]}
            for i, b in enumerate(beats)]
