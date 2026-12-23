# Detect faces with the AI model (FOMO) built into the firmware
import image
import ml
import sensor
import time
from ml.utils import NMS

MIN_SCORE = 0.4
THRESHOLD = [(int(MIN_SCORE * 255), 255)]

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_windowing((240, 240))
sensor.skip_frames(time=1000)
clock = time.clock()

model = ml.Model("fomo_face_detection")
LABELS = ["background", "face"]


def decode(model, inputs, outputs):
    """Turn the model output into [(box, score), ...] for each class"""
    _, rows, cols, channels = model.output_shape[0]
    nms = NMS(cols, rows, inputs[0].roi)
    for i in range(channels):
        heat = image.Image(outputs[0][0, :, :, i] * 255)
        for b in heat.find_blobs(THRESHOLD, x_stride=1, area_threshold=1, pixels_threshold=1):
            x, y, w, h = b.rect()
            score = heat.get_statistics(thresholds=THRESHOLD, roi=b.rect()).l_mean() / 255
            nms.add_bounding_box(x, y, x + w, y + h, score, i)
    return nms.get_bounding_boxes()


while True:
    clock.tick()
    img = sensor.snapshot()
    for i, found in enumerate(model.predict([img], callback=decode)):
        if i == 0:   # skip the background
            continue
        for (x, y, w, h), score in found:
            img.draw_circle(x + w // 2, y + h // 2, 12, color=(0, 255, 0), thickness=2)
            print(LABELS[i], "x:", x + w // 2, "y:", y + h // 2, "score: %.2f" % score)
    print("FPS: %.1f" % clock.fps())
