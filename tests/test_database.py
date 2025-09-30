import pytest
from unittest.mock import Mock, patch
from praktikum.database import Database

class TestDatabase:
    @patch('praktikum.bun.Bun')
    def test_available_buns(self,mock_bun_class):
        mock_bun = Mock()
        bun_data = [('white bun', 200)]
        mock_bun.return_value = bun_data
        mock_bun_class.return_value = mock_bun
        data = Database()

        assert data.available_buns() == bun_data