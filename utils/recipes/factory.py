from random import choice


BRAZILIAN_RECIPES = (
    {
        'id': 1,
        'title': 'Feijoada completa',
        'description': (
            'Feijão preto cozido lentamente com carnes suínas e bovinas, '
            'servido com arroz, couve refogada, farofa e laranja.'
        ),
        'preparation_time': 180,
        'preparation_time_unit': 'Minutos',
        'servings': 6,
        'servings_unit': 'Porções',
        'category': {'name': 'Prato principal'},
        'cover': {'url': 'recipes/images/feijoada.jpg'},
        'ingredients': (
            {'name': 'Feijão preto', 'quantity': '500 g'},
            {'name': 'Carne seca', 'quantity': '300 g'},
            {'name': 'Costelinha suína', 'quantity': '300 g'},
            {'name': 'Linguiça calabresa', 'quantity': '200 g'},
        ),
        'preparation_steps': (
            'Deixe o feijão e as carnes salgadas de molho em água separadamente.',
            'Cozinhe o feijão com as carnes em fogo baixo até ficarem macios.',
            'Retire o excesso de gordura e ajuste o sal.',
            'Sirva com arroz, couve refogada, farofa e laranja.',
        ),
    },
    {
        'id': 2,
        'title': 'Coxinha de frango',
        'description': (
            'Massa macia recheada com frango desfiado e temperado, '
            'empanada e frita até ficar dourada e crocante.'
        ),
        'preparation_time': 90,
        'preparation_time_unit': 'Minutos',
        'servings': 20,
        'servings_unit': 'Unidades',
        'category': {'name': 'Salgado'},
        'cover': {'url': 'recipes/images/coxinha.jpg'},
        'ingredients': (
            {'name': 'Peito de frango', 'quantity': '500 g'},
            {'name': 'Farinha de trigo', 'quantity': '500 g'},
            {'name': 'Caldo de galinha', 'quantity': '1 litro'},
            {'name': 'Queijo parmesão', 'quantity': '100 g'},
        ),
        'preparation_steps': (
            'Cozinhe e desfie o frango.',
            'Prepare o recheio temperando o frango com cebola, alho e cheiro-verde.',
            'Cozinhe a massa com a farinha e o caldo até soltar da panela.',
            'Modele as coxinhas, empane e frite até dourarem.',
        ),
    },
    {
        'id': 3,
        'title': 'Pão de queijo mineiro',
        'description': (
            'Quitute assado feito com polvilho e queijo, com casca '
            'levemente crocante e interior macio e elástico.'
        ),
        'preparation_time': 45,
        'preparation_time_unit': 'Minutos',
        'servings': 30,
        'servings_unit': 'Unidades',
        'category': {'name': 'Lanche'},
        'cover': {'url': 'recipes/images/pao-de-queijo.jpg'},
        'ingredients': (
            {'name': 'Polvilho doce', 'quantity': '500 g'},
            {'name': 'Leite', 'quantity': '250 ml'},
            {'name': 'Óleo', 'quantity': '100 ml'},
            {'name': 'Queijo minas padrão', 'quantity': '300 g'},
        ),
        'preparation_steps': (
            'Ferva o leite com o óleo e despeje sobre o polvilho.',
            'Misture até esfriar e acrescente os ovos.',
            'Adicione o queijo e amasse até obter uma massa uniforme.',
            'Modele bolinhas e asse em forno preaquecido a 200 °C.',
        ),
    },
    {
        'id': 4,
        'title': 'Brigadeiro',
        'description': (
            'Doce de festa preparado com leite condensado, chocolate e '
            'manteiga, enrolado e coberto com granulado.'
        ),
        'preparation_time': 30,
        'preparation_time_unit': 'Minutos',
        'servings': 25,
        'servings_unit': 'Unidades',
        'category': {'name': 'Sobremesa'},
        'cover': {'url': 'recipes/images/brigadeiro.jpg'},
        'ingredients': (
            {'name': 'Leite condensado', 'quantity': '1 lata'},
            {'name': 'Chocolate em pó', 'quantity': '3 colheres de sopa'},
            {'name': 'Manteiga', 'quantity': '1 colher de sopa'},
            {'name': 'Granulado', 'quantity': '200 g'},
        ),
        'preparation_steps': (
            'Misture o leite condensado, o chocolate e a manteiga em uma panela.',
            'Cozinhe em fogo baixo, mexendo até desprender do fundo.',
            'Transfira para um prato untado e espere esfriar.',
            'Enrole em porções e passe no granulado.',
        ),
    },
    {
        'id': 5,
        'title': 'Moqueca baiana',
        'description': (
            'Ensopado de peixe com tomate, pimentão e cebola, cozido com '
            'leite de coco e azeite de dendê.'
        ),
        'preparation_time': 60,
        'preparation_time_unit': 'Minutos',
        'servings': 4,
        'servings_unit': 'Porções',
        'category': {'name': 'Prato principal'},
        'cover': {'url': 'recipes/images/moqueca.jpg'},
        'ingredients': (
            {'name': 'Peixe em postas', 'quantity': '800 g'},
            {'name': 'Tomate', 'quantity': '3 unidades'},
            {'name': 'Pimentão', 'quantity': '2 unidades'},
            {'name': 'Leite de coco', 'quantity': '400 ml'},
        ),
        'preparation_steps': (
            'Tempere o peixe com limão e sal.',
            'Monte camadas de peixe, tomate, cebola e pimentão em uma panela.',
            'Adicione o leite de coco e o azeite de dendê.',
            'Cozinhe em fogo baixo até o peixe ficar macio.',
        ),
    },
    {
        'id': 6,
        'title': 'Churrasco brasileiro',
        'description': (
            'Carnes temperadas com sal grosso e assadas na brasa, servidas '
            'fatiadas com acompanhamentos como farofa e vinagrete.'
        ),
        'preparation_time': 120,
        'preparation_time_unit': 'Minutos',
        'servings': 6,
        'servings_unit': 'Porções',
        'category': {'name': 'Churrasco'},
        'cover': {'url': 'recipes/images/churrasco.jpg'},
        'ingredients': (
            {'name': 'Carne bovina', 'quantity': '1,5 kg'},
            {'name': 'Linguiça', 'quantity': '500 g'},
            {'name': 'Sal grosso', 'quantity': '100 g'},
            {'name': 'Vinagrete', 'quantity': '300 g'},
        ),
        'preparation_steps': (
            'Tempere as carnes somente com sal grosso.',
            'Prepare a grelha em fogo médio.',
            'Grelhe as carnes até o ponto desejado.',
            'Fatie e sirva com vinagrete e farofa.',
        ),
    },
)

RECIPE_COVERS = tuple(recipe['cover']['url'] for recipe in BRAZILIAN_RECIPES)


def make_brazilian_recipes():
    return [recipe.copy() for recipe in BRAZILIAN_RECIPES]


def make_recipe(recipe_id=None):
    if recipe_id is None:
        return choice(BRAZILIAN_RECIPES).copy()

    for recipe in BRAZILIAN_RECIPES:
        if recipe['id'] == recipe_id:
            return recipe.copy()

    return None
