from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from flask import session
from app.services import spotify_service

@tool
def get_playlists_tool():
    """
    Retrieves the user's playlists.
    Use this tool when the user asks to see their playlists.
    """
    try:
        # Retrieve access token from session
        token_info = session.get('token_info')
        if not token_info:
            return "Error: User is not authenticated. Please ask them to log in."
        
        access_token = token_info.get('access_token')
        if not access_token:
             return "Error: Access token missing."

        playlists = spotify_service.get_playlists(access_token)
        return str(playlists)
    except Exception as e:
        return f"Error fetching playlists: {str(e)}"

tools = [get_playlists_tool, TavilySearch(max_results = 1)]
