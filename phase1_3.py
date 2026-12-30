import time
def b1() :
    id_list = [f"img_{i:05d}" for i in range(50000)]
    id_set = set(id_list)
    queries = [f"img_{i:05d}" for i in range(0, 50000, 100)]
    list_count = 0
    set_count = 0
    st1 = time.perf_counter()
    for i in queries : 
        if i in id_list:
            list_count += 1
    end1 = time.perf_counter()
    st2 = time.perf_counter()
    for i in queries :
        if i in id_set :
            set_count += 1
    end2 = time.perf_counter()
    print(end1-st1)
    print(end2-st2)

def b2() :
    image_stems = [
        "img_001", "img_002", "img_003", "img_004", "img_005",
        "img_006", "img_007", "img_008", "img_009", "img_010",
        "img_011", "img_012", "img_002", "img_007", "img_013",
    ]

    label_stems = [
        "img_001", "img_002", "img_003", "img_004", "img_005",
        "img_006", "img_007", "img_008", "img_009", "img_010",
        "img_098", "img_099",
    ]

    class_tags = [
        "cat", "dog", "cat", "car", "dog",
        "cat", "person", "person", "cat", "car",
        "dog", "cat", "dog",
    ]
    #1
    seen = set()
    duplicate_images = set()
    for i in image_stems :
        if i in seen :
            duplicate_images.add(i)
        seen.add(i)
    print(duplicate_images)
    #2
    image_stems = set(image_stems)
    label_stems = set(label_stems)
    matched = image_stems & label_stems
    missing_labels = image_stems - label_stems
    orphan_labels = label_stems - image_stems
    print(matched,'\n',missing_labels,'\n',orphan_labels)
    #3
    class_counts = {}
    for i in class_tags :
        class_counts[i] = class_counts.get(i, 0) + 1
    maxi = max(class_counts.values())
    mini = min(class_counts.values())
    for i,j in class_counts.items():
        if j == maxi :
            print('max:',i)
        elif j == mini :
            print('min:',i)
        else : 
            continue
b2()