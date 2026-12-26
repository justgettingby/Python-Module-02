class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def choose_error(error_type: str) -> None:
    if error_type == 'PlantError':
        raise PlantError("The tomato plant is wilting!")
    if error_type == 'WaterError':
        raise WaterError("Not enough water in the tank!")
    if error_type == 'GardenError':
        raise GardenError


def test_custom_error() -> None:
    print("\nTesting PlantError...")
    try:
        choose_error('PlantError')
    except PlantError as e:
        print(f'Caught PlantError: {e}')
    print("\nTesting WaterError...")
    try:
        choose_error('WaterError')
    except WaterError as e:
        print(f'Caught WaterError: {e}')
    print("\nTesting catching all garden errors...")
    try:
        choose_error('PlantError')
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        choose_error('WaterError')
    except GardenError as e:
        print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_custom_error()
    print("\nAll custom error types work correctly!")
