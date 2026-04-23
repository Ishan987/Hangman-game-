from flask import Flask, render_template, jsonify, session
import random

app = Flask(__name__)
app.secret_key = "hangman_secret_2024"

words = [
    "python", "hangman", "developer", "computer", "programming", "artificial", "intelligence",
    "happy", "sad", "fast", "slow", "bright", "dark", "smart", "brave", "calm", "eager",
    "fancy", "gentle", "huge", "jolly", "kind", "lucky", "modern", "nice", "odd",
    "proud", "quick", "rich", "sharp", "tasty", "unique", "vast", "wild", "young", "zany",
    "ancient", "angry", "beautiful", "bitter", "bold", "busy", "careful", "clever", "cool",
    "curious", "dangerous", "delightful", "elegant", "energetic", "famous", "fearless", "friendly",
    "generous", "glorious", "graceful", "grumpy", "helpful", "honest", "intelligent", "interesting",
    "lazy", "light", "lonely", "magnificent", "mysterious", "nervous", "noisy", "powerful",
    "precious", "quiet", "rapid", "rare", "relaxed", "royal", "shiny", "silent", "simple",
    "sleepy", "soft", "strong", "strange", "sweet", "talented", "tiny", "tough", "valuable",
    "warm", "wise", "wonderful", "zealous", "adventurous", "agile", "alert", "amazing",
    "artistic", "athletic", "awesome", "apple", "tiger", "river", "mountain", "forest",
    "ocean", "sky", "science", "robot", "network", "engine", "system", "planet", "galaxy",
    "flower", "tree", "cloud", "music", "camera", "school", "teacher", "student", "library",
    "airplane", "animal", "artist", "battery", "beach", "bird", "book", "bridge", "building",
    "butterfly", "car", "castle", "city", "clock", "crystal", "desert", "diamond", "doctor",
    "dragon", "dream", "eagle", "earth", "energy", "factory", "family", "farmer", "fire",
    "garden", "ghost", "giant", "gold", "guitar", "hero", "horse", "house", "island",
    "jungle", "king", "knight", "lake", "language", "lion", "machine", "map", "market",
    "mirror", "moon", "motor", "museum", "painter", "palace", "paper", "park",
    "phoenix", "piano", "pilot", "player", "poet", "power", "queen", "rain", "rainbow",
    "rocket", "sailor", "shadow", "ship", "soldier", "space", "spirit", "star",
    "station", "storm", "street", "sun", "temple", "theater", "tower", "train", "treasure", "village"
]

MAX_WRONG = 6


def new_game():
    word = random.choice(words)
    session['word'] = word
    session['guessed'] = []
    session['wrong'] = 0
    return get_state()


def get_state():
    word = session.get('word', '')
    guessed = session.get('guessed', [])
    wrong = session.get('wrong', 0)

    display = [letter if letter in guessed else '_' for letter in word]
    word_letters = set(word)
    guessed_set = set(guessed)
    wrong_letters = [l for l in guessed if l not in word_letters]

    won = all(letter in guessed_set for letter in word_letters)
    lost = wrong >= MAX_WRONG

    return {
        'word': word if (won or lost) else None,
        'display': display,
        'guessed': guessed,
        'wrong': wrong,
        'max_wrong': MAX_WRONG,
        'wrong_letters': wrong_letters,
        'won': won,
        'lost': lost,
        'game_over': won or lost,
    }


@app.route('/')
def index():
    new_game()
    return render_template('index.html')


@app.route('/new_game', methods=['POST'])
def start_new_game():
    state = new_game()
    return jsonify(state)


@app.route('/guess/<letter>', methods=['POST'])
def guess(letter):
    letter = letter.lower()
    if not letter.isalpha() or len(letter) != 1:
        return jsonify({'error': 'Invalid letter'}), 400

    guessed = session.get('guessed', [])
    word = session.get('word', '')
    wrong = session.get('wrong', 0)

    if letter in guessed:
        return jsonify(get_state())

    guessed.append(letter)
    session['guessed'] = guessed

    if letter not in word:
        session['wrong'] = wrong + 1

    return jsonify(get_state())


@app.route('/state')
def state():
    return jsonify(get_state())


if __name__ == '__main__':
    app.run(debug=True)