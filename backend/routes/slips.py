from flask import Blueprint, request, jsonify, render_template
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import get_db_connection, get_next_bill_no
from datetime import datetime

slips_bp = Blueprint('slips', __name__)

@slips_bp.route('/api/add-slip', methods=['POST'])
def add_slip():
    """Add a new purchase slip"""
    try:
        data = request.json

        quantity = float(data.get('quantity', 0))
        rate = float(data.get('rate', 0))
        subtotal = quantity * rate

        freight_charges = float(data.get('freight_charges', 0))
        loading_unloading = float(data.get('loading_unloading', 0))
        weight_shortage = float(data.get('weight_shortage', 0))
        moisture_deduction = float(data.get('moisture_deduction', 0))
        other_deductions = float(data.get('other_deductions', 0))

        total_deductions = (freight_charges + loading_unloading + weight_shortage +
                          moisture_deduction + other_deductions)
        net_total = subtotal - total_deductions

        bill_no = get_next_bill_no()

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO purchase_slips (
                date, bill_no, supplier_name, address, vehicle_no, driver_name,
                material_desc, quantity, rate, subtotal, freight_charges,
                loading_unloading, weight_shortage, moisture_deduction,
                other_deductions, total_deductions, net_total, prepared_by, remarks
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('date'),
            bill_no,
            data.get('supplier_name'),
            data.get('address'),
            data.get('vehicle_no'),
            data.get('driver_name'),
            data.get('material_desc'),
            quantity,
            rate,
            subtotal,
            freight_charges,
            loading_unloading,
            weight_shortage,
            moisture_deduction,
            other_deductions,
            total_deductions,
            net_total,
            data.get('prepared_by'),
            data.get('remarks')
        ))

        slip_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return jsonify({
            'success': True,
            'message': 'Purchase slip saved successfully',
            'slip_id': slip_id,
            'bill_no': bill_no
        }), 201

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400

@slips_bp.route('/api/slips', methods=['GET'])
def get_slips():
    """Get all purchase slips"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, date, bill_no, supplier_name, material_desc,
                   quantity, net_total, created_at
            FROM purchase_slips
            ORDER BY id DESC
        ''')

        slips = [dict(row) for row in cursor.fetchall()]
        conn.close()

        return jsonify({
            'success': True,
            'slips': slips
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400

@slips_bp.route('/api/slip/<int:slip_id>', methods=['GET'])
def get_slip(slip_id):
    """Get a single purchase slip by ID"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM purchase_slips WHERE id = ?', (slip_id,))
        slip = cursor.fetchone()
        conn.close()

        if slip is None:
            return jsonify({
                'success': False,
                'message': 'Slip not found'
            }), 404

        return jsonify({
            'success': True,
            'slip': dict(slip)
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400

@slips_bp.route('/api/slip/<int:slip_id>', methods=['DELETE'])
def delete_slip(slip_id):
    """Delete a purchase slip"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM purchase_slips WHERE id = ?', (slip_id,))
        conn.commit()
        conn.close()

        return jsonify({
            'success': True,
            'message': 'Slip deleted successfully'
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400

@slips_bp.route('/print/<int:slip_id>')
def print_slip(slip_id):
    """Render print template for a slip"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM purchase_slips WHERE id = ?', (slip_id,))
        slip = cursor.fetchone()
        conn.close()

        if slip is None:
            return "Slip not found", 404

        return render_template('print_template.html', slip=dict(slip))

    except Exception as e:
        return str(e), 400
