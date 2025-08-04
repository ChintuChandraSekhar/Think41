from flask import Flask, jsonify, request, abort
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

DATABASE = 'ecommerce.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/customers', methods=['GET'])
def get_customers():
    # Pagination parameters
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    offset = (page - 1) * per_page

    conn = get_db_connection()
    customers = conn.execute('SELECT * FROM users LIMIT ? OFFSET ?', (per_page, offset)).fetchall()
    conn.close()

    results = [dict(row) for row in customers]
    return jsonify({
        'page': page,
        'per_page': per_page,
        'customers': results
    }), 200

@app.route('/customers/<int:customer_id>', methods=['GET'])
def get_customer(customer_id):
    conn = get_db_connection()
    customer = conn.execute('SELECT * FROM users WHERE id = ?', (customer_id,)).fetchone()
    if customer is None:
        conn.close()
        abort(404, description="Customer not found")

    # Get order count for this customer
    order_count = conn.execute('SELECT COUNT(*) FROM orders WHERE user_id = ?', (customer_id,)).fetchone()[0]
    conn.close()

    customer_data = dict(customer)
    customer_data['order_count'] = order_count

    return jsonify(customer_data), 200

@app.errorhandler(404)
def resource_not_found(e):
    return jsonify(error=str(e)), 404

@app.errorhandler(400)
def bad_request(e):
    return jsonify(error=str(e)), 400

if __name__ == '__main__':
    app.run(debug=True)
