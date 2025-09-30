import pytest
from praktikum.ingredient import Ingredient

class TestIngredient:
    def test_get_price(self):
        ingredient = Ingredient('SAUCE','hot sauce', 5.5)
        assert ingredient.get_price() == 5.5

    def test_get_name(self):
        ingredient = Ingredient('SAUCE','hot sauce', 5.5)
        assert ingredient.get_name() == 'hot sauce'

    def test_get_type(self):
        ingredient = Ingredient('SAUCE','hot sauce', 5.5)
        assert ingredient.get_type() == 'SAUCE'