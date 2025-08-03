import cv2,os,sys

face1 = "Assets/frontalcatface.xml"
dataset = "Assets/Datasets"
name = input("Please enter your name: ")
path = os.path.join(dataset,name)

if not os.path.isdir(path):
    os.mkdir(path)

webcam = cv2.VideoCapture(0)
face2 = cv2.CascadeClassifier(face1)

for i in range (30):
    r,img = webcam.read()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face2.detectMultiScale(gray,1.3,4)
    
    for (x,y,w,h) in faces:
        cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
        face = gray[y:y+h,x:x+w]
        faceresize = cv2.resize(face,(130,100))
        cv2.imwrite(f'{path}/{i}.png',faceresize)
    cv2.imshow("bobby7++",img)
    k = cv2.waitKey(10)
    if k == 27:
        break