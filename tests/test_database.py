import pytest
from praktikum.database import Database


class TestDatabase:
    @pytest.mark.parametrize('bun_name', ['black bun', 'white bun', 'red bun'])
    def test_available_buns(self, bun_name):
        data = Database()
        
        buns = data.available_buns()
        bun_names = list(map(lambda bun: bun.name, buns))
        
        assert bun_name in bun_names
        

    @pytest.mark.parametrize('ingredient_name', ['cutlet', 'dinosaur', 'sausage'])
    def test_available_ingredients(self, ingredient_name):
        data = Database()
        
        ingredients = data.available_ingredients()
        ingredient_names = list(map(lambda ingredient: ingredient.name, ingredients))

        assert ingredient_name in ingredient_names