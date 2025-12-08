from praktikum.burger import Burger
from data import IngredientsData


class TestBurger:

    def test_set_buns(self, bun_mock):
        burger = Burger()
        
        burger.set_buns(bun_mock)

        assert burger.bun == bun_mock


    def test_add_ingredients(self):
        burger = Burger()
        
        burger.add_ingredient(IngredientsData.ingredients_data[0])

        assert IngredientsData.ingredients_data[0] in burger.ingredients


    def test_remove_ingredient(self):
        burger = Burger()

        burger.add_ingredient(IngredientsData.ingredients_data[0])
        burger.add_ingredient(IngredientsData.ingredients_data[1])
        burger.remove_ingredient(0)

        assert len(burger.ingredients) == 1


    def test_move_ingredient(self):
        burger = Burger()

        burger.add_ingredient(IngredientsData.ingredients_data[0])
        burger.add_ingredient(IngredientsData.ingredients_data[2])
        burger.move_ingredient(1, 0)

        assert burger.ingredients[0] == (IngredientsData.ingredients_data[2])


    def test_get_price(self, bun_mock, ingredient_mock):
        burger = Burger()

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
        price = burger.get_price()
        expected_price = 250.5

        assert price == expected_price


    def test_get_receipt(self, bun_mock, ingredient_mock):
        burger = Burger()

        burger.set_buns(bun_mock)
        burger.add_ingredient(ingredient_mock)
        receipt = burger.get_receipt()
        expected_receipt = '\n'.join(
            [
                '(==== black bun ====)',
                '= sauce hot sauce =',
                '(==== black bun ====)',
                '',
                'Price: 250.5'
            ])

        assert receipt == expected_receipt