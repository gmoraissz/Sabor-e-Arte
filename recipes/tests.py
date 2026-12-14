from django.contrib.staticfiles import finders
from django.test import SimpleTestCase
from django.templatetags.static import static

from utils.recipes.factory import BRAZILIAN_RECIPES, RECIPE_COVERS


class RecipeCoverTests(SimpleTestCase):
    def test_site_uses_professional_name(self):
        response = self.client.get('/')
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn('Sabor & Arte', html)
        self.assertIn('Sabor &amp; Arte', html)
        self.assertNotIn('Bem-Vindo Ao App Receitas', html)

    def test_home_uses_local_recipe_images(self):
        response = self.client.get('/')
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(BRAZILIAN_RECIPES), 6)
        self.assertIn('static/recipes/images/', html)
        self.assertNotIn('loremflickr.com', html)
        self.assertEqual(html.count('class="recipe recipe-list-item"'), 6)
        for recipe in BRAZILIAN_RECIPES:
            cover = recipe['cover']['url']
            self.assertIn(recipe['title'], html)
            self.assertIn(recipe['description'], html)
            self.assertIn('src="{}"'.format(static(cover)), html)
            self.assertIsNotNone(finders.find(cover))
        self.assertEqual(len(RECIPE_COVERS), 6)

    def test_home_references_available_stylesheets(self):
        response = self.client.get('/')
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        for stylesheet in (
            'global/css/global-styles.css',
            'recipes/css/styles.css',
        ):
            with self.subTest(stylesheet=stylesheet):
                self.assertIn(static(stylesheet), html)
                self.assertIsNotNone(finders.find(stylesheet))


class RecipeDetailTests(SimpleTestCase):
    def test_search_filters_recipes_by_name(self):
        response = self.client.get('/', {'search': 'brigadeiro'})
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn('Brigadeiro', html)
        self.assertNotIn('Feijoada completa', html)
        self.assertEqual(html.count('class="recipe recipe-list-item"'), 1)

    def test_search_is_case_insensitive(self):
        response = self.client.get('/', {'search': 'MOQUECA'})
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn('Moqueca baiana', html)
        self.assertEqual(html.count('class="recipe recipe-list-item"'), 1)

    def test_search_with_no_results_shows_message_and_reset_link(self):
        response = self.client.get('/', {'search': 'lasanha'})
        html = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn('Não existe uma receita com esse nome', html)
        self.assertIn('Pesquisar novamente', html)
        self.assertIn('lasanha', html)
        self.assertEqual(html.count('class="recipe recipe-list-item"'), 0)

    def test_each_recipe_detail_has_ingredients_and_preparation_steps(self):
        for recipe in BRAZILIAN_RECIPES:
            with self.subTest(recipe=recipe['title']):
                response = self.client.get('/recipes/{}/'.format(recipe['id']))
                html = response.content.decode()

                self.assertEqual(response.status_code, 200)
                self.assertIn('Ingredientes e quantidades', html)
                self.assertIn('Modo de preparo', html)
                for ingredient in recipe['ingredients']:
                    self.assertIn(ingredient['quantity'], html)
                    self.assertIn(ingredient['name'], html)
                for step in recipe['preparation_steps']:
                    self.assertIn(step, html)
