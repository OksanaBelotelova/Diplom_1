from unittest.mock import Mock, patch
from praktikum.burger import Burger

class TestBurger:


    def test_set_buns(self):
        mock_bun = Mock()
        bun_data = [('white bun', 200)]
        mock_bun.return_value = bun_data
        burger = Burger()
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun

    
    def test_add_ingredients(self):
        mock_ingredients = Mock()
        ingredients_data = [('SAUCE', 'chili sauce', 300)]
        mock_ingredients.return_value = ingredients_data
        burger = Burger()
        burger.add_ingredient(ingredients_data)
        
        assert ingredients_data in burger.ingredients 


    def test_remove_ingredient(self):
        mock_ingredients = Mock()
        ingredients_data = [('SAUCE', 'chili sauce', 300)]
        mock_ingredients.return_value = ingredients_data
        burger = Burger()
        burger.add_ingredient(ingredients_data)
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 0

    
    def test_move_ingredient(self):
        mock_ingredients = Mock()
        ingredients_sauce = [('SAUCE', 'chili sauce', 300)]
        ingredients_filling = [('FILLING', 'sausage', 300)]
        mock_ingredients.return_value = ingredients_sauce
        mock_ingredients.return_value = ingredients_filling
        burger = Burger()
        burger.add_ingredient(ingredients_sauce)
        burger.add_ingredient(ingredients_filling)
        burger.move_ingredient(1,0)

        assert burger.ingredients[0] == ingredients_filling

    
    def test_get_price(self):
        # mock_bun = Mock()
        # mock_bun.get_price.return_value = 400
        # burger = Burger()
        # assert burger.get_price() == 400
        mock_ingredients = Mock()
        ingredients_sauce = [('SAUCE', 'chili sauce', 300)]
        ingredients_filling = [('FILLING', 'sausage', 300)]
        mock_ingredients.return_value = ingredients_sauce
        mock_ingredients.return_value = ingredients_filling
        mock_bun = Mock()
        bun_data = [('white bun', 200)]
        mock_bun.return_value = bun_data
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(ingredients_sauce)
        burger.add_ingredient(ingredients_filling)
        assert burger.get_price() == 1000

    def test_get_receipt(self):
        mock_ingredients = Mock()
        ingredients_sauce = [('SAUCE', 'chili sauce', 300)]
        ingredients_filling = [('FILLING', 'sausage', 300)]
        mock_ingredients.return_value = ingredients_sauce
        mock_ingredients.return_value = ingredients_filling
        mock_bun = Mock()
        bun_data = [('white bun', 200)]
        mock_bun.return_value = bun_data
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(ingredients_sauce)
        burger.add_ingredient(ingredients_filling)
        assert burger.get_receipt() == ['white bun', 'chili sauce', 300] 
