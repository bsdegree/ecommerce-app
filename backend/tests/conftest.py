import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.database import Base, get_db
from app.models.cart import CartItem  # noqa: F401
from app.models.order import Order, OrderItem  # noqa: F401
from app.models.product import Category, Product  # noqa: F401
from app.models.user import User  # noqa: F401

TEST_DATABASE_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(TEST_DATABASE_URL, echo=False)
TestSession = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def override_get_db():
    async with TestSession() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def client():
    from app.main import app

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()


async def _register_and_login(client: AsyncClient, email: str, username: str, password: str):
    await client.post(
        "/api/auth/register",
        json={"email": email, "username": username, "password": password, "full_name": "Test"},
    )
    response = await client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    return response.json()["access_token"]


@pytest_asyncio.fixture
async def admin_token(client: AsyncClient):
    token = await _register_and_login(client, "admin@test.com", "testadmin", "adminpass123")
    async with TestSession() as session:
        from sqlalchemy import update

        await session.execute(
            update(User).where(User.email == "admin@test.com").values(is_admin=True)
        )
        await session.commit()
    return token


@pytest_asyncio.fixture
async def user_token(client: AsyncClient):
    return await _register_and_login(client, "user@test.com", "testuser", "userpass1234")
