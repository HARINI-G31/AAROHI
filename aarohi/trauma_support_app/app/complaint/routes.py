"""Anonymous complaint routes - file complaint, categories, evidence upload."""
import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from app import db
from app.models.complaint import Complaint
from app.auth.utils import encrypt_text, login_required

complaint_bp = Blueprint('complaint', __name__)


def allowed_file(filename):
    ext = filename.rsplit('.', 1)[-1].lower() if '.' in filename else ''
    return ext in current_app.config.get('ALLOWED_EXTENSIONS', {'png', 'jpg', 'jpeg', 'pdf', 'doc', 'docx'})


@complaint_bp.route('/file', methods=['GET', 'POST'])
@login_required
def file_complaint():
    """File an anonymous complaint."""
    if request.method == 'POST':
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()

        if not category or category not in Complaint.CATEGORIES:
            flash('Please select a valid category.', 'error')
            return redirect(url_for('complaint.file_complaint'))

        if not description:
            flash('Please describe your complaint.', 'error')
            return redirect(url_for('complaint.file_complaint'))

        evidence_path = None
        if 'evidence' in request.files:
            file = request.files['evidence']
            if file and file.filename:
                if allowed_file(file.filename):
                    upload_folder = current_app.config.get('UPLOAD_FOLDER')
                    os.makedirs(upload_folder, exist_ok=True)
                    ext = file.filename.rsplit('.', 1)[-1].lower()
                    safe_name = f"{uuid.uuid4().hex}.{ext}"
                    filepath = os.path.join(upload_folder, safe_name)
                    file.save(filepath)
                    evidence_path = safe_name
                else:
                    flash('File type not allowed. Use: png, jpg, jpeg, pdf, doc, docx', 'error')
                    return redirect(url_for('complaint.file_complaint'))

        description_encrypted = encrypt_text(description)
        user_id = session.get('user_id')  # Can be anonymous user

        complaint = Complaint(
            user_id=user_id,
            category=category,
            description_encrypted=description_encrypted,
            evidence_path=evidence_path,
            status='submitted'
        )
        db.session.add(complaint)
        db.session.commit()

        flash('Your complaint has been submitted anonymously. Support organizations may reach out.')
        return redirect(url_for('complaint.dashboard'))

    return render_template('complaint/file.html', categories=Complaint.CATEGORIES)


@complaint_bp.route('/dashboard')
@login_required
def dashboard():
    """View submitted complaints (status only - no sensitive details)."""
    user_id = session.get('user_id')
    complaints = Complaint.query.filter_by(user_id=user_id).order_by(Complaint.created_at.desc()).all()
    return render_template('complaint/dashboard.html', complaints=complaints, categories=Complaint.CATEGORIES)
