def calculate_block_coefficient(volume, length, breadth, draft):
    """
    Calculate the block coefficient of a ship's hull.

    The block coefficient (Cb) is a measure of how much of the rectangular
    block (defined by the length, breadth, and draft) is actually occupied
    by the hull. It is calculated using the formula:

        block_coefficient = volume / (length * breadth * draft)

    Parameters:
    length (float): The length of the hull.
    breadth (float): The breadth (width) of the hull.
    draft (float): The draft (vertical distance between the waterline and the bottom of the hull) of the hull.
    volume (float): The volume of displacement of the hull.

    Returns:
    float: The calculated block coefficient of the hull.
    """
    return volume/(length * breadth * draft)
