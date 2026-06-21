import cv2 
import mediapipe as mp 
 
# ============== Initialize MediaPipe Hands ===============

mp_hands = mp.solutions.hands.Hands(max_num_hands=2) 
mp_draw = mp.solutions.drawing_utils 

# ====================== Camera Setup =====================

cap = cv2.VideoCapture(0) 
 
# ====================== Variables =======================

finger_open = 0 
finger_close = 0 
count = 3 
 
 # ====================== Main Loop ======================

while True: 
    success, frame = cap.read() 
    if not success: 
        break 
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
    result = mp_hands.process(frameRGB) 
 
    finger_open = 0 
    finger_close = 0 
    if result.multi_hand_landmarks: 
        if not hands: 
            count = 3 
            hands = True 
        for hand in result.multi_hand_landmarks: 
            landmark = hand.landmark 
            fingertip_open = [8, 12] 
            fingertip_close = [16, 20] 
 
            for tip in fingertip_open: 
                if landmark[tip].y < landmark[tip-2].y: 
                    finger_open += 1 
            for tip in fingertip_close: 
                if landmark[tip-2].y < landmark[tip].y: 
                    finger_close += 1 
            if landmark[4].x < landmark[2].x: 
                finger_close += 1 
 
            if finger_open==2 and finger_close==3: 
                cv2.putText(frame, str(count), (100, 200), cv2.FONT_HERSHEY_COMPLEX, 2, (255, 255, 0), 3) 
 
            if count > 0: 
                count -= 1 
    else: 
        hands = False 
 
    cv2.imshow('Victory Countdown (Press Q to Exit)', frame) 
 
    # Exit condition 
    if cv2.waitKey(70) & 0xFF == ord('q'): 
        break 
 
 
# ====================== Cleanup ====================== 
cap.release() 
cv2.destroyAllWindows()