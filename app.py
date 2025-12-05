"""
RixInTech Flask Application
A Human Inside the Machine - Surviving AI with Honesty

This is the main Flask application file that handles all routes and logic.
"""

from flask import Flask, render_template, jsonify
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'

# Configuration
app.config['JSON_SORT_KEYS'] = False
app.config['TEMPLATES_AUTO_RELOAD'] = True

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def home():
    """
    Main landing page with hero section, strategy, platforms, and dashboard.
    """
    # Data for the dashboard section
    posting_times = [
        {
            'region': 'USA East Coast',
            'time_ist': '6:30 - 10:30 PM',
            'time_local': '8:00 AM - 12:00 PM EST'
        },
        {
            'region': 'USA West Coast',
            'time_ist': '10:30 PM - 2:30 AM',
            'time_local': '12:00 PM - 4:00 PM PST'
        }
    ]
    
    platform_priorities = [
        {
            'name': 'YouTube Shorts',
            'priority': 'Highest',
            'percentage': 100
        },
        {
            'name': 'Instagram Reels',
            'priority': 'High',
            'percentage': 85
        },
        {
            'name': 'LinkedIn Video',
            'priority': 'Medium',
            'percentage': 70
        }
    ]
    
    return render_template(
        'index.html',
        posting_times=posting_times,
        platform_priorities=platform_priorities
    )

@app.route('/api/strategy')
def get_strategy():
    """
    API endpoint that returns the global distribution strategy as JSON.
    Useful for integrating with other tools or dashboards.
    """
    strategy = {
        'title': 'Global Distribution Strategy',
        'description': 'Reaching audiences worldwide through strategic posting times, multi-platform distribution, and authentic storytelling.',
        'pillars': [
            {
                'title': 'Content Localization',
                'description': 'Universal themes resonate globally. Focus on emotional anchors: ambition, confusion, survival in tech.',
                'icon': 'globe'
            },
            {
                'title': 'Strategic Posting Times',
                'description': 'Post during US peak hours: 6:30-10:30 PM IST (East Coast) or 10:30 PM-2:30 AM IST (West Coast).',
                'icon': 'clock'
            },
            {
                'title': 'Brand Identity',
                'description': 'Minimal premium aesthetic with dark tone and golden yellow accent creates instant recognition across platforms.',
                'icon': 'zap'
            },
            {
                'title': 'Multi-Platform Reach',
                'description': 'One video, multiple platforms. Maximize reach without relying on a single platform.',
                'icon': 'trending-up'
            }
        ]
    }
    return jsonify(strategy)

@app.route('/api/platforms')
def get_platforms():
    """
    API endpoint that returns platform information as JSON.
    """
    platforms = [
        {
            'name': 'YouTube Shorts',
            'description': 'Highest priority. Excellent algorithm for global discovery and monetization.',
            'reach': 'Highest Reach',
            'icon': 'youtube'
        },
        {
            'name': 'Instagram Reels',
            'description': 'Strong in USA. Perfect for visually engaging, vibe-driven content.',
            'reach': 'High Engagement',
            'icon': 'instagram'
        },
        {
            'name': 'LinkedIn Video',
            'description': 'Professional audience. Perfect for career-focused, thought-provoking content.',
            'reach': 'Professional',
            'icon': 'linkedin'
        }
    ]
    return jsonify(platforms)

@app.route('/api/posting-times')
def get_posting_times():
    """
    API endpoint that returns optimal posting times as JSON.
    """
    times = {
        'timezone': 'IST (Indian Standard Time)',
        'times': [
            {
                'region': 'USA East Coast',
                'ist_time': '6:30 - 10:30 PM',
                'local_time': '8:00 AM - 12:00 PM EST',
                'explanation': 'Morning commute time for East Coast USA'
            },
            {
                'region': 'USA West Coast',
                'ist_time': '10:30 PM - 2:30 AM',
                'local_time': '12:00 PM - 4:00 PM PST',
                'explanation': 'Lunch break and afternoon time for West Coast USA'
            }
        ]
    }
    return jsonify(times)

@app.route('/health')
def health_check():
    """
    Health check endpoint. Useful for monitoring and deployment.
    """
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'RixInTech'
    })

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors."""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return render_template('500.html'), 500

# ============================================================================
# CONTEXT PROCESSORS
# ============================================================================

@app.context_processor
def inject_config():
    """
    Inject configuration variables into all templates.
    This makes variables available in Jinja2 templates.
    """
    return {
        'site_name': 'RixInTech',
        'site_tagline': 'A Human Inside the Machine',
        'current_year': datetime.now().year,
        'brand_color': '#FFD700'  # Golden yellow
    }

# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('static/images', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    
    # Run the Flask development server
    # In production, use a production WSGI server like Gunicorn
    app.run(
        debug=True,           # Enable debug mode (auto-reload on file changes)
        host='0.0.0.0',       # Listen on all network interfaces
        port=5000,            # Port to run on
        use_reloader=True     # Auto-reload on file changes
    )
