from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def films(request):
    films_data = [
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
    ]
    
    context = {
        'films': films_data
    }
    return render(request, 'films.html', context)