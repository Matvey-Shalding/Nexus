from app.database import get_db
from tests.database import override_get_db

from server.app.main import app

app.dependency_overrides[get_db] = override_get_db
