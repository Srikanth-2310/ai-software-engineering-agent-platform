from authentication.jwt_handler import create_access_token

token = create_access_token(
    {
        "sub": "srikanth@gmail.com"
    }
)

print(token)