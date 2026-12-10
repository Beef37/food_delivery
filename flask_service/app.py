from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from flask import Flask, request, jsonify
from tariffs import TARIFFS

app = Flask(__name__)

@app.post('/calculate')
def calculate():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error='Expected a JSON object'), 400
    code = data.get('delivery_type')
    if not isinstance(code, str) or code not in TARIFFS:
        return jsonify(error='Unknown delivery type'), 400
    try:
        raw = data['distance']
        if isinstance(raw, bool) or not isinstance(raw, (str, int, float)):
            raise ValueError
        distance = Decimal(str(raw))
        if not distance.is_finite() or not 0 < distance <= 1000:
            raise ValueError
    except (KeyError, ValueError, InvalidOperation):
        return jsonify(error='Distance must be greater than 0 and at most 1000 km'), 400
    price = TARIFFS[code]().calculate_price(distance).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return jsonify(price=str(price), currency='RUB')

@app.errorhandler(500)
def internal_error(error):
    return jsonify(error='Internal server error'), 500

if __name__ == '__main__':
    app.run(port=5000)
