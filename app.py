from flask import Flask, render_template, request, Response 
from sklearn.metrics.pairwise import cosine_similarity
app = Flask(__name__)

def encode(pref):
    budget_map = {"low": 0, "medium": 1, "high": 2}
    type_map = {"beach": 0, "adventure": 1, "food": 2, "culture": 3}

    return [budget_map[pref["budget"]], type_map[pref["interest"]]]

# sample destinations dataset
destinations = [
    {"name": "Goa", "budget": "medium", "type": "beach", "image": "https://plus.unsplash.com/premium_photo-1697730390320-8412ee5eae82?w=1200"},
    {"name": "Maldives", "budget": "high", "type": "beach", "image": "https://images.unsplash.com/photo-1573843981267-be1999ff37cd?w=1200"},
    {"name": "Bali", "budget": "medium", "type": "beach", "image": "https://plus.unsplash.com/premium_photo-1661878915254-f3163e91d870?w=1200"},
    {"name": "Manali", "budget": "low", "type": "adventure", "image": "https://images.unsplash.com/photo-1597167231350-d057a45dc868?w=1200"},
    {"name": "Swiss Alps", "budget": "high", "type": "adventure", "image": "https://images.unsplash.com/photo-1562796374-8bd211f81cbc?w=1200"},
    {"name": "Bangkok", "budget": "low", "type": "food", "image": "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=1200"},
    {"name": "Italy", "budget": "high", "type": "food", "image":"https://images.unsplash.com/photo-1520175480921-4edfa2983e0f?w=1200"},
    {"name": "Paris", "budget": "high", "type": "culture", "image": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=1200"},
    {"name": "Kyoto", "budget": "medium", "type": "culture", "image": "https://images.unsplash.com/photo-1526481280693-3bfa7568e0f3?w=1200"},
]

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/planner')
def planner():
    return render_template("planner.html")

@app.route('/details')
def details():
    place = request.args.get('place')
    selected_place = next(
        (d for d in destinations if d["name"] == place),
        None
        )
    image_url = selected_place["image"] if selected_place else "https://images.unsplash.com/photo-1508009603885-50cf7c579365?w=1200"

    # simple mock data
    plans = {
"Goa": {
    "stay": "Beach Resort",
    "travel": "Flight + Taxi",
    "plan": ["Beach day", "Water sports", "Night market"],


    "budget_estimate": "₹25,000 - ₹40,000",
    "best_time": "November to February",
    "duration": "4-5 Days",

    "highlights": [
        "Baga Beach",
        "Scuba Diving",
        "Portuguese Cafes"
    ]
},

"Maldives": {
    "stay": "Water Villa",
    "travel": "Flight + Boat",
    "plan": ["Snorkeling", "Island hopping", "Sunset dinner"],

    "budget_estimate": "₹1,20,000 - ₹2,00,000",
    "best_time": "November to April",
    "duration": "5-6 Days",

    "highlights": [
        "Private Islands",
        "Luxury Water Villas",
        "Coral Reef Diving"
    ]
},

"Bali": {
    "stay": "Private Villa",
    "travel": "Flight + Scooter",
    "plan": ["Temple visit", "Beach clubs", "Rice terraces"],

    "budget_estimate": "₹50,000 - ₹80,000",
    "best_time": "April to October",
    "duration": "6-7 Days",

    "highlights": [
        "Ubud Temples",
        "Beach Clubs",
        "Rice Terrace Views"
    ]
},

"Manali": {
    "stay": "Mountain Hotel",
    "travel": "Bus/Car",
    "plan": ["Solang Valley", "Paragliding", "Local cafes"],

    "budget_estimate": "₹15,000 - ₹30,000",
    "best_time": "October to February",
    "duration": "4-5 Days",

    "highlights": [
        "Snow Adventures",
        "Solang Valley",
        "Mountain Cafes"
    ]
},

"Swiss Alps": {
    "stay": "Mountain Resort",
    "travel": "Flight + Train",
    "plan": ["Skiing", "Cable car ride", "Snow hiking"],

    "budget_estimate": "₹2,00,000 - ₹3,50,000",
    "best_time": "December to March",
    "duration": "7-8 Days",

    "highlights": [
        "Snow Peaks",
        "Luxury Ski Resorts",
        "Scenic Train Rides"
    ]
},

"Bangkok": {
    "stay": "City Hotel",
    "travel": "Flight + Metro",
    "plan": ["Street food tour", "Temples", "Night markets"],

    "budget_estimate": "₹35,000 - ₹60,000",
    "best_time": "November to February",
    "duration": "4-5 Days",

    "highlights": [
        "Floating Markets",
        "Thai Street Food",
        "Grand Palace"
    ]
},

"Italy": {
    "stay": "Boutique Hotel",
    "travel": "Flight + Train",
    "plan": ["Colosseum", "Food tour", "City walk"],

    "budget_estimate": "₹1,50,000 - ₹2,50,000",
    "best_time": "April to June",
    "duration": "7-9 Days",

    "highlights": [
        "Roman Architecture",
        "Authentic Italian Cuisine",
        "Venice Canals"
    ]
},

"Paris": {
    "stay": "Luxury Hotel",
    "travel": "Flight + Metro",
    "plan": ["Eiffel Tower", "Museum visit", "Cafe hopping"],

    "budget_estimate": "₹1,40,000 - ₹2,20,000",
    "best_time": "April to June",
    "duration": "5-6 Days",

    "highlights": [
        "Eiffel Tower",
        "Louvre Museum",
        "Parisian Cafes"
    ]
},

"Kyoto": {
    "stay": "Traditional Ryokan",
    "travel": "Flight + Train",
    "plan": ["Temple visit", "Cultural tour", "Tea ceremony"],

    "budget_estimate": "₹90,000 - ₹1,50,000",
    "best_time": "March to May",
    "duration": "5-6 Days",

    "highlights": [
        "Cherry Blossoms",
        "Historic Temples",
        "Traditional Tea Houses"
    ]
}


}

    data = plans.get(place, {})

    return render_template("details.html", place=place, data=data, image=image_url)

@app.route('/recommend', methods=['POST'])
def recommend():
    users = []
    i = 1

    while f'budget{i}' in request.form:
        users.append({
            "budget": request.form[f'budget{i}'],
            "interest": request.form[f'interest{i}']
        })
        i += 1

    if len(users) == 0:
        return Response("""
        <script>            
        alert('Please enter preferences for at least one user.');
        window.history.back();
        </script>        
        """, mimetype='text/html')
    results = []

    user_vectors = [encode(u) for u in users]

    for place in destinations:
        place_vec = encode({
            "budget": place["budget"],
            "interest": place["type"]
        })

        score = 0
        explanation = []

        for i, uv in enumerate(user_vectors):
            similarity = cosine_similarity([uv], [place_vec])[0][0]
            score += similarity

            if similarity > 0.9:
                explanation.append(f"User {i+1}: Excellent match")
            elif similarity > 0.7:
                explanation.append(f"User {i+1}: Good match")
            else:
                explanation.append(f"User {i+1}: Partial match")

        results.append({
            "name": place["name"],
            "score": round(score, 2),
            "match_count": len(users),
            "explanation": explanation,
            "image": place["image"]
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)
    
    return render_template("result.html", results=results[:3])

if __name__ == '__main__':
    app.run(debug=True)