"""
W3Schools subsection: Global Variables

Concepts covered:
- A variable created outside a function is global.
- A global variable can be read inside a function.
- A variable created inside a function is local.
- A local variable with the same name does not overwrite the global one.
- The global keyword can update a global variable from inside a function.

Your task:
Fill TODOs so all asserts pass.
"""

language = "Python"
status = "awesome"


def read_global_status() -> str:
    # TODO: use the global variables language and status.
    return f"{language} is {status}"


def local_shadow_example() -> tuple[str, str]:
    status = "fantastic"
    inside_function = f"{language} is {status}"
    outside_function = f"{language} is {globals()['status']}"
    return inside_function, outside_function


deployment_region = "DE"


def change_global_region() -> None:
    # TODO:
    # Use global keyword and change deployment_region to "EU".

    # second option
    globals()["deployment_region"] = "EU"

    # first option
    global deployment_region
    deployment_region = "EU"


def run_tests() -> None:
    assert read_global_status() == "Python is awesome"

    inside, outside = local_shadow_example()
    assert inside == "Python is fantastic"
    assert outside == "Python is awesome"

    change_global_region()
    assert deployment_region == "EU"


if __name__ == "__main__":
    run_tests()
    print("ok")
