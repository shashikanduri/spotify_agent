from flask import current_app
from spotipy import Spotify
from app.utils.exceptions import SpotifyError
from pprint import pprint


# get access token on signin
def get_access_token(code : str) -> dict:

    sp_oauth = current_app.config['SP_OAUTH']
    token_info = sp_oauth.get_access_token(
        code = code,
        check_cache = False,
        as_dict = True
    )

    # USER INFO
    sp = Spotify(auth = token_info['access_token'])
    user_info = sp.current_user()
    
    if token_info and user_info:
        return token_info, user_info
    
    raise SpotifyError(token_info)
    

# get playlists
def get_playlists(access_token: str) -> dict:

    response = {
        "playlists" : []
    }

    sp = Spotify(auth = access_token)
    
    # PLAYLISTS
    playlists_data = sp.current_user_playlists()
    
    # Filter and simplify playlist data
    simplified_playlists = []
    if playlists_data and 'items' in playlists_data:
        for item in playlists_data['items']:
            if item:
                simplified_playlists.append({
                    "name": item.get('name'),
                    "description": item.get('description'),
                    "total_tracks": item.get('tracks', {}).get('total'),
                    "url": item.get('external_urls', {}).get('spotify'),
                    "owner": item.get('owner', {}).get('display_name')
                })
    
    response['playlists'] = simplified_playlists
    
    return response