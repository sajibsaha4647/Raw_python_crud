from urllib.parse import urlencode
from core.http import html, redirect
from core.view import page, render
from services import user_service
from services.user_service import NotFoundError , ValidationError


def _user_id(req):
    try:
        return int(req.params["id"])
    except ValueError:
        raise NotFoundError("Invalid user id.")

def _back(message):
    return redirect("/users?"+urlencode({ "msg":message }))


def _not_found(message):
    return html(page("alert.html", title="Not found", message = message, kind = "error"),404)

def _form(heading, action, button, name="", email="",error="",status = 200 ):
    alert = render("alert.html", message = error, kind = "error") if error else ""
    return html(page("users/form.html",title=heading,heading=heading, action=action , button=button, name = name,email = email, alert = alert  ),status)

def index(req):
        users = user_service.list_users()
        rows = "".join(
                render("users/_row.html", id=u.id, name=u.name,email=u.email, created_at=u.created_at )
                for u in users
        )
        if not rows:
            rows = render("users/_empty.html")
            msg = req.query.get("msg")
            alert = render("alert.html", message=msg, kind="success") if msg else ""
            return html(page("users/index.html", title="Users", rows=rows, alert=alert))
          
def create(req):
    return _form("Add User", "/users","Create")

def store(req):
    try:
        user_service.create_user(req.form)
    except ValidationError as e:
        return _form("Add User","/users", "Create",req.form.get("name",""),req.form.get("email", ""), str(e),422)
        # return _form("Add User","/users", "Create",req.format.get("name",""),req.form.get("email", ""), str(e),422)
    return _back("User created")

def edit(req):
    try:
        user = user_service.get_user(_user_id(req))
    except NotFoundError as e:
        return _not_found(str(e))
    return _form("Edit User", f"/users/{user.id}/update","Update",user.name,user.email)

def update(req):
    try:
        user_id = _user_id(req)
        user_service.update_user(user_id,req.form)
    except NotFoundError as e:
        return _not_found(str(e))
    except ValidationError as e:
        return _form("Edit User",f"/users/{user_id}/update","Update",req.form.get("name",""),req.form.get("email",""),str(e),422)
    return _back("User updated.")

def destroy(req):
    try:
        user_service.delete_user(_user_id(req))
    except NotFoundError as e:
        return _not_found(str(e))
    return _back("User Deleted")