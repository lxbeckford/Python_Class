import cv2
#loading car detector

car_cascade = cv2.CascadeClassifier( 'cars.xml')

#webcam
cap = cv2.VideoCapture(0)

while True:
    ret,frame = cap.read()
    
    if not ret:
        break
    
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    #Detect cars
    
    cars = car_cascade.detectMultiScale(
        gray,
        scaleFactor= 1.1,
        minNeighbors=3)
    
    
    #Draw Boxes
    
    for (x,y,w,h) in cars:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
        cv2.putText(frame,"car",(x,y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,(255,0,0),2)
        
        cv2.imshow("Car Detection", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        
cap.release()
cv2.destroyAllWindows()