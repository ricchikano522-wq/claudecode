import cv2, mediapipe as mp, json, sys
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
vid, model, out = sys.argv[1:4]
opt = vision.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=model), output_face_blendshapes=True, running_mode=vision.RunningMode.IMAGE, num_faces=1)
lm = vision.FaceLandmarker.create_from_options(opt)
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS); n=0; res=[]
step = max(1, round(fps/10))
while True:
    ok, fr = cap.read()
    if not ok: break
    if n % step == 0:
        t = n/fps
        h,w = fr.shape[:2]
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
        r = lm.detect(img)
        if r.face_blendshapes:
            b = {c.category_name:c.score for c in r.face_blendshapes[0]}
            pts = r.face_landmarks[0]
            xs=[p.x for p in pts]; ys=[p.y for p in pts]
            x0,x1,y0,y1=int(min(xs)*w),int(max(xs)*w),int(min(ys)*h),int(max(ys)*h)
            crop = cv2.cvtColor(fr[max(0,y0):y1, max(0,x0):x1], cv2.COLOR_BGR2GRAY)
            sharp = cv2.Laplacian(crop, cv2.CV_64F).var() if crop.size else 0
            res.append(dict(t=round(t,2), smile=(b['mouthSmileLeft']+b['mouthSmileRight'])/2, blink=max(b['eyeBlinkLeft'],b['eyeBlinkRight']), jaw=b['jawOpen'], brow=b['browInnerUp'], wide=(b['eyeWideLeft']+b['eyeWideRight'])/2, pucker=b['mouthPucker'], funnel=b['mouthFunnel'], sharp=sharp))
    n+=1
json.dump(res, open(out,'w'))
print(len(res))
