from user import *

def main():
    ps1 = User("123")
    print(ps1.check_password("123"))

    print(ps1.change_password("123", "555"))

    ps2 = User("abc")
    print(ps2.check_password("aaa"))
    print(ps1.change_password("wwe", "555"))


if __name__ == "__main__":
    main()    