# SSO oauth documentation

## Overview
This document describes how is implemented SSO (Single Sign-On) using OAuth for various providers.

The flow generally separated for:
- frontend
  - web
  - mobile
- backend

1) Frontend redirecting the user to the provider's authorization page
2) user authorizes him self in provider auth page
3) Provider redirects user with a code to the Backend or Frontend (if platform is mobile)
4) Backend exchanging that code for access tokens 
5) Backend get user information from provider
6) Backend creating user in the system if a user not exists 
7) Backend redirecting user with access tokens in query params to the Frontend OR responding to Frontend (if platform is mobile) with payload.

## Providers available list
- Google


## Google

### Frontend - web
- Frontend get redirection link from Backend endpoint
   `{BACKEND_DOMAIN}/api/v1/sso/link/{provider}/`
- Frontend redirect user to that link Google auth page
- Frontend handle callback as user redirect from Backend
  `{FRONTEND_URL}/auth/callback`
  - with params:
    - `is_success`: bool - true if success, false if error
    - `access`: Optional[str] - access token from provider
    - `refresh`: Optional[str] - refresh token from provider


### Frontend - mobile
- authorize user
- send auth code and etc to Backend endpoint
`{BACKEND_DOMAIN}/api/v1/sso/callback/{platform}/{provider}/`
- Frontend handle response from Backend
  - with params:
    - `access`: Optional[str] - access token from provider
    - `refresh`: Optional[str] - refresh token from provider

### Backend
1) serve endpoint for retrieving link
`{BACKEND_DOMAIN}/api/v1/sso/link/{provider}/`
2) serve redirect on callback endpoint
`{BACKEND_DOMAIN}/api/v1/sso/callback/{platform}/{provider}/`

#### If success:
Backend get or create user
Backend redirect user to `{FRONTEND_URL}/auth/callback?is_success=true&access={access}&refresh={refresh}`

#### If error:
Backend redirect to `{FRONTEND_URL}/auth/callback?is_success=false` (web platform)
Backend respond to `{FRONTEND_URL}/auth/callback?is_success=false` (mobile platform)


