"""PTSD / anxiety / depression style screening tests (not diagnosis)."""
from flask import Blueprint, render_template, request, jsonify
from app.auth.utils import login_required

tests_bp = Blueprint('tests', __name__)

# PCL-5 inspired items (simplified labels). Scale: 0-4
PCL5_ITEMS = [
    "Repeated, disturbing memories",
    "Repeated, disturbing dreams",
    "Suddenly feeling the event is happening again",
    "Feeling very upset when reminded",
    "Strong physical reactions when reminded",
    "Avoiding memories, thoughts, or feelings",
    "Avoiding external reminders",
    "Trouble remembering important parts",
    "Strong negative beliefs about yourself/world",
    "Blaming yourself or others",
    "Strong negative feelings (fear, anger, guilt)",
    "Loss of interest in activities",
    "Feeling distant or cut off",
    "Trouble feeling positive emotions",
    "Irritable behavior or angry outbursts",
    "Taking too many risks",
    "Being \"superalert\" / on guard",
    "Feeling jumpy or easily startled",
    "Difficulty concentrating",
    "Trouble falling or staying asleep",
]


@tests_bp.route('/')
@login_required
def index():
    return render_template('tests/index.html')


@tests_bp.route('/ptsd')
@login_required
def ptsd():
    return render_template('tests/ptsd.html', items=PCL5_ITEMS)


@tests_bp.route('/score-test', methods=['POST'])
@login_required
def score_test():
    data = request.json or {}
    answers = data.get('answers', [])

    try:
        answers_int = [int(a) for a in answers]
    except Exception:
        return jsonify({'error': 'Invalid answers'}), 400

    total_score = sum(answers_int)
    max_score = len(answers_int) * 4

    # PCL-5 commonly uses 31-33+ as a cutoff (not diagnosis).
    status = 'Low'
    if total_score >= 33:
        status = 'High'
    elif total_score >= 15:
        status = 'Moderate'

    return jsonify(
        {
            'score': total_score,
            'max_score': max_score,
            'status': status,
        }
    )

