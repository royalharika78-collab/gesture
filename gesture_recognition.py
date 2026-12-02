def recognize_gesture(hand_landmarks):

    # Get fingertip and joint positions
    thumb_tip = hand_landmarks[4]
    thumb_joint = hand_landmarks[3]

    index_tip = hand_landmarks[8]
    index_joint = hand_landmarks[6]

    middle_tip = hand_landmarks[12]
    middle_joint = hand_landmarks[10]

    ring_tip = hand_landmarks[16]
    ring_joint = hand_landmarks[14]

    pinky_tip = hand_landmarks[20]
    pinky_joint = hand_landmarks[18]

    # Check which fingers are raised
    thumb = thumb_tip.x < thumb_joint.x

    index = index_tip.y < index_joint.y
    middle = middle_tip.y < middle_joint.y
    ring = ring_tip.y < ring_joint.y
    pinky = pinky_tip.y < pinky_joint.y

    # Count raised fingers
    fingers = [thumb, index, middle, ring, pinky]
    count = fingers.count(True)

    # Recognize gestures
    if count == 0:
        return "CLOSED FIST"

    elif count == 1 and index:
        return "ONE FINGER"

    elif count == 2 and index and middle:
        return "TWO FINGERS"

    elif count == 5:
        return "OPEN PALM"

    else:
        return "UNKNOWN"