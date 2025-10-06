import pytest
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.database import Database
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from data import BunsData, IngredientsData


@pytest.fixture
def bun_mock():
    mock = Mock(Bun)
    mock.get_name.return_value = BunsData.black_bun_name
    mock.get_price.return_value = BunsData.black_bun_price
    return mock


@pytest.fixture
def ingredient_mock():
    mock = Mock(Ingredient)
    
    mock.get_name.return_value = IngredientsData.Sauce_name 
    mock.get_price.return_value = IngredientsData.Sauce_price
    mock.get_type.return_value = IngredientsData.Ingredient_type
    return mock
