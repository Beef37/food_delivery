import unittest
from app import app

class ApiTests(unittest.TestCase):
    def test_tariffs(self):
        with app.test_client() as client:
            for code, price in [('walking','150.00'),('car','400.00'),('express','600.00')]:
                response = client.post('/calculate', json={'distance':10,'delivery_type':code})
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json, {'price':price,'currency':'RUB'})
    def test_invalid(self):
        with app.test_client() as client:
            for distance in [-1,0,True,'NaN',None,1001]:
                self.assertEqual(client.post('/calculate',json={'distance':distance,'delivery_type':'car'}).status_code,400)
            self.assertEqual(client.post('/calculate',json={'distance':10,'delivery_type':'unknown'}).status_code,400)
