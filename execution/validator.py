from config import Config


class CommandValidator:

    @staticmethod
    def is_safe_app(app_name: str):
        return app_name.lower() in Config.ALLOWED_APPS
