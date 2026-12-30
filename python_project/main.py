"""Entry point demonstrating module imports and an external package (colorama)."""

from colorama import Fore, Style, init

from utils.calculator import add, divide, multiply, subtract

init(autoreset=True)


def main() -> None:
    print(Fore.CYAN + "=== Python Calculator Project ===")
    print(Fore.GREEN + f"10 + 5 = {add(10, 5)}")
    print(Fore.GREEN + f"10 - 5 = {subtract(10, 5)}")
    print(Fore.GREEN + f"10 * 5 = {multiply(10, 5)}")
    print(Fore.GREEN + f"10 / 5 = {divide(10, 5)}")

    try:
        divide(10, 0)
    except ValueError as err:
        print(Fore.RED + f"Error handled: {err}")

    print(Style.BRIGHT + "Done!")


if __name__ == "__main__":
    main()
