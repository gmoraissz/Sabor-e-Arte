from django.shortcuts import render
from django.http import Http404
from utils.recipes.factory import make_brazilian_recipes, make_recipe

def home(request):
    search_term = request.GET.get('search', '').strip()
    recipes = make_brazilian_recipes()

    if search_term:
        recipes = [
            recipe for recipe in recipes
            if search_term.lower() in recipe['title'].lower()
        ]

    return render(request, 'recipes/pages/home.html', context={
         'recipes': recipes,
         'search_term': search_term,
         })


def recipe(request, id):
    selected_recipe = make_recipe(id)
    if selected_recipe is None:
        raise Http404('Receita não encontrada')

    return render(request, 'recipes/pages/recipe-view.html', context={
        'recipe': selected_recipe,
        'detail': True,
    })

