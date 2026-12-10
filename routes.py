from controllers import user_controller as users 
from core.http import redirect

def register(router):
    router.get("/", lambda req: redirect("/users"))
    router.get("/users", users.index)
    router.get("/users/create", users.create)
    router.post("/users", users.store)
    router.get("/users/{id}/edit", users.edit)
    router.post("/users/{id}/update", users.update)
    router.post("/users/{id}/delete", users.destroy)