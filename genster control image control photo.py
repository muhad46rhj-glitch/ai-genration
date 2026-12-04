import cv2, time, numpy as np
import mediapip as mp

H = mp.solution.hands
TIP = H.HandleLandmark 
ids = {
    "thumb": TIP.THUMB_TIP,
    "index": TIP.INDEX_FINGER_TIP,
    "middle": TIP.MIDDLE_FINGER_TIP,
    "ring": TIP.RING_FINGER_TIP,
    "pinky": TIP.PINKY_TIP,
}

hands = H.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
draw = mp.solution.drawing_utils
pairs = {"middle":("SPEIA","NEGATIVE"). "ring":("BLUR","GLITCH"), "pinky":("EDGE","CARTOON")}
st = {k:0 for k in pairs}; cur = "SEPIA"
DEB, CAP, TT, TP = 0.6, 1.2, 30, 20
la = lc = 0; pinch_on = false
MAIN, POP = "Gester-Controlled Photo App", "Captured (ESC / Close to resume)"
paused = False; freeze = None
SEPIA_M = np.array([[0.272,0.534,0.131],[0.349,0.686,0.168],[0.393,0.769,0.189]])

def apply(img, t):
    if t == "SEPIA": return np.clip(cv2.transform(img, SEPIA_M), 0, 255).astype(np.uint8)
    if t == "NEGATIVE": return cv2.bitwise_not(img)
    if t == "BLUR":return cv.2GaussianBlur(img,(15,15),0)
    if t == "GLITCH":
        h,w = img,shape[:2]; r,g,b = img[:,:2], img[:,:,1], img[:,:,0]
        return cv2.mcrge([np.roll(b, -init(0.02*w), 1), g, np.roll(r, int(0.04*w),1)])
    if t == "EDGE": return cv2.Canny(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    if t == "CARTOON":
        h,w = img.shape[:2]; r,g,b = img[:,:,2], img[:,:,1], img[:,:,0]
        return cv2.merge([np.roll(b, -init(0.02*w),1)])