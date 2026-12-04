from flask import Flask, request, make_response
from markupsafe import escape

app = Flask(__name__)

@app.after_request
def add_security_headers(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'; frame-ancestors 'none'; form-action 'self'"
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Referrer-Policy'] = 'no-referrer'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Cross-Origin-Resource-Policy'] = 'same-origin'
    response.headers['Cross-Origin-Opener-Policy'] = 'same-origin'
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    return response

@app.route('/')
def index():
    # MITIGACION: Se limita longitud y se escapa la entrada con markupsafe.escape
    user_input = request.args.get('input', '', type=str)[:100]
    safe_input = escape(user_input)
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8"><title>SecureDev</title></head><body><h1>{safe_input}</h1></body></html>'
    return make_response(html, 200)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
