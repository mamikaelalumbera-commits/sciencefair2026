import cv2
import sys

from camera import open_camera, get_frame, close_camera
from analysis import analyse_plant


# ============================================================
# GARDEN BIODIVERSITY ANALYZER
# ============================================================

WINDOW = "Garden Biodiversity Analyzer"


# ============================================================
# SCIENCE FAIR MESSAGES
# ============================================================

GOOD_MESSAGE = (
    "This portion of your household garden is a good "
    "example of having a variety of colourful plants. "
    "Colourful plants are important for biodiversity "
    "because they can attract a diverse range of "
    "pollinators and beneficial insects."
)


BAD_MESSAGE = (
    "Your household garden is lacking colour. "
    "I suggest that you add companion plants because "
    "companion planting can provide benefits such as "
    "supporting pollinators and beneficial insects."
)


OVERALL_GOOD = (
    "Congrats, your overall garden can attract an "
    "abundance of pollinators and insects, which help "
    "protect the continuity of ecosystems and biodiversity."
)


OVERALL_BAD = (
    "Your garden needs further improvement by planting "
    "a more diverse range of plants, so that it can "
    "attract an abundance of pollinators and insects, "
    "which help protect the continuity of ecosystems "
    "and biodiversity."
)


# ============================================================
# PROGRAM STATE
# ============================================================

samples = []

current_sample = 1

result_data = None

result_image = None

show_result = False

running = True


# ============================================================
# CAMERA
# ============================================================

cap = open_camera()


if cap is None:

    input("Press ENTER to close...")

    sys.exit()


# ============================================================
# WINDOW
# ============================================================

cv2.namedWindow(
    WINDOW,
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    WINDOW,
    1280,
    720
)


print()
print("==========================================")
print("     GARDEN BIODIVERSITY ANALYZER")
print("==========================================")
print()
print("You will analyse 3 garden samples.")
print()
print("SPACE = Analyse sample")
print("R     = Retake")
print("Q     = Quit")
print("ESC   = Quit")
print()


# ============================================================
# DRAW TEXT HELPER
# ============================================================

def draw_wrapped_text(
    image,
    text,
    x,
    y,
    max_width,
    font_scale=0.45,
    colour=(220, 230, 225),
    thickness=1,
    line_height=24
):

    words = text.split()

    line = ""

    lines = []


    for word in words:

        test_line = line + " " + word

        size = cv2.getTextSize(
            test_line,
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            thickness
        )[0]


        if size[0] <= max_width:

            line = test_line.strip()

        else:

            lines.append(line)

            line = word


    if line:

        lines.append(line)


    for current_line in lines:

        cv2.putText(
            image,
            current_line,
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            font_scale,
            colour,
            thickness,
            cv2.LINE_AA
        )

        y += line_height


    return y


# ============================================================
# MAIN LOOP
# ============================================================

try:

    while running:

        # ====================================================
        # CAMERA SCREEN
        # ====================================================

        if not show_result:

            frame = get_frame(cap)


            if frame is None:

                print("ERROR: Could not read camera.")

                break


            display = frame.copy()

            height, width = display.shape[:2]


            # ------------------------------------------------
            # HEADER
            # ------------------------------------------------

            cv2.rectangle(
                display,
                (0, 0),
                (width, 90),
                (25, 32, 29),
                -1
            )


            cv2.putText(
                display,
                "GARDEN BIODIVERSITY",
                (30, 38),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (235, 245, 240),
                2,
                cv2.LINE_AA
            )


            cv2.putText(
                display,
                "DIGITAL BIODIVERSITY CHECKER",
                (30, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (80, 220, 120),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # SAMPLE NUMBER
            # ------------------------------------------------

            cv2.putText(
                display,
                f"SAMPLE {current_sample} / 3",
                (width - 190, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # CAMERA STATUS
            # ------------------------------------------------

            cv2.circle(
                display,
                (width - 190, 65),
                5,
                (80, 220, 120),
                -1
            )


            cv2.putText(
                display,
                "CAMERA READY",
                (width - 175, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.35,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # 1m x 1m SAMPLE BOX
            # ------------------------------------------------

            box_width = int(width * 0.60)

            box_height = int(height * 0.60)

            x1 = (width - box_width) // 2

            y1 = 120

            x2 = x1 + box_width

            y2 = y1 + box_height


            cv2.rectangle(
                display,
                (x1, y1),
                (x2, y2),
                (80, 220, 120),
                2
            )


            corner = 30


            # Top left

            cv2.line(
                display,
                (x1, y1),
                (x1 + corner, y1),
                (80, 220, 120),
                4
            )

            cv2.line(
                display,
                (x1, y1),
                (x1, y1 + corner),
                (80, 220, 120),
                4
            )


            # Top right

            cv2.line(
                display,
                (x2, y1),
                (x2 - corner, y1),
                (80, 220, 120),
                4
            )

            cv2.line(
                display,
                (x2, y1),
                (x2, y1 + corner),
                (80, 220, 120),
                4
            )


            # Bottom left

            cv2.line(
                display,
                (x1, y2),
                (x1 + corner, y2),
                (80, 220, 120),
                4
            )

            cv2.line(
                display,
                (x1, y2),
                (x1, y2 - corner),
                (80, 220, 120),
                4
            )


            # Bottom right

            cv2.line(
                display,
                (x2, y2),
                (x2 - corner, y2),
                (80, 220, 120),
                4
            )

            cv2.line(
                display,
                (x2, y2),
                (x2, y2 - corner),
                (80, 220, 120),
                4
            )


            # ------------------------------------------------
            # INSTRUCTION
            # ------------------------------------------------

            text = (
                "Place a 1m x 1m section of your garden "
                "inside the frame"
            )


            text_size = cv2.getTextSize(
                text,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                1
            )[0]


            text_x = (
                width - text_size[0]
            ) // 2


            cv2.putText(
                display,
                text,
                (text_x, y2 + 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # SAMPLE PROGRESS
            # ------------------------------------------------

            cv2.putText(
                display,
                f"Samples completed: {len(samples)} / 3",
                (30, height - 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            cv2.putText(
                display,
                "SPACE  Analyse Sample",
                (30, height - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            cv2.putText(
                display,
                "Q / ESC  Exit",
                (width - 180, height - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            cv2.imshow(
                WINDOW,
                display
            )


            # ------------------------------------------------
            # KEYBOARD
            # ------------------------------------------------

            key = cv2.waitKey(1) & 0xFF


            # =================================================
            # SPACE = ANALYSE
            # =================================================

            if key == 32:

                print()
                print(
                    f"Analysing sample {current_sample}..."
                )


                # --------------------------------------------
                # SEND CAMERA IMAGE TO ANALYSIS.PY
                # --------------------------------------------

                result_data = analyse_plant(
                    frame
                )


                # Save image

                result_image = frame.copy()


                # Save result

                samples.append(
                    result_data
                )


                show_result = True


                print(
                    "Detected colours:",
                    result_data[
                        "detected_colours"
                    ]
                )


                print(
                    "Good sample:",
                    result_data[
                        "good_sample"
                    ]
                )


            # =================================================
            # Q
            # =================================================

            elif key == ord("q"):

                running = False


            # =================================================
            # ESC
            # =================================================

            elif key == 27:

                running = False


        # ====================================================
        # RESULT SCREEN
        # ====================================================

        else:

            display = result_image.copy()

            height, width = display.shape[:2]


            # ------------------------------------------------
            # DARK PANEL
            # ------------------------------------------------

            panel_x = int(
                width * 0.52
            )


            cv2.rectangle(
                display,
                (panel_x, 0),
                (width, height),
                (25, 32, 29),
                -1
            )


            # ------------------------------------------------
            # TITLE
            # ------------------------------------------------

            cv2.putText(
                display,
                f"SAMPLE {current_sample} RESULT",
                (panel_x + 30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (235, 245, 240),
                2,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # RESULT
            # ------------------------------------------------

            good = result_data[
                "good_sample"
            ]


            if good:

                cv2.circle(
                    display,
                    (panel_x + 45, 105),
                    15,
                    (80, 220, 120),
                    -1
                )


                cv2.putText(
                    display,
                    "GOOD BIODIVERSITY SAMPLE",
                    (panel_x + 75, 112),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.48,
                    (90, 220, 130),
                    2,
                    cv2.LINE_AA
                )


                message = GOOD_MESSAGE


            else:

                cv2.circle(
                    display,
                    (panel_x + 45, 105),
                    15,
                    (120, 130, 125),
                    -1
                )


                cv2.putText(
                    display,
                    "NEEDS IMPROVEMENT",
                    (panel_x + 75, 112),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (220, 225, 220),
                    2,
                    cv2.LINE_AA
                )


                message = BAD_MESSAGE


            # ------------------------------------------------
            # VEGETATION
            # ------------------------------------------------

            percentage = (
                result_data[
                    "green_ratio"
                ] * 100
            )


            cv2.putText(
                display,
                f"Green vegetation: {percentage:.1f}%",
                (panel_x + 30, 165),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (210, 220, 215),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # COLOURS
            # ------------------------------------------------

            cv2.putText(
                display,
                "COLOURS DETECTED",
                (panel_x + 30, 210),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (100, 205, 125),
                1,
                cv2.LINE_AA
            )


            colours = result_data[
                "detected_colours"
            ]


            if colours:

                colour_text = ", ".join(
                    colours
                )

            else:

                colour_text = "No significant colours"


            cv2.putText(
                display,
                colour_text,
                (panel_x + 30, 240),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.43,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            # ------------------------------------------------
            # MESSAGE
            # ------------------------------------------------

            cv2.putText(
                display,
                "ASSESSMENT",
                (panel_x + 30, 290),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (100, 205, 125),
                1,
                cv2.LINE_AA
            )


            draw_wrapped_text(
                display,
                message,
                panel_x + 30,
                320,
                width - panel_x - 60,
                0.40,
                (215, 225, 220),
                1,
                23
            )


            # ------------------------------------------------
            # BOTTOM
            # ------------------------------------------------

            if len(samples) < 3:

                cv2.putText(
                    display,
                    "SPACE  Continue to next sample",
                    (30, height - 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.45,
                    (220, 230, 225),
                    1,
                    cv2.LINE_AA
                )

            else:

                cv2.putText(
                    display,
                    "SPACE  View Overall Garden Result",
                    (30, height - 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.45,
                    (220, 230, 225),
                    1,
                    cv2.LINE_AA
                )


            cv2.putText(
                display,
                "R  Retake",
                (width - 330, height - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            cv2.putText(
                display,
                "Q  Exit",
                (width - 100, height - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (220, 230, 225),
                1,
                cv2.LINE_AA
            )


            cv2.imshow(
                WINDOW,
                display
            )


            key = cv2.waitKey(1) & 0xFF


            # =================================================
            # RETAKE
            # =================================================

            if key == ord("r"):

                samples.pop()

                show_result = False


            # =================================================
            # CONTINUE
            # =================================================

            elif key == 32:

                # --------------------------------------------
                # THREE SAMPLES COMPLETE
                # --------------------------------------------

                if len(samples) >= 3:

                    good_samples = sum(
                        result["good_sample"]
                        for result in samples
                    )


                    print()
                    print("==============================")
                    print("OVERALL GARDEN RESULT")
                    print("==============================")


                    if good_samples >= 2:

                        print(
                            "GOOD OVERALL BIODIVERSITY"
                        )

                        print(
                            OVERALL_GOOD
                        )

                    else:

                        print(
                            "GARDEN NEEDS IMPROVEMENT"
                        )

                        print(
                            OVERALL_BAD
                        )


                    # Show overall result

                    overall = display.copy()


                    panel = int(
                        width * 0.20
                    )


                    cv2.rectangle(
                        overall,
                        (panel, 80),
                        (width - 40, height - 70),
                        (25, 32, 29),
                        -1
                    )


                    cv2.putText(
                        overall,
                        "OVERALL GARDEN RESULT",
                        (panel + 40, 140),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (235, 245, 240),
                        2,
                        cv2.LINE_AA
                    )


                    cv2.putText(
                        overall,
                        f"{good_samples} / 3 samples showed good colour diversity",
                        (panel + 40, 190),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (210, 220, 215),
                        1,
                        cv2.LINE_AA
                    )


                    if good_samples >= 2:

                        title = "GOOD OVERALL BIODIVERSITY"

                        final_message = OVERALL_GOOD

                        final_colour = (
                            90,
                            220,
                            130
                        )

                    else:

                        title = "GARDEN NEEDS IMPROVEMENT"

                        final_message = OVERALL_BAD

                        final_colour = (
                            220,
                            225,
                            220
                        )


                    cv2.putText(
                        overall,
                        title,
                        (panel + 40, 245),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        final_colour,
                        2,
                        cv2.LINE_AA
                    )


                    draw_wrapped_text(
                        overall,
                        final_message,
                        panel + 40,
                        290,
                        width - panel - 100,
                        0.45,
                        (215, 225, 220),
                        1,
                        27
                    )


                    cv2.putText(
                        overall,
                        "Q / ESC  Exit",
                        (width - 180, height - 30),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (220, 230, 225),
                        1,
                        cv2.LINE_AA
                    )


                    cv2.imshow(
                        WINDOW,
                        overall
                    )


                    final_key = cv2.waitKey(0) & 0xFF


                    if (
                        final_key == ord("q")
                        or final_key == 27
                    ):

                        running = False


                else:

                    current_sample += 1

                    show_result = False


            # =================================================
            # QUIT
            # =================================================

            elif key == ord("q"):

                running = False


            elif key == 27:

                running = False


# ============================================================
# CLEANUP
# ============================================================

except KeyboardInterrupt:

    print("Stopping program...")


finally:

    close_camera(cap)

    print()
    print("Program closed.")