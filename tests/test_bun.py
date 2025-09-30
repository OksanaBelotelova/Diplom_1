import pytest
from praktikum.bun import Bun

class TestBun:
    def test_get_name(self):
        bun = Bun('black bun', 13.5)
        assert bun.get_name() == 'black bun'

    def test_get_price(self):
        bun = Bun('black bun', 13.5)
        assert bun.get_price() == 13.5