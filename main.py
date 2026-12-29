import logging
import json

from flask import Flask, render_template, redirect, jsonify, abort, send_from_directory


app = Flask(__name__)

# Pages available on the website
PAGES = {
    'home',
    'about',
    'current-members',
    'alumni',
    'gallery',
    'news',
    'auditions',
    'contact',
    'discography'
}

PAGE_SEO = {
    'home': {
        'page_title': "MIT Syncopasian",
        'page_description': "Meet Syncopasian, MIT's co-ed East Asian interest a cappella group. Explore our music, performances, members, and auditions."
    },
    'about': {
        'page_title': "About | MIT Syncopasian",
        'page_description': "Learn about Syncopasian, MIT's East Asian interest a cappella group, our history, and our musical community."
    },
    'current-members': {
        'page_title': "Current Members | MIT Syncopasian",
        'page_description': "Meet the current members of Syncopasian, MIT's East Asian interest a cappella group."
    },
    'alumni': {
        'page_title': "Alumni | MIT Syncopasian",
        'page_description': "Explore the Syncopasian alumni community and the members who have been part of our group."
    },
    'gallery': {
        'page_title': "Gallery | MIT Syncopasian",
        'page_description': "See photos of Syncopasian performances, events, and memories at MIT."
    },
    'news': {
        'page_title': "News & Updates | MIT Syncopasian",
        'page_description': "Stay up to date with Syncopasian performances, announcements, and events."
    },
    'auditions': {
        'page_title': "Auditions | MIT Syncopasian",
        'page_description': "Find information about joining Syncopasian, MIT's East Asian interest a cappella group."
    },
    'contact': {
        'page_title': "Contact | MIT Syncopasian",
        'page_description': "Get in touch with Syncopasian at MIT about performances, collaborations, and membership."
    },
    'discography': {
        'page_title': "Music & Discography | MIT Syncopasian",
        'page_description': "Explore Syncopasian's music, recordings, and discography."
    }
}


@app.route('/data/<path:path>')
def serve_data(path):
    with open(f'static/data/{path}', 'r') as f:
        data = json.load(f)
    return jsonify(data)


# Serve AngularJS page templates
@app.route('/partials/<page>')
def serve_partial(page):
    if page not in PAGES:
        abort(404)

    return render_template(page + '.html')


# Serve the main application
# Serve the main application
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    if path == 'rfp':
        return redirect(
            'https://atlas.mit.edu/atlas/Main.action?tab=home&sub=group_my_reimburse'
        )

    if path == '' or path in PAGES:
        page = path if path else 'home'
        seo = PAGE_SEO[page]

        return render_template(
            'index.html',
            page_title=seo['page_title'],
            page_description=seo['page_description'],
            canonical_url='https://syncopasian.com' + ('' if page == 'home' else '/' + page)
        )

    abort(404)


@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory('.', 'sitemap.xml')


@app.route('/robots.txt')
def robots():
    return send_from_directory('.', 'robots.txt')


@app.errorhandler(500)
def server_error(e):
    logging.exception('An error occurred during a request.')
    return 'Internal server error', 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=7777, debug=True)