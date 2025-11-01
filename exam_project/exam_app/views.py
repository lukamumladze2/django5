from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def films(request):
    films_data = [
        # 8.0 და მეტი — კარგი
        {'title': 'The Shawshank Redemption', 'imbd': 9.3},
        {'title': 'The Godfather', 'imbd': 9.2},
        {'title': 'The Dark Knight', 'imbd': 9.0},
        {'title': 'Pulp Fiction', 'imbd': 8.9},
        {'title': 'Forrest Gump', 'imbd': 8.8},
        {'title': 'Inception', 'imbd': 8.8},
        {'title': 'The Matrix', 'imbd': 8.7},
        {'title': 'Interstellar', 'imbd': 8.6},
        {'title': 'The Silence of the Lambs', 'imbd': 8.6},
        {'title': 'Saving Private Ryan', 'imbd': 8.6},
        {'title': 'The Green Mile', 'imbd': 8.6},
        {'title': 'Gladiator', 'imbd': 8.5},
        {'title': 'The Departed', 'imbd': 8.5},
        {'title': 'The Prestige', 'imbd': 8.5},
        {'title': 'Django Unchained', 'imbd': 8.4},
        {'title': 'The Shining', 'imbd': 8.4},
        {'title': 'WALL·E', 'imbd': 8.4},
        {'title': 'Avengers: Infinity War', 'imbd': 8.4},
        {'title': 'Spider-Man: Into the Spider-Verse', 'imbd': 8.4},
        {'title': 'Joker', 'imbd': 8.4},
        {'title': 'Braveheart', 'imbd': 8.3},
        {'title': 'Toy Story', 'imbd': 8.3},
        {'title': 'Coco', 'imbd': 8.4},
        {'title': 'The Lion King', 'imbd': 8.5},
        {'title': 'Back to the Future', 'imbd': 8.5},
        {'title': 'Whiplash', 'imbd': 8.5},
        {'title': 'Parasite', 'imbd': 8.6},
        {'title': 'The Pianist', 'imbd': 8.5},
        {'title': 'City of God', 'imbd': 8.6},
        {'title': 'Se7en', 'imbd': 8.6},
        {'title': 'The Usual Suspects', 'imbd': 8.5},
        {'title': 'The Intouchables', 'imbd': 8.5},
        {'title': 'Spirited Away', 'imbd': 8.6},

        # 8.0-ზე ნაკლები — სტანდარდული
        {'title': 'The Hunger Games', 'imbd': 7.2},
        {'title': 'Lucy', 'imbd': 6.4},
        {'title': 'Jurassic World', 'imbd': 6.9},
        {'title': 'Suicide Squad', 'imbd': 5.9},
        {'title': 'Transformers: Age of Extinction', 'imbd': 5.6},
        {'title': 'Venom', 'imbd': 6.6},
        {'title': 'The Meg', 'imbd': 5.6},
        {'title': 'Batman v Superman: Dawn of Justice', 'imbd': 6.5},
        {'title': 'Twilight', 'imbd': 5.3},
        {'title': 'Pacific Rim: Uprising', 'imbd': 5.6},
        {'title': 'Terminator Genisys', 'imbd': 6.3},
        {'title': 'The Mummy (2017)', 'imbd': 5.4},
        {'title': 'Red Notice', 'imbd': 6.3},
        {'title': 'Mortal Kombat (2021)', 'imbd': 6.0},
        {'title': 'Justice League (2017)', 'imbd': 6.1},
        {'title': 'Eternals', 'imbd': 6.3},
        {'title': 'Black Adam', 'imbd': 6.2},
        {'title': 'Death Note (2017)', 'imbd': 4.5},
    ]
    
    context = {
        'films': films_data
    }
    return render(request, 'films.html', context)