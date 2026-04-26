from fastapi import APIRouter

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


@router.post("/register")
def register():
    pass


@router.post("/login")
def login():
    pass


@router.post("/logout")
def logout():
    pass


@router.post("/logout-all")
def logout_all():
    pass


@router.get("/me")
def me():
    pass


@router.get("/me/permissions")
def get_my_permissions():
    pass


@router.post("/refresh-token")
def refresh_token():
    pass


@router.post("/introspect-token")
def introspect_token():
    pass


@router.post("/forgot-password")
def forgot_password():
    pass


@router.post("/reset-password")
def reset_password():
    pass


@router.post("/change-password")
def change_password():
    pass


## Account Verification


@router.patch("/account")
def update_account():
    pass


@router.delete("/account")
def delete_account():
    pass


## Email Verification


@router.post("/verify-email")
def verify_email():
    pass


@router.post("/change-email")
def change_email():
    pass


@router.post("/confirm-email-change")
def confirm_email_change():
    pass


@router.post("/resend-verification")
def resend_verification():
    pass


## Session Auth Routes


@router.get("/sessions")
def get_sessions():
    pass


@router.get("/sessions/{session_id}")
def get_sessions(session_id: str):
    pass


@router.delete("/sessions/{session_id}")
def delete_sessions(session_id: str):
    pass


## Two factor Auth


@router.post("/enable-2fa")
def enable_two_factor_authentication():
    pass


@router.post("/verify-2fa")
def verify_two_factor_authentication():
    pass


@router.post("/disable-2fa")
def disable_two_factor_authentication():
    pass


## OAUTH


@router.post("/oauth/google")
def google_oauth():
    pass


@router.post("/oauth/callback")
def oauth_callback():
    pass
