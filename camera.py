import cv2


camera = cv2.VideoCapture(0)
face_mode = cv2.CascadeClassifier("Detect/haarcascade_frontalface_default.xml")
while (True):
    ret, frame = camera.read()
    if ret == True:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_mode.detectMultiScale(gray, 1.3, 6)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), thickness=2)
        cv2.imshow("Output", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()