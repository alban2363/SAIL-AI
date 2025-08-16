def calculate_power(thrust, speed):
    """
    Calculate the power required given the thrust and speed.

    This function computes the power by multiplying the thrust (in newtons)
    by the speed (in meters per second) and then dividing by 1000 to convert
    the result to kilowatts.

    Parameters:
    thrust (float): The thrust force in newtons.
    speed (float): The speed in meters per second.

    Returns:
    float: The power in kilowatts.
    """
    return thrust * speed / 1000
    