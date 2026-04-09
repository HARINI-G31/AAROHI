"""Booking routes - schedule sessions with psychologists."""
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from datetime import datetime
from app import db
from app.models.booking import Booking
from app.models.user import User
from app.auth.utils import login_required

booking_bp = Blueprint('booking', __name__)


@booking_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    """View and create bookings."""
    user_id = session.get('user_id')
    if request.method == 'POST':
        psychologist_id = request.form.get('psychologist_id', type=int)
        date_str = request.form.get('date', '')
        time_str = request.form.get('time', '')
        if psychologist_id and date_str and time_str:
            try:
                dt = datetime.strptime(f'{date_str} {time_str}', '%Y-%m-%d %H:%M')
                booking = Booking(
                    user_id=user_id,
                    psychologist_id=psychologist_id,
                    session_datetime=dt,
                    status='scheduled'
                )
                db.session.add(booking)
                db.session.commit()
                flash('Session booked successfully.')
                return redirect(url_for('booking.index'))
            except ValueError:
                flash('Invalid date or time.')
        else:
            flash('Please fill all fields.')
    
    bookings = Booking.query.filter_by(user_id=user_id).order_by(Booking.session_datetime.desc()).all()
    psychologists = User.query.filter_by(is_psychologist=True).all()
    return render_template('booking/index.html', bookings=bookings, psychologists=psychologists)
