from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.domain.user_repo import UserRepository
from app.utils.security import verify_password, hash_password
from app.utils.jwt_utils import create_access_token, decode_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


@router.post("/register")
async def register(email: str, password: str):
    existing = await UserRepository.get_by_email(email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = hash_password(password)
    user = {"email": email, "password": hashed}

    user_id = await UserRepository.create(user)
    return {"message": "User created", "id": user_id}


@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user = await UserRepository.get_by_email(form.username)

    if not user or not verify_password(form.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": str(user["_id"])})
    return {"access_token": token, "token_type": "bearer"}


async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    user_id = payload.get("sub")
    return {"user_id": user_id}
