import os

ENTRY = """A FACE verbatim(swap A=new character):Ines Duarte,34,oval face,cheekbones,olive skin,pores,freckled nose,wide-set almond brown eyes,low straight brows,narrow nose,full lower lip,3mm mole 1cm below left outer eye,centre-part black jaw bob,flat hairline.
B STYLE/LIGHT verbatim:Portra 400 35mm,grain,low contrast;soft 5500K key left 45°,catchlight10,3200K warm rim right;palette cream/rust/teal/charcoal.
USE A+B+[SCENE=tram stop][POSE=3/4,gaze lens,half-smile][WARDROBE=rust coat][CAMERA=85mm f/2.8,chest-up,4:5];edit slots only;face-ref high,fixed seed,CFG5.5.
NEGATIVE:lookalike,moved mole,beauty filter,plastic skin,extra fingers,flash,neon.
SCENES A+B:1 rainy tram,rust coat.2 pottery,cream apron,clay hands.3 night train,charcoal top.Mole,bob,wide eyes,key-left same in all 3.
CHECK NO=reject,reroll seed:mole?eye shape/spacing,brows,nose,lips same(no likeness drift)?hairline/part?light dir key-left,catchlight10,rim right?palette creep(5th colour)?grain/pores not plastic?hands 5 fingers?"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
