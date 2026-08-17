import cv2
import numpy as np


def analyse_plant(image):

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    total_pixels = image.shape[0] * image.shape[1]

    # ============================================================
    # COLOUR RANGES
    # ============================================================

    colour_ranges = {

        "Green": (
            np.array([32, 55, 35]),
            np.array([90, 255, 255])
        ),

        "Yellow": (
            np.array([20, 70, 50]),
            np.array([32, 255, 255])
        ),

        "Orange": (
            np.array([8, 80, 50]),
            np.array([20, 255, 255])
        ),

        "Red": (
            np.array([0, 80, 50]),
            np.array([8, 255, 255])
        ),

        "Purple": (
            np.array([125, 50, 40]),
            np.array([165, 255, 255])
        ),

        "Blue": (
            np.array([90, 60, 40]),
            np.array([125, 255, 255])
        )
    }

    # ============================================================
    # DETECT COLOURS
    # ============================================================

    detected_colours = []

    colour_percentages = {}

    for colour, (lower, upper) in colour_ranges.items():

        mask = cv2.inRange(
            hsv,
            lower,
            upper
        )

        pixels = cv2.countNonZero(mask)

        percentage = pixels / total_pixels

        colour_percentages[colour] = percentage

        if percentage >= 0.02:

            detected_colours.append(colour)

    # ============================================================
    # VEGETATION
    # ============================================================

    green_ratio = colour_percentages["Green"]

    # ============================================================
    # GARDEN DETECTION
    # ============================================================

    # A sample needs a reasonable amount of vegetation
    # to be considered a garden sample.

    garden_sample = green_ratio >= 0.05

    # ============================================================
    # COLOUR DIVERSITY
    # ============================================================

    number_of_colours = len(
        detected_colours
    )

    colour_diversity = (
        number_of_colours >= 2
    )

    # ============================================================
    # BIODIVERSITY INDICATORS
    # ============================================================

    multiple_plants = (
        number_of_colours >= 2
    )

    companionship = (
        number_of_colours >= 2
    )

    attract_organisms = (
        number_of_colours >= 2
    )

    # ============================================================
    # GOOD SAMPLE
    # ============================================================

    good_sample = (
        garden_sample
        and colour_diversity
    )

    # ============================================================
    # FEEDBACK
    # ============================================================

    if not garden_sample:

        feedback = (
            "This does not appear to be a garden sample. "
            "Please position a garden or plant area inside "
            "the sampling frame and take another sample."
        )

    elif good_sample:

        feedback = (
            "This garden sample contains at least two "
            "detected colours, indicating greater plant "
            "colour diversity. Colourful plants can provide "
            "resources for pollinators and beneficial insects."
        )

    else:

        feedback = (
            "This garden sample contains limited colour "
            "diversity. Consider planting a wider range of "
            "plants or companion plants to provide more "
            "resources for pollinators and beneficial insects."
        )

    # ============================================================
    # RETURN RESULTS
    # ============================================================

    return {

        "garden_sample":
            garden_sample,

        "plant_present":
            garden_sample,

        "green_ratio":
            green_ratio,

        "detected_colours":
            detected_colours,

        "number_of_colours":
            number_of_colours,

        "colour_diversity":
            colour_diversity,

        "multiple_plants":
            multiple_plants,

        "companionship":
            companionship,

        "attract_organisms":
            attract_organisms,

        "good_sample":
            good_sample,

        "feedback":
            feedback
    }
