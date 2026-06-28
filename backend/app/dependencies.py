from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import secrets
from app.config import settings

security = HTTPBasic()

def verify_auth(credentials: HTTPBasicCredentials = Depends(security)):
    """HTTP Basic authentication – single user."""
    correct_username = secrets.compare_digest(credentials.username, settings.API_USERNAME)
    correct_password = secrets.compare_digest(credentials.password, settings.API_PASSWORD)
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

# Optional JWT dependency if you prefer token auth
# def verify_jwt(token: str = Depends(oauth2_scheme)): ...