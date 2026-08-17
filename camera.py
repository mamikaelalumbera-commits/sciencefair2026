import cv2


# ============================================================
# CAMERA SETTINGS
# ============================================================

CAMERA_INDEX = 1

WIDTH = 1280
HEIGHT = 720


# ============================================================
# OPEN CAMERA
# ============================================================

def open_camera():

    print("Opening webcam...")

    cap = cv2.VideoCapture(
        CAMERA_INDEX,
        cv2.CAP_DSHOW
    )

    if not cap.isOpened():

        print("ERROR: Could not open webcam.")

        return None


    cap.set(
        cv2.CAP_PROP_FRAME_WIDTH,
        WIDTH
    )

    cap.set(
        cv2.CAP_PROP_FRAME_HEIGHT,
        HEIGHT
    )


    print("✓ Webcam connected!")

    return cap


# ============================================================
# GET FRAME
# ============================================================

def get_frame(cap):

    ret, frame = cap.read()

    if not ret:

        return None

    return frame


# ============================================================
# CLOSE CAMERA
# ============================================================

def close_camera(cap):

    if cap is not None:

        cap.release()

    cv2.destroyAllWindows()