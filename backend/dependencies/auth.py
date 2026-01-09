from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from backend.auth.jwt import verify_token, verify_user_id_in_token_matches_url
from backend.utils.exceptions import unauthorized_exception, forbidden_exception

# Security scheme for Swagger UI
security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Dependency to get the current user from the JWT token"""
    token = credentials.credentials
    token_data = verify_token(token)
    if token_data is None:
        raise unauthorized_exception()
    return token_data.user_id

def verify_user_id_match(token_credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Dependency to verify that the user_id in the token matches the user_id in the URL"""
    token = token_credentials.credentials
    def check_user_id_match(url_user_id: str):
        if not verify_user_id_in_token_matches_url(token, url_user_id):
            raise forbidden_exception("User ID in token does not match user ID in URL")
    return check_user_id_match