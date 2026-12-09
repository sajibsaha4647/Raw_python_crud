from repositories import user_repository as repo


class ValidationError(Exception):
    pass

class NotFoundError(Exception):
    pass


def _clean(data):
    name = data.get("name","").strip()
    email = data.get("email","").strip().lower()
    if not name:
        raise ValidationError("Name is required.")
    if len(name) > 100:
        raise ValidationError("Name must be 100 character")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValidationError("A valid email is required ")

    return name, email

def list_users():
    return repo.get_all()

def get_user(user_id):
    user = repo.find_by_id(user_id)
    if not user:
        raise NotFoundError(f"User {user_id} not found.")
    return user

def create_user(data):
    name, email = _clean(data)
    if repo.find_by_email(email):
        raise ValidationError("Email already exists")
    return repo.create(name,email)

def update_user(user_id,data):
    get_user(user_id)
    name,email = _clean(data)
    existing = repo.find_by_email(email)
    if existing and existing.id != user_id:
        raise ValidationError("Email already exist")
    repo.update(user_id,name,email)

def delete_user(user_id):
    get_user(user_id)
    repo.delete(user_id)