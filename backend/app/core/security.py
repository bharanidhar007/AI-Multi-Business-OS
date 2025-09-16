from jose import jwt
import time, os
SECRET = os.environ.get('JWT_SECRET','devsecret')
def create_access_token(data: dict, expires: int = 3600):
    payload = data.copy()
    payload.update({'exp': int(time.time()) + expires})
    token = jwt.encode(payload, SECRET, algorithm='HS256')
    return token
def decode_token(token: str):
    try:
        return jwt.decode(token, SECRET, algorithms=['HS256'])
    except Exception as e:
        raise
