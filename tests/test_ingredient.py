from praktikum.ingredient import Ingredient
from data import IngredientsData

class TestIngredient:
    def test_get_price(self):
        ingredient = Ingredient(IngredientsData.Ingredient_type, IngredientsData.Sauce_name, IngredientsData.Sauce_price)
        
        assert ingredient.get_price() == IngredientsData.Sauce_price


    def test_get_name(self):
        ingredient = Ingredient(IngredientsData.Ingredient_type, IngredientsData.Sauce_name, IngredientsData.Sauce_price)
        
        assert ingredient.get_name() == IngredientsData.Sauce_name


    def test_get_type(self):
        ingredient = Ingredient(IngredientsData.Ingredient_type, IngredientsData.Sauce_name, IngredientsData.Sauce_price)
       
        assert ingredient.get_type() == IngredientsData.Ingredient_type