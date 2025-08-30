class Authentication:

    def __init__(self):
        pass

    def authenticate(func):
        def wrapper(self, user_name_input, users):
            if user_name_input in users:
                result = func(self, user_name_input, users)
                return result
        return wrapper

    @authenticate
    def user_name_check_func(self, user_name_input, users):
        print("Authentication is successful:")
        return True