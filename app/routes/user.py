from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import ParkingLot, ParkingSpot, Reservation, db
from datetime import datetime

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/user_dashboard')
@login_required
def user_dashboard():
    lots = ParkingLot.query.all()
    active_reservation = Reservation.query.filter_by(user_id=current_user.id, end_time=None).first()
    return render_template('user_dashboard.html', lots=lots, active_reservation=active_reservation)

@user_bp.route('/reserve/<int:lot_id>', methods=['POST'])
@login_required
def reserve_spot(lot_id):
    active = Reservation.query.filter_by(user_id=current_user.id, end_time=None).first()
    if active:
        flash("Release your current spot first!")
        return redirect(url_for('user_bp.user_dashboard'))
    spot = ParkingSpot.query.filter_by(lot_id=lot_id, status='A').first()
    if not spot:
        flash("No available spots in this lot!")
        return redirect(url_for('user_bp.user_dashboard'))
    spot.status = 'O'
    reservation = Reservation(
        user_id=current_user.id,
        spot_id=spot.id,
        start_time=datetime.now(),
        end_time=None,
        cost=0.0
    )
    db.session.add(reservation)
    db.session.commit()
    flash(f"Spot {spot.id} reserved!")
    return redirect(url_for('user_bp.user_dashboard'))

@user_bp.route('/release', methods=['POST'])
@login_required
def release_spot():
    reservation = Reservation.query.filter_by(user_id=current_user.id, end_time=None).first()
    if reservation:
        reservation.end_time = datetime.now()
        duration = (reservation.end_time - reservation.start_time).total_seconds() / 3600.0
        spot = ParkingSpot.query.get(reservation.spot_id)
        lot = ParkingLot.query.get(spot.lot_id)
        price_per_hour = lot.price_per_hour
        reservation.cost = round(duration * price_per_hour, 2)
        spot.status = 'A'
        db.session.commit()
        flash(f"Spot released. Total cost: ₹{reservation.cost}")
    else:
        flash("No active reservation.")
    return redirect(url_for('user_bp.user_dashboard'))

@user_bp.route('/history')
@login_required
def reservation_history():
    reservations = Reservation.query.filter_by(user_id=current_user.id).order_by(Reservation.start_time.desc()).all()
    return render_template('reservation_history.html', reservations=reservations)
