from flask import Blueprint, request, jsonify
from database import get_db_connection

api = Blueprint('api', __name__)

@api.route('/bookings', methods=['POST'])
def create_booking():
    data = request.json
    name = data.get('name')
    email = data.get('email')
    room_type = data.get('room_type')
    check_in = data.get('check_in')
    check_out = data.get('check_out')

    if not all([name, email, room_type, check_in, check_out]):
        return jsonify({'error': 'All fields are required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO bookings (name, email, room_type, check_in, check_out)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, email, room_type, check_in, check_out))
    conn.commit()
    booking_id = cursor.lastrowid
    conn.close()

    return jsonify({'message': 'Booking successful', 'id': booking_id}), 201

@api.route('/bookings', methods=['GET'])
def get_bookings():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM bookings ORDER BY id DESC')
    bookings = cursor.fetchall()
    conn.close()

    result = []
    for row in bookings:
        result.append(dict(row))
        
    return jsonify(result), 200

@api.route('/bookings/<int:booking_id>/status', methods=['PUT'])
def update_status(booking_id):
    data = request.json
    status = data.get('status')
    if not status:
        return jsonify({'error': 'Status is required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE bookings SET status = ? WHERE id = ?', (status, booking_id))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()

    if rows_affected == 0:
        return jsonify({'error': 'Booking not found'}), 404

    return jsonify({'message': 'Status updated successfully'}), 200
