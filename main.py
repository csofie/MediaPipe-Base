import math
import cv2
import matplotlib.pyplot as plt
import mediapipe as mp
import Utils
from math import hypot
import sys

mediapipe_drawing = mp.solutions.drawing_utils
mediapipe_pose = mp.solutions.pose

pose_image = mediapipe_pose.Pose(static_image_mode=True, min_detection_confidence=0.5)
pose_video = mediapipe_pose.Pose(static_image_mode=False, min_detection_confidence=0.5)

# performs pose detection for most prominent person in an img
def detectPose(image, pose, draw=False, display=False):
    output_image = image.copy()

    # whyy bgr
    imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(imageRGB)  # pose detection

    height, width, _ = image.shape
    landmarks = []

    if results.pose_landmarks:  # if landmarks detected

        for landmark in results.pose_landmarks.landmark:
            landmarks.append((int(landmark.x * width), int(landmark.y * height), int(landmark.z * width)))

        if draw:  # draws w/ connected lines
            mediapipe_drawing.draw_landmarks(image=output_image, landmark_list=results.pose_landmarks,
                                             connections=mediapipe_pose.POSE_CONNECTIONS,
                                             landmark_drawing_spec=mediapipe_drawing.DrawingSpec(color=(255, 255, 255),
                                                                                                 thickness=3,
                                                                                                 circle_radius=3),
                                             connection_drawing_spec=mediapipe_drawing.DrawingSpec(color=(49, 125, 237),
                                                                                                   thickness=2,
                                                                                                   circle_radius=2))

    if display:
        plt.figure(figsize=[15, 15])  # in inches
        plt.subplot(121);
        plt.imshow(image[:, :, ::-1]);  # bgr -> rgb
        plt.title("Original Image");
        plt.axis('off');
        plt.subplot(122);
        plt.imshow(output_image[:, :, ::-1]);
        plt.title("Output Image");
        plt.axis('off');
        plt.show()

    return output_image, landmarks

IMG_PATH2 = 'C:/Users/m_che/Downloads/Sofie 2.png'
image = cv2.imread(IMG_PATH2)
image, landmarks = detectPose(image, pose_image, draw=True, display=True)
if landmarks:
    right_shoulder = landmarks[11]
    left_shoulder = landmarks[12]
    right_shoulder_x, right_shoulder_y, _ = right_shoulder
    left_shoulder_x, left_shoulder_y, _ = left_shoulder
    shoulder_distance = abs(right_shoulder_x - left_shoulder_x)
    print("Shoulder dist 1: ", shoulder_distance)

    shoulder_tilt = Utils.calculateAngle2(right_shoulder, left_shoulder)
    print("Shoulder tilt 1: ", shoulder_tilt)
else:
    print("No landmarks detected for img 1")


IMG_PATH = "C:/Users/m_che/Downloads/Sofie PNG.png"
image2 = cv2.imread(IMG_PATH)
image2, landmarks2 = detectPose(image2, pose_image, draw=True, display=True)
if landmarks2:
    right_shoulder2 = landmarks2[11]
    left_shoulder2 = landmarks2[12]
    right_shoulder_x2, right_shoulder_y2, _ = right_shoulder2
    left_shoulder_x2, left_shoulder_y2, _ = left_shoulder2
    shoulder_distance2 = abs(right_shoulder_x2 - left_shoulder_x2)
    print("Shoulder dist 2: ", shoulder_distance2)

    shoulder_tilt2 = Utils.calculateAngle2(right_shoulder2, left_shoulder2)
    print("Shoulder tilt 2: ", shoulder_tilt2)
else:
    print("No landmarks detected for img 2")

print("Shoulder tilt diff: ", (shoulder_tilt - shoulder_tilt2))