from flask import Blueprint, jsonify, current_app, request, session, redirect
from urllib.parse import urlencode, urljoin
import traceback
from app.services import spotify_service
from app.utils.exceptions import APIError

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/authorize', methods=['GET'])
def authorize():
    try:
        params = {
            "client_id": current_app.config['CLIENT_ID'],
            "response_type": "code",
            "redirect_uri": current_app.config['SP_OAUTH'].redirect_uri,
            "state": "lol",
            "scope": current_app.config['SPOTIFY_SCOPES'],
            "show_dialog": True
        }
        auth_url = urljoin(current_app.config['SPOTIFY_AUTH_URL'], '?' + urlencode(params))
        return jsonify({"url": auth_url}), 200
    except Exception as e:
        raise APIError(e, str(e), traceback.format_tb(e.__traceback__))

@auth_bp.route('/callback', methods=['GET'])
def callback():
    try:
        code = request.args.get('code')
        token_info, user_info = spotify_service.get_access_token(code=code)

        if token_info and user_info:
            session['token_info'] = token_info
            session['user_info'] = {'user_id': user_info['id'], 'user_name': user_info['display_name']}

        fe_callback = urljoin(current_app.config['FE_URL'], '?' + urlencode({"status": "ok", "display_name": user_info['display_name']}))
        return redirect(fe_callback)
    except Exception as e:
        raise APIError(e, str(e), traceback.format_tb(e.__traceback__))

@auth_bp.route("/logout", methods=['GET'])
def logout():
    try:
        session.clear()
        return jsonify({"message": "signed out !", "data": None, "status": 1}), 200
    except Exception as e:
        raise APIError(e, str(e), traceback.format_tb(e.__traceback__))
