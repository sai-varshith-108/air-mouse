
import cv2
import numpy as np
import pyautogui
import time

import config

from hand_tracking import HandDetector
from dashboard import AirMouseDashboard

# 1. INITIALIZATION

cap = cv2.VideoCapture(0)
detector = HandDetector()
dashboard = AirMouseDashboard()

screen_width, screen_height = pyautogui.size()

prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0

left_pinched = False
right_pinched = False

last_scroll_time = 0

print("Air Mouse - Stage 6 Started!")

# 2. MAIN PROGRAM

try:

    while dashboard.running:

        # Keep Tkinter responsive
        dashboard.update()

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        frame = detector.detect_hands(frame)
        landmark_list = detector.find_position(frame)

        # Read live settings
        settings = config.SETTINGS

        smoothening = settings["smoothening"]
        pinch_threshold = settings["pinch_threshold"]
        release_threshold = settings["release_threshold"]
        scroll_interval = settings["scroll_interval"]
        scroll_step = settings["scroll_step"]
        tracking_margin = settings["tracking_margin"]

        status = "NO HAND"

        if landmark_list:

            frame_height, frame_width, _ = frame.shape

            # 3. LANDMARK COORDINATES

            thumb_x, thumb_y = landmark_list[4][1:3]

            index_x, index_y = landmark_list[8][1:3]
            middle_x, middle_y = landmark_list[12][1:3]

            index_mcp_x, index_mcp_y = landmark_list[5][1:3]
            pinky_mcp_x, pinky_mcp_y = landmark_list[17][1:3]

            # 4. FINGER DETECTION

            index_up = (
                landmark_list[8][2] < landmark_list[6][2]
            )

            middle_up = (
                landmark_list[12][2] < landmark_list[10][2]
            )

            ring_up = (
                landmark_list[16][2] < landmark_list[14][2]
            )

            pinky_up = (
                landmark_list[20][2] < landmark_list[18][2]
            )

            # 5. THUMB DETECTION

            thumb_extension = np.hypot(
                thumb_x - index_mcp_x,
                thumb_y - index_mcp_y
            )

            palm_width = np.hypot(
                index_mcp_x - pinky_mcp_x,
                index_mcp_y - pinky_mcp_y
            )

            thumb_extended = (
                thumb_extension > palm_width * 0.75
            )

            # 6. PINCH DISTANCES

            index_distance = np.hypot(
                thumb_x - index_x,
                thumb_y - index_y
            )

            middle_distance = np.hypot(
                thumb_x - middle_x,
                thumb_y - middle_y
            )

            close_distance = frame_width * pinch_threshold
            open_distance = frame_width * release_threshold

            # 7. GESTURE RECOGNITION

            rest_gesture = (
                thumb_extended
                and index_up
                and middle_up
                and ring_up
                and pinky_up
            )

            page_up_gesture = (
                thumb_extended
                and pinky_up
                and not index_up
                and not middle_up
                and not ring_up
            )

            page_down_gesture = (
                thumb_extended
                and not index_up
                and not middle_up
                and not ring_up
                and not pinky_up
            )

            # 8. ACTION PRIORITY

            if rest_gesture:

                status = "REST MODE"

                left_pinched = False
                right_pinched = False

                last_scroll_time = 0

            elif page_up_gesture or page_down_gesture:

                current_time = time.monotonic()

                if current_time - last_scroll_time >= scroll_interval:

                    if page_up_gesture:

                        pyautogui.scroll(scroll_step)
                        status = "SCROLL UP"

                    else:

                        pyautogui.scroll(-scroll_step)
                        status = "SCROLL DOWN"

                    last_scroll_time = current_time

                else:

                    status = (
                        "SCROLL UP"
                        if page_up_gesture
                        else "SCROLL DOWN"
                    )

                left_pinched = False
                right_pinched = False

            else:
                # 9. LEFT CLICK

                if index_distance < close_distance:

                    if not left_pinched:
                        pyautogui.click()
                        print("LEFT CLICK")

                    left_pinched = True

                elif index_distance > open_distance:

                    left_pinched = False

                # 10. RIGHT CLICK

                if middle_distance < close_distance:

                    if not right_pinched and not left_pinched:
                        pyautogui.click(button="right")
                        print("RIGHT CLICK")

                    right_pinched = True

                elif middle_distance > open_distance:

                    right_pinched = False

                # 11. CURSOR MOVEMENT

                if (
                    index_up
                    and not middle_up
                    and index_distance > open_distance
                    and middle_distance > open_distance
                ):

                    target_x = np.interp(
                        index_x,
                        (
                            tracking_margin,
                            frame_width - tracking_margin
                        ),
                        (0, screen_width)
                    )

                    target_y = np.interp(
                        index_y,
                        (
                            tracking_margin,
                            frame_height - tracking_margin
                        ),
                        (0, screen_height)
                    )

                    curr_x = (
                        prev_x
                        + (target_x - prev_x) / smoothening
                    )

                    curr_y = (
                        prev_y
                        + (target_y - prev_y) / smoothening
                    )

                    pyautogui.moveTo(
                        int(curr_x),
                        int(curr_y)
                    )

                    prev_x, prev_y = curr_x, curr_y

                    status = "TRACKING"

                else:

                    if index_distance < close_distance:
                        status = "LEFT CLICK"

                    elif middle_distance < close_distance:
                        status = "RIGHT CLICK"

                    else:
                        status = "HAND DETECTED"

        else:

            left_pinched = False
            right_pinched = False

            last_scroll_time = 0

        # 12. DISPLAY STATUS

        cv2.putText(
            frame,
            status,
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Air Mouse - Stage 6", frame)
        cv2.moveWindow("Air Mouse - Stage 6", 100, 100)

        if cv2.waitKey(1) & 0xFF in [ord('q'), ord('Q')]:
            break


# 13. CLEANUP

finally:

    cap.release()
    detector.close()
    cv2.destroyAllWindows()

    if dashboard.running:
        dashboard.close()

    print("Air Mouse Closed!")
