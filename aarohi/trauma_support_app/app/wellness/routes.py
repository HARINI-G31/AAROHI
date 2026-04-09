"""Mental wellness tools: soft music, meditation, nature sounds."""
from flask import Blueprint, render_template
from app.auth.utils import login_required

wellness_bp = Blueprint('wellness', __name__)


@wellness_bp.route('/')
@login_required
def index():
    playlists = [
        {
            'title': 'Calm Piano',
            'embed_url': 'https://open.spotify.com/embed/playlist/37i9dQZF1DX4sWSpwq3LiO',
        },
        {
            'title': 'Deep Focus',
            'embed_url': 'https://open.spotify.com/embed/playlist/37i9dQZF1DWZeKCadgRdKQ',
        },
        {
            'title': 'Peaceful Meditation',
            'embed_url': 'https://open.spotify.com/embed/playlist/37i9dQZF1DX0b1hHYQtJjp',
        },
    ]

    nature_sounds = [
        {'title': 'Rain', 'hint': 'Try with headphones'},
        {'title': 'Ocean Waves', 'hint': 'Slow breathing'},
        {'title': 'Forest Birds', 'hint': 'Grounding exercise'},
    ]

    return render_template(
        'wellness/index.html',
        playlists=playlists,
        nature_sounds=nature_sounds,
    )

