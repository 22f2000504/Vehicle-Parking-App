from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import ParkingLot, ParkingSpot, User, db

admin_bp = Blueprint('admin_bp', __name__)

def admin_required(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Admin access required.")
            return redirect(url_for('auth.login'))
        return func(*args, **kwargs)
    return wrapper

@admin_bp.route('/admin_dashboard')
@login_required
@admin_required
def admin_dashboard():
    lots = ParkingLot.query.all()
    return render_template('admin_dashboard.html', lots=lots)

@admin_bp.route('/admin/lots/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_lot():
    if request.method == 'POST':
        name = request.form.get('name')
        address = request.form.get('address')
        pincode = request.form.get('pincode')
        price_per_hour = float(request.form.get('price_per_hour'))
        max_spots = int(request.form.get('max_spots'))
        lot = ParkingLot(
            name=name,
            address=address,
            pincode=pincode,
            price_per_hour=price_per_hour,
            max_spots=max_spots
        )
        db.session.add(lot)
        db.session.commit()
        for _ in range(max_spots):
            spot = ParkingSpot(lot_id=lot.id, status='A')
            db.session.add(spot)
        db.session.commit()
        flash("Parking lot created!")
        return redirect(url_for('admin_bp.admin_dashboard'))
    return render_template('lot_form.html', action="Create", lot=None)

@admin_bp.route('/admin/lots/edit/<int:lot_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    if request.method == 'POST':
        lot.name = request.form.get('name')
        lot.address = request.form.get('address')
        lot.pincode = request.form.get('pincode')
        lot.price_per_hour = float(request.form.get('price_per_hour'))
        new_max_spots = int(request.form.get('max_spots'))
        diff = new_max_spots - lot.max_spots
        if diff > 0:
            for _ in range(diff):
                spot = ParkingSpot(lot_id=lot.id, status='A')
                db.session.add(spot)
        elif diff < 0:
            available_spots = ParkingSpot.query.filter_by(lot_id=lot.id, status='A').all()
            if len(available_spots) >= abs(diff):
                for spot in available_spots[:abs(diff)]:
                    db.session.delete(spot)
            else:
                flash("Not enough available spots to reduce total spots.")
                return redirect(url_for('admin_bp.edit_lot', lot_id=lot.id))
        lot.max_spots = new_max_spots
        db.session.commit()
        flash("Lot updated!")
        return redirect(url_for('admin_bp.admin_dashboard'))
    return render_template('lot_form.html', action="Edit", lot=lot)

@admin_bp.route('/admin/users')
@login_required
@admin_required
def users_list():
    users = User.query.filter_by(is_admin=False).all()
    return render_template('users_list.html', users=users)
