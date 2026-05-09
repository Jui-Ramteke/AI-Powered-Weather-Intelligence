import requests

def get_weather_data(city_input):
    # 1. Parse user input dynamically (handles "City", "City, State", or "City, State, Country")
    parts = [p.strip().lower() for p in city_input.split(',')]
    base_city = parts[0]
    
    # Ask for 10 results globally to ensure a wide pool for matching
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={base_city}&count=10&language=en&format=json"
    
    try:
        geo_resp = requests.get(geo_url).json()
        
        if not geo_resp.get('results'):
            return None
            
        results = geo_resp['results']
        
        # Default to the most populated/relevant city Open-Meteo found
        best_match = results[0] 
        
        # 2. UNIVERSAL MATCHER: Find exact location if user typed State/Country
        if len(parts) > 1:
            qualifiers = parts[1:]
            
            for res in results:
                geo_tags = [
                    res.get('admin1', '').lower(), # State / Province
                    res.get('admin2', '').lower(), # District / County
                    res.get('country', '').lower() # Country
                ]
                
                is_exact_match = True
                for q in qualifiers:
                    if not any(q in tag for tag in geo_tags if tag):
                        is_exact_match = False
                        break
                
                if is_exact_match:
                    best_match = res
                    break
                    
        lat, lon = best_match['latitude'], best_match['longitude']
        
        # 3. Build a beautiful, accurate display name
        display_parts = [best_match['name']]
        if best_match.get('admin1'):
            display_parts.append(best_match['admin1'])
        if best_match.get('country'):
            display_parts.append(best_match['country'])
            
        display_parts = list(dict.fromkeys(display_parts)) # Remove duplicates
        display_name = ", ".join(display_parts)
        
        # 4. Fetch Weather Data (Timezone synced + Daily Highs/Lows)
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
        data = requests.get(weather_url).json()
        
        return {
            "city": display_name,
            "temp": data['current']['temperature_2m'],
            "feels_like": data['current']['apparent_temperature'],
            "humidity": data['current']['relative_humidity_2m'],
            "wind": data['current']['wind_speed_10m'],
            "rain": data['current']['precipitation'],
            "temp_max": data['daily']['temperature_2m_max'][0], # Today's High
            "temp_min": data['daily']['temperature_2m_min'][0]  # Today's Low
        }
    except Exception as e:
        print(f"API Error: {e}")
        return None