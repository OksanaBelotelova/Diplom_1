from praktikum.bun import Bun
from data import BunsData

class TestBun:
    def test_get_name(self):
        bun = Bun(BunsData.black_bun_name,BunsData.black_bun_price)
       
        assert bun.get_name() == BunsData.black_bun_name

    def test_get_price(self):
        bun = Bun(BunsData.black_bun_name,BunsData.black_bun_price)
        
        assert bun.get_price() == BunsData.black_bun_price