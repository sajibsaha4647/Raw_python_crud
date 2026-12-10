import routes
from core.server import Router, run
from database.db import init_db


def main():
    init_db()
    router = Router()
    routes.register(router)
    run(router)


if __name__ == "__main__":
    main()