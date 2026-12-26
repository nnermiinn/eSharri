
from backend.domain.users.citizen import Citizen
from backend.domain.users.administrator import Administrator
from backend.domain.users.local_provider import LocalProvider


citizen = Citizen(
    user_id=1,
    full_name="Test Citizen",
    email="citizen@test.com",
    phone_number="044123456"
)

admin = Administrator(
    user_id=2,
    full_name="Test Admin",
    email="admin@test.com",
    position="Administrator"
)

provider = LocalProvider(
    user_id=3,
    full_name="Test Provider",
    email="provider@test.com",
    company_name="Test Company",
    service_type="Maintenance",
    phone_number="044123456"
)

print(citizen)
print(admin)
print(provider)
