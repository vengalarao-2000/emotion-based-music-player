def emote():
    from fer import FER
    import matplotlib.pyplot as plt 
    from cv2 import cv2
    import player as p

    cam = cv2.VideoCapture(0)
    #open camera
    cv2.namedWindow("test")

    img_counter = 0
    #count the image number
    while True:
        ret, frame = cam.read()
        if not ret:
            print("failed to grab frame")
            break
        cv2.imshow("test", frame)
        #key should be pressed to capture or close
        k = cv2.waitKey(1)
        if k%256 == 27:
            # ESC pressed
            print("Escape hit, closing...")
            break
        elif k%256 == 32:
            # SPACE pressed
            img_name = "opencv_frame_{}.jpg".format(img_counter)
            cv2.imwrite(img_name, frame)
            print("{} written!".format(img_name))
            img_counter += 1
            #image is saved
            #image is taken from directory and processed using fer 
            img = plt.imread(img_name)
            detector = FER(mtcnn=True)
            emotion, score = detector.top_emotion(img)
            #emotion and score of emotion is printed
            print(emotion,score)
            p.music(emotion)
            
    cam.release()

    cv2.destroyAllWindows()
    
   



