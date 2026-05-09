def calculate_risk_score(temp, humidity, wind, rain):
    """Computes a risk score from 0-100 based on weather severity."""
    score = 0
    if temp > 38: score += 30  # Extreme Heat
    if rain > 5: score += 40   # Heavy Rain/Flood risk
    if wind > 30: score += 20  # High Wind
    if humidity > 85: score += 10 # High Humidity
    return min(score, 100)

def get_ai_recommendations(temp, rain, wind):
    """Generates industry-grade AI insights."""
    recommendations = []
    
    if rain > 0:
        recommendations.append("☔ Carry an umbrella. High probability of precipitation.")
    if temp > 35:
        recommendations.append("💧 Hydration Alert: High temperatures detected. Avoid outdoor activity.")
    if wind > 20:
        recommendations.append("🪁 Wind Warning: Secure loose outdoor items.")
    if not recommendations:
        recommendations.append("✨ Perfect weather conditions for outdoor activities.")
        
    return recommendations