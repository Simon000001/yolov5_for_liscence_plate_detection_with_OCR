import cv2
import os

# Create the "frames" directory if it does not exist
if not os.path.exists('frames'):
    os.makedirs('frames')

# Open the video file
video = cv2.VideoCapture('videos/sample9.mov')

# Get the frame rate of the video
fps = video.get(cv2.CAP_PROP_FPS)

# Set the frame width and height
frame_width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Calculate the interval (in number of frames) between each frame capture
frame_interval = 30  # every 30 frames

# Initialize frame counter
frame_counter = 0

# Loop through the video frames
while True:
    # Read the next frame
    success, frame = video.read()

    # If we reached the end of the video, break the loop
    if not success:
        break

    # Increment the frame counter
    frame_counter += 1

    # If the frame counter is a multiple of the frame interval, save the frame
    if frame_counter % frame_interval == 0:
        cv2.imwrite('frames/sample9frame_{}.jpg'.format(frame_counter), frame)

# Release the video capture object
video.release()
