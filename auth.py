from fastapi import APIRouter

router = APIRouter(prefix="api/v1/auth", tags=["Auth"])


@router.get("/register")
def login():
    pass


@router.post("/register")
def login():
    pass


@router.get("/login")
def login():
    pass


@router.post("/login")
def login():
    pass


@router.post("/logout")
def login():
    pass
