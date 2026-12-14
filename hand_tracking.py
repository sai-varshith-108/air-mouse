
import cv2
import mediapipe as mp
import time


class HandDetector:

    def __init__(self):

        # Initialize MediaPipe Tasks
        self.BaseOptions = mp.tasks.BaseOptions
        self.HandLandmarker = mp.tasks.vision.HandLandmarker
        self.HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        self.RunningMode = mp.tasks.vision.RunningMode

        # Define model options
        options = self.HandLandmarkerOptions(
            base_options=self.BaseOptions(
                model_asset_path="hand_landmarker.task"
            ),
            running_mode=self.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.7,
            min_hand_presence_confidence=0.7,
            min_tracking_confidence=0.7
        )

        # Create detector
        self.detector = self.HandLandmarker.create_from_options(options)

        self.results = None

        # Hand skeleton connections
        self.connections = [
            (0, 1), (1, 2), (2, 3), (3, 4),
            (0, 5), (5, 6), (6, 7), (7, 8),
            (5, 9), (9, 10), (10, 11), (11, 12),
            (9, 13), (13, 14), (14, 15), (15, 16),
            (13, 17), (17, 18), (18, 19), (19, 20),
            (0, 17)
        ]

        self.last_timestamp = 0

    def detect_hands(self, frame):

        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(
            frame, cv2.COLOR_BGR2RGB
        )

        # Create MediaPipe image
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Generate increasing timestamp
        timestamp = time.perf_counter_ns() // 1_000_000
        timestamp = max(timestamp, self.last_timestamp + 1)
        self.last_timestamp = timestamp

        # Detect hand
        self.results = self.detector.detect_for_video(
            mp_image, timestamp
        )

        # Draw detected landmarks
        if self.results.hand_landmarks:

            for hand in self.results.hand_landmarks:

                height, width, _ = frame.shape
                points = []

                for landmark in hand:

                    x = int(landmark.x * width)
                    y = int(landmark.y * height)

                    points.append((x, y))

                    cv2.circle(
                        frame, (x, y), 5,
                        (0, 255, 0), cv2.FILLED
                    )

                # Draw connections
                for start, end in self.connections:

                    cv2.line(
                        frame,
                        points[start],
                        points[end],
                        (255, 0, 255),
                        2
                    )

        return frame

    def find_position(self, frame):

        landmark_list = []

        if self.results and self.results.hand_landmarks:

            hand = self.results.hand_landmarks[0]

            height, width, _ = frame.shape

            for id, landmark in enumerate(hand):

                cx = int(landmark.x * width)
                cy = int(landmark.y * height)

                landmark_list.append([id, cx, cy])

        return landmark_list

    def close(self):
        self.detector.close()
