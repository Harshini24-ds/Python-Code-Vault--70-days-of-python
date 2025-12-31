import time

def require_login(func):
    def wrapper(user):
        if user != "Harshini":
            print("❌ Access Denied! Only Harshini can access this.")
        else:
            print("✔ Access Granted")
            return func(user)
    return wrapper


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        value = func(*args, **kwargs)
        end = time.time()
        print(f"⏳ Time Taken: {end-start:.2f} sec")
        return value
    return wrapper


def logger(func):
    def wrapper(*args, **kwargs):
        print(f"🟢 Running function → {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


@require_login
@timer
@logger
def dashboard(user):
    print(f"Welcome to your dashboard, {user} ❤️")
    time.sleep(2)
    print("Your account data is loading...")
    time.sleep(1)
    print("✔ Dashboard Ready!")


user = input("Enter username: ")
dashboard(user)
