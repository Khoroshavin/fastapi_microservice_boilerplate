from domains.auth.routers.auth_routers import AuthRouter
from domains.auth.routers.sso_routers import SSORouter

from domains.users.routers.user_routers import UserRouter, UserAvatarRouter
from domains.users.routers.user_password_routers import UserPasswordRouter
from domains.users.routers.user_verification_routers import UserVerificationRouter


rest_v1_routers: list = [
    AuthRouter.r,
    SSORouter.r,
    UserRouter.r,
    UserAvatarRouter.r,
    UserVerificationRouter.r,
    UserPasswordRouter.r,
]
