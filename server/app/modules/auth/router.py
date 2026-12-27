from app.core.config import Environment, settings
from app.core.error import AuthError, NoLoginError
from app.modules.auth.dependencies import auth_service_dependency
from app.modules.auth.schemas import Session
from app.modules.users.schemas import CreateUserRequest, LoginUserRequest
from fastapi import APIRouter, Cookie, Response
from fastapi.responses import JSONResponse
from starlette import status

auth_router = APIRouter(prefix="/auth", tags=["auth"])


def _set_auth_cookie(refresh_token: str, response: Response):
    response.set_cookie(
        "refresh_token",
        refresh_token,
        httponly=True,
        max_age=settings.REFRESH_TOKEN_EXPIRE_SECONDS,
        secure=settings.ENVIRONMENT == Environment.PRODUCTION,
        samesite="lax",
    )


def _clear_auth_cookie(response: Response):
    response.delete_cookie(
        "refresh_token",
        httponly=True,
        secure=settings.ENVIRONMENT == Environment.PRODUCTION,
        samesite="lax",
    )


@auth_router.post(
    "/register", status_code=status.HTTP_201_CREATED, response_model=Session
)
async def register(
    create_user_request: CreateUserRequest,
    response: Response,
    auth_service: auth_service_dependency,
):

    user = await auth_service.register(create_user_request=create_user_request)

    access_token, refresh_token = await auth_service.create_session(user=user)

    _set_auth_cookie(refresh_token, response)

    return Session(access_token=access_token, token_type="Bearer")


@auth_router.post("/login", status_code=status.HTTP_200_OK, response_model=Session)
async def login(
    login_user_request: LoginUserRequest,
    auth_service: auth_service_dependency,
    response: Response,
):

    user = await auth_service.authenticate_user(
        email=login_user_request.email, password=login_user_request.password
    )

    if not user:
        raise AuthError

    access_token, refresh_token = await auth_service.create_session(user=user)

    _set_auth_cookie(refresh_token, response)

    return Session(access_token=access_token, token_type="Bearer")


@auth_router.post("/refresh", response_model=Session, status_code=status.HTTP_200_OK)
async def refresh(
    auth_service: auth_service_dependency,
    refresh_token: str | None = Cookie(None),
):
    if not refresh_token:
        raise NoLoginError()

    try:
        access_token: str = await auth_service.refresh(refresh_token)
    except AuthError as exc:
        error_response = JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail},
            headers=exc.headers,
        )
        _clear_auth_cookie(error_response)
        return error_response

    return Session(access_token=access_token, token_type="Bearer")


@auth_router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(
    auth_service: auth_service_dependency,
    response: Response,
    refresh_token: str | None = Cookie(None),
):

    if refresh_token:
        await auth_service.logout(refresh_token)
        _clear_auth_cookie(response)
