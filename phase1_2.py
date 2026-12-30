import copy
def b1():
    points = [[10, 20], [30, 40]]
    p1 = points
    p2 = points.copy()
    p3 = copy.deepcopy(points)
    points[0][0] = 999
    print(p1,"\n",p2,"\n",p3)

def b2():
    raw_bboxes = [
        ("person", 20, 30, 180, 410),
        ("car", 200, 150, 520, 390),
        ("dog", 100, 50, 80, 120),
        ("cat", -10, 40, 120, 160),
        ("bicycle", 300, 200, 460, 420),
        ("person", 400, 80, 580, 440),
        ("car", 50, 220, 250, 220),
        ("dog", 120, 100, 260, 240),
        ("cat", 10, 10, 90, 90),
        ("person", 260, 60, 380, 360),
    ]
    bbox = copy.deepcopy(raw_bboxes)
    valid_bbox = []
    invalid_bbox = []
    for i in bbox :
        label, x1, y1, x2, y2 = i
        if x1 >=0 and x2 >= 0 and y1 >= 0 and y2 >= 0 and x1 < x2 and y1 < y2 :
                valid_bbox.append(i)
        else :
                invalid_bbox.append(i)
    first_three = valid_bbox[:3]
    last_two = valid_bbox[-2:]
    reserved_box = valid_bbox[::-1]
    scale_b = []
    for i in valid_bbox:
        i = list(i)
        for j in range(1,5):
            i[j] = int(i[j]*0.5)
        scale_b.append(tuple(i))
    print(scale_b[0])
    print(valid_bbox[0])