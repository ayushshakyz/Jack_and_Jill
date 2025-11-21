import math
def twins(age, distance, speed):
    
    # Jill ka time (Earth frame)
    jill_time = 2 * (distance / speed)
    print(f"time delation on earth:{jill_time}")
    
    # Time dilation factor (gamma)
    gamma = 1 / math.sqrt(1 - speed**2)
    # print(gamma)
    
    # Time Advancement Factor (Earth vs Spaceship Clock Drift)
    earth = 60
    ship_time = 0
    ship_time = earth / gamma
    print(f"ship_time:{int(ship_time)} minutes")
  
    # Jack ka time (moving frame)
    jack_time = jill_time / gamma

    # Final ages
    jack_age = age + jack_time
    jill_age = age + jill_time

    # to know the situation of future 
    earth_changes = {
        "2025-2030": "Global temperature may increase by 0.1–0.2°C. Electric vehicle adoption increases. Arctic sea ice at record-low levels during summers.",
        "2030-2035": "Countries' net-zero efforts strengthen. Heatwaves become more intense and longer. Sea level rise of 2–4 cm. Solar and wind energy costs plummet.",
        "2035-2040": "Coastal cities plan for rebuilding due to rising floods. More frequent climate disasters (floods, droughts). Lab-grown food becomes common. AI fully integrated in health, transport, and education.",
        "2040-2045": "Migration increases due to extreme weather. Sea level rise of 5–8 cm. Fossil fuel use nearly phased out. Space economy (satellite mining, lunar missions) accelerates.",
        "2045-2050": "Global temperature may reach 1.7–2.0°C higher than pre-industrial levels. Large-scale renewable energy grids. Robotic cities and autonomous transport are mainstream. Desalination for water scarcity becomes common.",
        "2050-2055": "Outdoor work becomes challenging in some regions due to extreme heat. Carbon capture technologies become widely used. Ocean temperature rise threatens marine species. Population growth stabilizes or declines.",
        "2055-2060": "Sea level rise of 15–25 cm. Mega-cities require sea walls and climate-adaptive designs. AI-controlled healthcare — illnesses are detected before symptoms. Smart farms with complete automation.",
        "2060-2065": "Earth’s climate patterns become even more unpredictable. New space-weather defense systems developed. Space mining and metal sourcing become common. Micro-habitats and underground cities emerge.",
        "2065-2070": "Countries fully powered by 100% green energy. Global temperature may rise by 2°C+. Bio-engineering leads to new species or resurrected extinct species. Coastal regions face permanent flooding or relocation programs.",
        "2070-2075": "Sea level rise of 25–35 cm. Climate completely different in various regions. AI-assisted systems dominate health, tech, and climate solutions. Earth’s ecosystem dramatically altered — some regions greener, some drier."
    }
    main_year = 2020
    think1 = main_year + jack_age  
    think2 = main_year + jill_age
    print()
    for yr_range, event in earth_changes.items():
        start, end = map(int, yr_range.split('-')) 
        if start <= think2 <= end:
            print(f"At the time Jill returns ({think2}), Earth condition will be:")
            print(event)
            break
    print() 
    import time

    # Speed of light in km/s
    C = 299792.458  

    # Distance in km (user can change)
    distance = 3_84_400   # Earth → Moon distance (example)

    # Message sending simulation
    def send_signal(msg, dist):
        delay = dist / C  # seconds
        print(f"Sending: {msg}")
        print(f"Distance: {dist:,} km")
        print(f"Light Delay: {delay:.3f} seconds")
        time.sleep(delay)
        print(f"Received after {delay:.3f} sec → {msg}")

    # Main simulation loop
    for t in range(1, 6):
        # Suppose spaceship is moving away +50,000 km every step
        d = distance + (t * 50_000)
        send_signal(f"Message {t}", d)
        print("------")
    print()
    return f"Jack's age is {round(jack_age, 1)}, Jill's age is {round(jill_age, 1)}"
    
print(twins(20, 5, 0.4))
