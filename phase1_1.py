def b1() :
    name = "cat_001_640x480.jpg"
    name2 = name.split("_",2)
    name = name2[2].rsplit(".",1)
    img = name[0].split("x",1)
    width = int(img[0])
    height = int(img[1])
    print(img)
    print(f"label={name2[0]}")
    print(f"img_id={name2[1]}")
    print(f"width={width}")
    print(f"hight={height}")
    print(type(width))

def b2() : 
    l = ["dog_001_800x600.jpg", "cat_002_600x600.jpg", "bird_003_480x640.jpg", "dog_bad.jpg"]
    for i in l:
        s = i.rsplit(".",1)
        s2 = s[0].rsplit("_",1)
        s3 = s2[1].split("x",1)
        if len(s3) != 2 :
            print(f"INVALID : {i}")
            continue
        w = int(s3[0])
        h = int(s3[1])
        t = round(w/h,2)
        if w == h : 
            print(f"{s2[0]}->{t}(vuong)")
        elif w > h :
            print(f"{s2[0]}->{t}(ngang)")
        else : 
            print(f"{s2[0]}->{t}(doc)")

def b3() :
    l = ["cat_abc_640x480.jpg", "bird_004_0x480.jpg", "fish_005_640x-10.jpg", "cow_006_640x480x3.jpg"]
    for i in l :
        s = i.rsplit(".",1)
        s2 = s[0].split("_",2)
        s3 = s2[2].split("x")
        if not s2[1].isdigit():
            print(f"{i}:{s2[1]} khong phai so")
        if (not s3[0].isdigit()) or int(s3[0]) <= 0: 
            print(f"{i}:width<=0")
        if not s3[1].isdigit() : 
            print(f"{i}:height khong phai am/so")
        if len(s3) > 2 : 
            print(f"{i}: sai dinh dang WxH")
b3()